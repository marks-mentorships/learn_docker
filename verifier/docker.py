"""DockerVerifier: run the learner's file from a clean start, then inspect what Docker has.

Reads `docker_checks` from the matching curriculum.yaml item. `steps` run in order.
Setup steps (prepare, run_script, build, compose_up) stop the check when they fail.
Check steps report one result each.
"""

import json
import os
import re
import shutil
import signal
import subprocess
import tempfile
import time
import urllib.request
from pathlib import Path

from learn_engine import BaseVerifier, TestResult, VerifyResult, find_item_spec

ROOT = Path(os.environ.get("COURSE_ROOT", Path(__file__).parent.parent))
PREFIX = "dlearn-"           # every container, network, volume and project in the course
BLANK = "____"
TIMEOUT = 300                # seconds: a first build downloads packages
# The shell's own values would silently win over the exercise's files.
_HIDDEN = re.compile(r"^(COMPOSE_|POSTGRES_|DB_)")
_PRUNE = re.compile(r"docker\s+\w+\s+prune\b[^\n;&|)]*")
_LISTS = re.compile(r"(\$\(\s*|`\s*)?(docker\s+(?:\w+\s+)?(?:ps|ls|images)\b[^\n;&|)]*)(\|[^\n;)]*\bxargs\b)?")
_FLAG_AFTER_IMAGE = re.compile(r'exec: "-|exec: line \d+: illegal option -')


def touches_other_projects(code):
    """True for a prune, or a list of ids to act on, whose filter does not name dlearn.

    A text check: it catches slips, not tricks. `!=` in a filter means everything else, so it is unsafe too.
    """
    lists = [m for start, m, xargs in _LISTS.findall(code)
             if start or xargs or re.search(r"\s(?:-\w*q|--quiet)", m)]
    return any("dlearn" not in m or "!=" in m for m in _PRUNE.findall(code) + lists)


# Waiting longer cannot help: the container is gone, stopped, ended with an error, or has no healthcheck.
_FINAL = re.compile(r"no such (?:container|object)|is not running|no healthcheck|^exited [1-9]", re.I | re.M)


class StepError(Exception):
    """A setup step failed; the message is shown to the learner."""


def _env(extra=None):
    env = {k: v for k, v in os.environ.items() if not _HIDDEN.match(k)}
    return {**env, "BUILDKIT_PROGRESS": "plain", "DOCKER_CLI_HINTS": "false", "LC_ALL": "C", **(extra or {})}


def sh(args, cwd=None, timeout=TIMEOUT, env=None):
    # Its own process group: at a timeout, a `docker run` inside a script must end too, not only the script.
    with subprocess.Popen(args, cwd=cwd, env=_env(env), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, text=True, errors="replace", start_new_session=True) as run:
        try:
            out, err = run.communicate(timeout=timeout)
        except BaseException as e:
            os.killpg(run.pid, signal.SIGTERM)
            if isinstance(e, subprocess.TimeoutExpired):
                raise StepError(f"`{' '.join(args[:4])}` took longer than {timeout}s")
            raise
    return subprocess.CompletedProcess(args, run.returncode, out, err)


def _tail(run, n=6):
    lines = (run.stdout + run.stderr).strip().splitlines()
    return "\n".join(lines[-n:])


def remove_course_objects():
    """Remove dlearn- containers, networks and volumes. Never touches any other name."""
    for ls, rm in ((["ps", "-a"], ["rm", "-f", "-v"]), (["network", "ls"], ["network", "rm"]),
                   (["volume", "ls"], ["volume", "rm", "-f"])):
        fmt = "{{.Names}}" if ls[0] == "ps" else "{{.Name}}"
        names = [n for n in sh(["docker", *ls, "--format", fmt]).stdout.split() if n.startswith(PREFIX)]
        if names:
            sh(["docker", *rm, *names])


def remove_course_images():
    """Remove images named dlearn-*. The verifier keeps them, so the next build is fast."""
    names = sh(["docker", "image", "ls", "--format", "{{.Repository}}:{{.Tag}}"]).stdout.split()
    if mine := [n for n in names if n.startswith(PREFIX)]:
        sh(["docker", "image", "rm", "-f", *mine])


class DockerVerifier(BaseVerifier):
    def verify(self, exercise_path):
        path = Path(exercise_path).resolve()
        checks = find_item_spec(ROOT, str(path))["docker_checks"]
        self.path, self.dir, self.stdout, self.tests = path, path.parent, "", []
        try:
            up = sh(["docker", "version", "--format", "{{.Server.Version}}"], timeout=20)
        except (FileNotFoundError, StepError):
            up = None
        if up is None or up.returncode != 0:
            return VerifyResult(str(path), False, "Docker is not running. Start Docker Desktop (or your engine), "
                                                  "wait until `docker version` shows a Server section, then press v.")
        if BLANK in "\n".join(l for l in path.read_text().splitlines() if not l.lstrip().startswith("#")):
            return VerifyResult(str(path), True, tests=[TestResult("blanks", False, f"replace every {BLANK} in {path.name}")])
        self._clean(checks)
        try:
            for step in checks["steps"]:
                getattr(self, "_" + step["type"])(step)
        except StepError as e:
            self.tests.append(TestResult(step["type"], False, str(e)))
        result = VerifyResult(str(path), True, tests=self.tests)
        started = any(n.startswith(PREFIX) for n in self._out(["docker", "ps", "-a", "--format", "{{.Names}}"]).split())
        if result.passed:
            self._clean(checks)
            result.extra = ("The check removed its containers, networks and volumes. "
                            "To look around, start them again in your terminal.") if started else None
        else:
            result.extra = "Anything this check started is still there. Look with: docker ps -a" if started else None
        return result

    # -- helpers
    def _clean(self, checks):
        remove_course_objects()
        for name in checks.get("clean_files", []):
            target = (self.dir / name).resolve()
            assert self.dir in target.parents, f"clean_files must stay in the exercise folder: {name}"
            shutil.rmtree(target) if target.is_dir() else target.unlink(missing_ok=True)

    def _add(self, step, name, ok, detail):
        message = step.get("message", detail)
        self.tests.append(TestResult(step.get("name", name), ok, "" if ok else message))

    def _match(self, step, name, probe):
        """Pass when probe() output matches `expect` and not `reject`; retry for `within` seconds."""
        deadline = time.monotonic() + step.get("within", 0)
        while True:
            out = probe()
            ok = ("expect" not in step or re.search(self._fill(step["expect"]), out, re.M) is not None) \
                and ("reject" not in step or re.search(step["reject"], out, re.M) is None)
            if ok or time.monotonic() >= deadline or _FINAL.search(out):
                return self._add(step, name, ok, f"got {out.strip()[-300:]!r}")
            time.sleep(1)

    def _fill(self, text):
        return str(text).replace("{uid}", str(os.getuid())).replace("{gid}", str(os.getgid()))

    def _code(self):
        """The learner's file without comments, each command on one line."""
        lines = [l for l in self.path.read_text().splitlines() if not l.lstrip().startswith("#")]
        return re.sub(r"\\\n\s*", " ", "\n".join(lines))

    # -- setup steps: stop the check on failure
    def _prepare(self, step):
        run = sh(["bash", step["script"]], cwd=self.dir)
        if run.returncode != 0:
            raise StepError(f"{step['script']} failed (this is not your mistake):\n{_tail(run)}")

    def _run_script(self, step):
        if touches_other_projects(self._code()):
            raise StepError("not run: this could touch your other projects. A prune, or a list of ids like "
                            "`docker ps -q`, needs a --filter with a dlearn name or label")
        try:
            run = sh(["bash", self.path.name], cwd=self.dir, timeout=step.get("timeout", TIMEOUT))
        except StepError as e:
            raise StepError(f"{e}. Does a server in it hold your terminal? Run it in the background with -d. "
                            "If an image was still downloading, press v again")
        self.stdout = run.stdout
        if run.returncode != 0:
            hint = "\nThe check has no terminal, so leave out -t (as in -it)." if "TTY" in run.stderr else ""
            if _FLAG_AFTER_IMAGE.search(run.stderr):
                hint = "\nA flag stands after the image name, so the container got it. Put the flags of docker run before the image."
            raise StepError(f"{self.path.name} stopped with exit code {run.returncode}:\n{_tail(run)}{hint}")

    def _build(self, step):
        run = sh(["docker", "build", "-t", step["tag"], "."], cwd=self.dir)
        if run.returncode != 0:
            raise StepError(f"docker build failed:\n{_tail(run)}")

    def _compose_up(self, step):
        if any(not t.passed for t in self.tests):  # with a wrong condition, `up` can wait forever
            raise StepError("not started yet: fix the line above first, then press v again")
        run = sh(["docker", "compose", "up", "-d", "--build", *step.get("args", [])], cwd=self.dir)
        if run.returncode != 0:
            raise StepError(f"docker compose up failed:\n{_tail(run)}")

    # -- checks: one result each
    def _compose_version(self, step):
        found = re.search(r"(\d+)\.(\d+)", self._out(["docker", "compose", "version", "--short"]))
        ok = found is not None and tuple(map(int, found.groups())) >= tuple(step["min"])
        self._add(step, "docker compose", ok, f"found {found.group() if found else 'no docker compose'}")

    def _file_matches(self, step):
        self._match(step, f"{self.path.name} content", self._code)

    def _output(self, step):
        self._match(step, "script output", lambda: self.stdout)

    def _inspect(self, step):
        kind = step.get("kind", "container")
        self._match(step, f"{kind} {step['object']}", lambda: self._out(
            ["docker", kind, "inspect", "--format", step["format"], step["object"]]))

    def _absent(self, step):
        kind = step.get("kind", "container")
        gone = sh(["docker", kind, "inspect", step["object"]]).returncode != 0
        self._add(step, f"no {kind} {step['object']}", gone, f"{kind} {step['object']} still exists")

    def _logs(self, step):
        self._match(step, f"logs of {step['object']}", lambda: self._out(["docker", "logs", step["object"]]))

    def _exec(self, step):
        self._match(step, f"inside {step['object']}", lambda: self._out(["docker", "exec", step["object"], *step["cmd"]]))

    def _image_run(self, step):
        opts = ["--entrypoint", step["entrypoint"]] if "entrypoint" in step else []
        self._match(step, f"run {step['image']}", lambda: self._out(
            ["docker", "run", "--rm", "--name", f"{PREFIX}check", "--network", "none", *opts, step["image"],
             *step.get("args", [])]))

    def _sql(self, step):
        self._match(step, f"query in {step['object']}", lambda: self._out(
            ["docker", "exec", step["object"], "psql", "-h", "127.0.0.1", "-U", step["user"], "-d", step["db"],
             "-At", "-c", step["query"]]))

    def _http(self, step):
        def get():
            try:
                opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
                with opener.open(step["url"], timeout=5) as r:
                    return r.read().decode(errors="replace")
            except OSError as e:
                return f"no answer: {e}"
        self._match(step, step["url"], get)

    def _file_text(self, step):
        p = self.dir / step["path"]
        self._match(step, step["path"], lambda: p.read_text() if p.is_file() else f"{step['path']} not found")

    def _facts(self, step):
        got, question, note = {}, {}, ""
        for line in self.path.read_text().splitlines():
            if line.startswith("#"):
                note = line.lstrip("# ")
            elif "=" in line:
                key, value = (part.strip() for part in line.split("=", 1))
                got[key], question[key] = value.strip("'\"").lower(), note
        for key, want in step["expect"].items():
            ok = got.get(key, "") == str(want).lower()
            wrong = f"not right yet. The question: {question[key]}" if question.get(key) else "not right yet"
            self._add({**step, "name": key}, key, ok, wrong if got.get(key) else "empty")

    def _compose_config(self, step):
        # The learner's own .env must not decide the result: only the step's `set` values count.
        run = sh(["docker", "compose", "--env-file", os.devnull, "config", "--format", "json"],
                 cwd=self.dir, env=step.get("set"))
        if run.returncode != 0:
            raise StepError(f"docker compose config failed:\n{_tail(run)}")
        node = json.loads(run.stdout)
        for key in step["path"].split("/"):
            node = node[int(key)] if isinstance(node, list) else (node or {}).get(key)
        self._match(step, step["path"], lambda: str(node))

    def _layers_reused(self, step):
        """Build, change one file in a temporary copy, build again: only `new_layers` layers may differ."""
        with tempfile.TemporaryDirectory() as tmp:
            ctx = Path(tmp) / "ctx"
            shutil.copytree(self.dir, ctx)
            layers = []
            for n in range(2):
                if n:
                    with open(ctx / step["change"], "a") as f:
                        f.write(f"\n# changed by the check {time.time_ns()}\n")
                self_dir, self.dir = self.dir, ctx
                try:
                    self._build(step)
                finally:
                    self.dir = self_dir
                layers.append(json.loads(self._out(["docker", "image", "inspect", "--format",
                                                    "{{json .RootFS.Layers}}", step["tag"]])))
        kept = next((i for i, (a, b) in enumerate(zip(*layers)) if a != b), len(layers[1]))
        new = len(layers[1]) - kept
        self._add(step, "layers rebuilt", new == step["new_layers"], f"{new} layers were rebuilt")

    def _out(self, args):
        run = sh(args)
        return run.stdout + run.stderr
