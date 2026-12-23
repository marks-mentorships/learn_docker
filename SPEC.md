# Learn Docker: the design

Builders work from this file, and it stays as the design record of the course. `curriculum.yaml` is the machine-readable half: ids, paths and check rules. This file holds the teaching half: goals, lesson outlines, task texts, scaffolds, solutions, hints and quiz topics.

Every scaffold, solution, support file and check rule in this file was run on 22 December 2026, on macOS (arm64) with OrbStack, Docker Engine 29.8.2, Compose 5.5.0 and Buildx 0.37.2. For all 38 exercises the untouched scaffold fails, the solution passes, and the scaffold fails again afterwards with the solution's leftovers in Docker. **Not tested:** Docker Desktop, WSL, amd64, and any engine older than 29.

## Contents

1. [The course in one page](#1-the-course-in-one-page)
2. [Pinned versions and prerequisites](#2-pinned-versions-and-prerequisites)
3. [How an exercise works](#3-how-an-exercise-works)
4. [The dataset](#4-the-dataset)
5. [The verifier](#5-the-verifier)
6. [Facts that were measured](#6-facts-that-were-measured)
7. [Build order, and how to get the files out of this document](#7-build-order-and-how-to-get-the-files-out-of-this-document)
8. [The stages](#8-the-stages)
9. [Course code](#9-course-code)

## 1. The course in one page

**Who.** Students and early-career people who want to work as a data analyst, analytics engineer or data engineer. They finished the terminal, git, SQL and Python courses. They have never needed Docker, or have copied `docker compose up` from a README and hoped.

**After the course** they can run a database for a project, package a Python job, read and write a compose file, and find out why a container will not start. The Airflow and Spark courses assume exactly this.

**The story.** The homestay booking app from the hub's comic. An, the first analyst, needs a local copy of the bookings, a loader and a small API. Tuan is the engineer who left some of the broken files. Linh founded the company.

**Left out on purpose:** Kubernetes, Swarm, pushing to a registry, build secrets, multi-platform builds, `docker init`, Compose `watch`. A registry push needs an account. The others are not needed for a first data job.

| Stage | Lessons | Exercises |
|---|---|---|
| 0: Setup and orientation | 2 | 2 |
| 1: Images and containers | 2 | 4 |
| 2: Look inside: logs, exec, inspect | 2 | 4 |
| 3: Ports, environment and volumes | 2 | 5 |
| 4: Write a Dockerfile | 2 | 3 |
| 5: Layers, cache and small images | 2 | 3 |
| 6: Networks and Docker Compose | 3 | 4 |
| 7: Healthchecks and a full stack | 2 | 4 |
| 8: When a container will not start | 1 | 6 |
| 9: Clean up and read bigger stacks | 2 | 3 |
| **Total: 58 items** | **20** | **38** |

## 2. Pinned versions and prerequisites

| What | Version | Why this one |
|---|---|---|
| `python` image | `3.13.18-slim-bookworm` | Debian base with glibc, so `psycopg[binary]` installs from a ready-made wheel on arm64 and amd64 |
| `postgres` image | `17.12-alpine` | Data folder is `/var/lib/postgresql/data`, as in most tutorials. **Do not move to 18 without changing the course:** 18 declares its volume at `/var/lib/postgresql` and keeps data in `/var/lib/postgresql/18/docker` |
| `nginx` image | `1.30.9-alpine` | Stable branch |
| `alpine` image | `3.25.1` | |
| `hello-world` image | `latest` | It has no version tags worth pinning. Used once |
| `psycopg[binary]` | `3.3.10` | In the loader and API images only |
| `tabulate` | `0.10.0` | In two report images only |
| Docker Engine | 24 or newer | Stated minimum. Tested on 29.8.2 only |
| Docker Compose | 2.20 or newer | Checked by `docker_ready`. Tested on 5.5.0 only |
| Python on the computer | 3.11 or newer | For the course command |
| `learn_engine` | `v0.1.2` | |

The four tagged images and `hello-world` were pulled, and both Python packages were installed and imported on the host and inside the images. All images except `hello-world` were checked for `amd64` and `arm64` manifests.

**`requires:`** in `curriculum.yaml` lists python, uv, docker, git, bash, curl and the ports 15432, 18088 and 18089. Port 18080 is left free because the Spark course uses it.

**Downloads.** `docker_ready` pulls about 200 MB, once. Builds fetch two small packages from PyPI. After that, everything runs without internet, except `broken_stack`, whose scaffold asks Docker Hub for a tag that does not exist. No registry account is needed. Docker Hub limits downloads without an account per IP address, so a classroom behind one address can hit the limit. The course therefore uses four images and no others. Do not add `# syntax=` lines: they download one more image.

## 3. How an exercise works

- The learner edits **one file**: `run.sh`, `Dockerfile`, `.dockerignore`, `compose.yaml` or `facts.txt`. The task is in comments at the top. Other files in the folder are given, and the learner does not edit them.
- The learner works in a second terminal, in `~/learn_docker/exercises/stageN/<id>/`, and types the commands there. In a `run.sh` exercise the file is where the working command ends up.
- `____` marks a gap. The verifier refuses to run a file that still has one outside a comment.
- `x` in the course window restores the one file from `originals/`.
- `facts.txt` exercises ask for something the learner found out. Answers are words or numbers that are the same on every computer. Never ask for an id, an IP address or a time.
- `setup.sh`, where there is one, makes the starting state. The learner runs it, and so does the verifier. It can be run again at any time.

**The name rule.** Every container, network, volume, image and compose project in this course starts with `dlearn-`. The verifier deletes by that prefix. Learners have other projects in the same Docker, so nothing in this course may touch an object with another name. That is also why no exercise runs a `prune`.

**What `v` does:** remove all `dlearn-` containers, networks and volumes; run the learner's file from that clean start; look at the result. If everything passes, it cleans up again. If something fails, it leaves the containers, so the learner can read their logs. Because each check starts from zero and from the file, old containers can never make an exercise pass. Images stay, which keeps later builds fast.

Tell learners this in `welcome`: pressing `v` deletes what they started by hand under a `dlearn-` name.

**Independent items.** No exercise needs objects from another one, so `s` (skip) is always safe.

## 4. The dataset

`data/make_bookings.py` writes `data/bookings.csv` with a fixed seed (42). Both are committed. The file has a header and **240 rows**, SHA-1 `000d999ff032e0bdec84e69fed6fb49a9fa9e7b6`. Exercises that need it have their own copy, because a build can only read its own folder. A builder never edits a copy.

| Column | Type | Values |
|---|---|---|
| `booking_id` | text | `B0001` to `B0240` |
| `city` | text | Hanoi, Da Nang, Hoi An, Da Lat |
| `booked_on` | date | 2026-01-01 to 2026-03-31 |
| `nights` | integer | 1 to 6 |
| `price_vnd` | integer | price per night, a multiple of 50,000 |
| `status` | text | `confirmed` or `cancelled` |

| City | Confirmed | Cancelled | Nights (confirmed) | Revenue VND (confirmed) |
|---|---|---|---|---|
| Da Lat | 58 | 15 | 212 | 104,050,000 |
| Da Nang | 43 | 7 | 133 | 94,800,000 |
| Hanoi | 44 | 9 | 154 | 83,500,000 |
| Hoi An | 51 | 13 | 197 | 125,850,000 |
| **Total** | **196** | **44** | **696** | **408,200,000** |

Two other fixtures are generated while an exercise runs, also with fixed results: the 60-row broken load in `read_logs`, and the 400,000 page views in `multi_stage` (seed 7).

## 5. The verifier

One class, `DockerVerifier` in `verifier/docker.py`, registered as `docker`. The engine's `local` and `file` verifiers are not used. The complete, tested code is in [section 9](#9-course-code).

An item has `given` (the files the learner does not edit; the engine's lint reads it) and `docker_checks` with `steps`, and sometimes `clean_files` (files the exercise makes, deleted before the check). Steps run in order.

| Step | What it does |
|---|---|
| `prepare` | First step of every exercise with a `setup.sh`, also before `facts`, because the check has just removed the containers. Runs `script` (always `setup.sh`). A failure stops the check |
| `run_script` | Runs the learner's `run.sh` with bash and keeps its output. An exit code other than 0 stops the check. Refuses to run a prune, or a list that feeds another command (`-q`, `$(...)`, `xargs`), whose filter does not name `dlearn`. Stops after `timeout` seconds (300 unless given) |
| `build` | `docker build -t <tag> .` in the exercise folder. A failure stops the check |
| `compose_up` | `docker compose up -d --build`. A failure stops the check. Not run when an earlier check failed: with a wrong condition, `up` can wait forever |
| `compose_version` | Compose is at least `min` |
| `facts` | Each `key=value` in `facts.txt`, one result per key. A wrong answer repeats the comment line above the key, so that line must say in which form to answer. Upper and lower case, and quotes around a value, do not matter |
| `file_matches` | A pattern in the learner's file, comments left out and lines that end in `\` joined. Used only when the result cannot show it |
| `output` | A pattern in what `run.sh` printed |
| `inspect` | `docker <kind> inspect --format <format> <object>` matches a pattern. `kind` is container unless given |
| `absent` | The object does not exist |
| `logs` | A pattern in `docker logs` |
| `exec` | A pattern in the output of a command inside a running container |
| `image_run` | Starts a one-time container (`dlearn-check`, no network) and matches its output. `args` and `entrypoint` are optional |
| `sql` | A pattern in the answer of a query, through `psql` inside the container |
| `http` | A pattern in the body of a page |
| `file_text` | A pattern in a file the exercise made |
| `compose_config` | One value of `docker compose config --format json`, with optional variables in `set` |
| `layers_reused` | Builds a temporary copy, changes one file, builds again, and counts how many layers differ |

Every check step takes `expect`, `reject`, `message`, `name` and `within` (seconds to keep trying). Patterns are Python regular expressions in multi-line mode, so `^` and `$` are line ends. In `expect`, `{uid}` and `{gid}` become the learner's numbers.

**Choices worth keeping**

- Do not put a file or folder that a container writes through a bind mount in `clean_files`. On OrbStack, a container cannot write to it again right after it was deleted on the Mac (39 of 40 runs of `file_owner` failed that way).
- Results are read from `docker inspect`, never from tables meant for people. No check reads an image size, an id or an IP address.
- Waiting ends early when the container is gone or has stopped with an error. A wrong answer then fails in seconds.
- Caching is checked by comparing layers, not by time. A pip step that runs again gives a different layer.
- Variables that start with `COMPOSE_`, `POSTGRES_` or `DB_` are hidden from the commands. A learner's own shell would otherwise win over `.env`.
- The filter guard is a text check. It catches slips. It is not a sandbox: a learner's script runs with the learner's own rights.
- The slowest untouched scaffolds take 15 to 35 seconds (`publish_port`, `rebuild_service`, `serve_results`). Solutions take 1 to 13 seconds once the images are built. A first build adds the download time of its packages.

## 6. Facts that were measured

Lessons may state these. Run a command again before you paste its output.

- `docker stop` on nginx (stop signal SIGQUIT): less than 1 second, exit code 0. On `sleep 600` as the main process: 10 seconds, exit code 137.
- `docker run IMAGE nosuchcommand`: exit code 127, state `Created`, message `exec: "nosuch": executable file not found in $PATH`.
- A file written in one container is not in the next container from the same image.
- By name on the default network: `ping: bad address 'dfacts-1'`. On a created network the same name answers.
- Postgres 17 on first start: `pg_isready` over the socket says yes while TCP still refuses, then both refuse during the restart, then both say yes. The log has `listening on Unix socket` for the temporary server, `PostgreSQL init process complete; ready for start up.`, and then `listening on IPv4 address "0.0.0.0", port 5432`.
- Postgres without a password: `Error: Database is uninitialized and superuser password is not specified.`, exit code 1.
- Loader before the database is ready: `connection to server at "192.168.163.2", port 5432 failed: Connection refused`. The address differs on every computer. With `DB_HOST: localhost` the address is 127.0.0.1.
- `broken_stack`, one fix after another: `postgres:17.12-alpin: not found`; then `dependency failed to start: container dlearn-final-db-1 is unhealthy`; then `service "load" didn't complete successfully: exit 1`, with `password authentication failed for user "homestay"` in the logs; then everything runs and the page does not answer; then it works.
- 64 MB limit: exit code 137, `"OOMKilled":true`, no error in the logs.
- `multi_stage` scaffold: raw.csv is 7.5 MB and its layer 7.95 MB.
- pip layer with tabulate: 9.68 MB.

Local image sizes from `docker images` (unpacked, on arm64): python 209 MB, postgres 431 MB, nginx 103 MB, alpine 14.6 MB. The numbers depend on how Docker stores images, so call them "about".

## 7. Build order, and how to get the files out of this document

1. Save the script below outside the repo, for example as `/tmp/unpack.py`, and run `python3 /tmp/unpack.py` in the repo root. It writes every file shown in sections 8 and 9 (exercises, solutions, `verifier/`, `cli/`, `tests/`, `data/`, `pyproject.toml`, `.gitignore`), copies the shared ones, and fills `originals/`. Do not retype them. It overwrites files that exist.
2. `uv sync`, then `uv run pytest -q`. It must be green before you write a lesson. It needs Docker and 6 to 9 minutes.
3. The page tools are not in this document. They are in the repo: `build_lessons.py`, from the template in [learn_engine](https://github.com/marks-mentorships/learn_engine), and `drawings/`, from [learn_snowflake](https://github.com/marks-mentorships/learn_snowflake). CLAUDE.md, "Building lessons and drawings", has the commands.
4. Per stage: lessons (`lessons/stageN/<id>.md` and the built `.html`), hints (`hints/stageN/<id>.md`, from this file), the quiz (`quiz/stageN.yaml`) and the drawings.
5. `uv run docker-learn lint` must report no errors.
6. Before publishing, one full run on Windows with WSL and one on Docker Desktop for Mac.

```python
import re, shutil
from pathlib import Path

spec = Path("SPEC.md").read_text()
FILE = r"^\*\*`([^`]+)`\*\*(?: \([^)\n]*\))?\n\n```\w*\n(.*?)^```$"
for path, body in re.findall(FILE, spec, re.M | re.S):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(body)
exec(compile(Path("data/make_bookings.py").read_text(), str(Path("data/make_bookings.py").resolve()), "exec"),
     {"__file__": str(Path("data/make_bookings.py").resolve())})
for target, source in re.findall(r"^- `([^`]+)` is a copy of `([^`]+)`$", spec, re.M):
    Path(target).parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(source, target)
for solution in Path("solutions").rglob("*"):
    if solution.is_file():
        rel = solution.relative_to("solutions")
        (Path("originals") / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(Path("exercises") / rel, Path("originals") / rel)
```

### Rules for lesson pages

- 500 to 900 words, `##` sections in the order of the outline, one drawing (described under **Draw**), real output in code blocks, a `## Common mistakes` list, and a last line that says to press `n`.
- The lesson teaches everything its exercises need. The worked example is a different case from the exercise, so it does not give the answer away.
- Containers in examples are called `dlearn-...` as well, so the next check cleans them up.
- Never show a prune without a filter as something to type.

### Rules for quizzes

7 or 8 questions per stage, from the topics listed at the end of each stage. Multiple choice with options `a` to `d`, or True/False (options `a: "True"`, `b: "False"`). The right option is not the longest one, and right answers are spread over the four letters. Each has an `explanation` and a `related_item` from the same stage. In an explanation write "option b", never "the first option": the engine shuffles.

## 8. The stages

### Stage 0 — Setup and orientation

4 items: 2 lessons, 2 exercises.

#### `welcome` (lesson): What Docker is for

**Goal.** Say what problem Docker solves for data work, and name the parts: image, container, registry, Compose.

**Outline**

- It works on my machine: Python 3.11 here, 3.13 there, Postgres missing on a third laptop. A container ships the program with everything it needs.
- Four words: **image** (a packaged file system plus a start command), **container** (one run of an image), **registry** (where images are downloaded from, Docker Hub here), **Compose** (several containers from one file).
- Where data people meet Docker: a local Postgres, Airflow's stack, a Spark cluster on a laptop, the job that runs in the cloud.
- How this course works: open `run.sh`, `Dockerfile`, `compose.yaml` or `facts.txt`, follow the steps at the top, run it in a second terminal, press `v`. The check removes everything named `dlearn-`, runs your file from a clean start, and looks at what Docker has.
- What this course leaves alone: containers, volumes and networks with any other name.

**Draw.** Left, three laptops with different Python versions, and `report.py` that fails on some of them. Right, the same three laptops, each with the same sealed box labelled `python 3.13 + report.py + packages`.

**Worked example.** `docker run --rm alpine:3.25.1 echo hello` in slow motion: image found or pulled, container created, `echo hello` runs, container removed.

#### `install_docker` (lesson): Install Docker and check it

**Goal.** Install Docker, start it, and tell the client from the server.

**Outline**

- Mac: install Docker Desktop, open it, wait for "Engine running". OrbStack and Colima work too.
- Windows: use WSL (Ubuntu). Either Docker Desktop with WSL integration turned on for Ubuntu, or Docker Engine installed in Ubuntu with systemd on. Run every command in Ubuntu, and keep the course folder in the Linux home folder, not under `/mnt/c`.
- Linux with Docker Engine: `docker` needs your user in the `docker` group (`sudo usermod -aG docker $USER`, then log in again). Say that this gives the user root-level power over the machine.
- Read `docker version`: a Client section and a Server section. No Server section means Docker is not started.
- Three commands to begin with: `docker pull IMAGE` downloads an image and starts nothing. `docker run IMAGE` makes a container from an image and starts it, and pulls the image first if it is missing. `docker run --name NAME IMAGE` also gives the container a name.
- `docker compose version` must print v2.20 or newer. The old command with a dash, `docker-compose`, is the old version 1 spelling. It may still work on some computers. Do not use it.
- Containers are Linux. On a Mac or Windows they run in a small Linux virtual machine that Docker manages. That is why the server says `linux`.
- Licence note: Docker Desktop is free for personal use, education and small companies. Send readers to Docker's pricing page for the current rule, do not quote numbers.

**Draw.** Your terminal (docker client) with an arrow to the Docker server inside a Linux VM box, with two containers in it. On Linux the VM box is absent (dashed outline with a note).

**Worked example.** `docker pull alpine:3.25.1`, then `docker run --name dlearn-demo alpine:3.25.1 echo hello`, then `docker rm dlearn-demo`. After that, the full output of `docker version --format '{{.Client.Version}} {{.Server.Version}} {{.Server.Os}}'`, then what the same command prints when Docker is stopped. Engine 29.8.2 says `failed to connect to the docker API at unix:///...; check if the path is correct and if the daemon is running`. Older versions say "Cannot connect to the Docker daemon". Builders: never stop Docker to see this. Run `DOCKER_HOST=unix:///tmp/no-docker.sock docker version` instead. The path differs on every computer.

#### `docker_ready` (exercise): Get Docker ready

**Goal.** Prove that Docker runs, download the course images once, and run a first container.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage0/install_docker.html`.

**`exercises/stage0/docker_ready/run.sh`**

```bash
# Exercise: Get Docker ready
#
# Download the four images this course uses, then run your first container.
#
# 1. Start Docker. Check it in a terminal:  docker version
#    You must see a Client section and a Server section.
# 2. Replace each ____ below.
#      - line 1 of the loop: the docker command that downloads an image
#      - last line: the docker command that starts a container from an image
# 3. Run this file:  bash run.sh      (about 200 MB to download, once)
# 4. Read what hello-world prints. Then press v in the course window.
#
# Run it again? Remove the old container first:  docker rm -f dlearn-hello

for image in python:3.13.18-slim-bookworm postgres:17.12-alpine nginx:1.30.9-alpine alpine:3.25.1; do
  docker ____ "$image"
done

docker ____ --name dlearn-hello hello-world
```

**Solution**

**`solutions/stage0/docker_ready/run.sh`**

```bash
for image in python:3.13.18-slim-bookworm postgres:17.12-alpine nginx:1.30.9-alpine alpine:3.25.1; do
  docker pull "$image"
done

docker run --name dlearn-hello hello-world
```

**The check**

- `compose_version`: Compose is 2.20 or newer
- `run_script`: run the learner's `run.sh`; it must end with exit code 0
- `inspect`: image `python:3.13.18-slim-bookworm`: `{{.Os}}` must match `^linux$`
- `inspect`: image `postgres:17.12-alpine`: `{{.Os}}` must match `^linux$`
- `inspect`: image `nginx:1.30.9-alpine`: `{{.Os}}` must match `^linux$`
- `inspect`: image `alpine:3.25.1`: `{{.Os}}` must match `^linux$`
- `inspect`: container `dlearn-hello`: `{{.State.Status}} {{.State.ExitCode}}` must match `^exited 0$`
- `logs`: the logs of `dlearn-hello` must match `^Hello from Docker!$`

**Why the untouched scaffold fails.** `____` is still in the file. Without that check, `docker ____` is an unknown command, and no container `dlearn-hello` exists.

**Hints**

1. Two different docker commands are missing. One downloads an image and starts nothing. The other makes a container from an image and starts it.
2. The download command is `docker pull IMAGE`. Then look at the last line: you have a name for the container and an image. Which command takes both?
3. The loop line is `docker pull "$image"`. The last line is `docker run --name dlearn-hello hello-world`.

#### `first_facts` (exercise): Where does a container run?

**Goal.** See that a container brings its own Linux file system and does not share the host's.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage0/install_docker.html`.

**`exercises/stage0/first_facts/facts.txt`**

```text
# Exercise: Where does a container run?
#
# Your computer runs macOS or Windows. What does a container see? Find out.
# Run these commands in your terminal and read the output:
#
#   docker version --format '{{.Server.Os}}'
#   docker run --rm python:3.13.18-slim-bookworm cat /etc/os-release
#   docker run --rm python:3.13.18-slim-bookworm python --version
#   docker run --rm alpine:3.25.1 cat /etc/os-release
#
# Write each answer after the = sign. Then press v.

# The operating system the Docker server reports, one word
server_os=
# What stands after ID= inside the python image, one word
python_image_distro=
# What stands after ID= inside the alpine image, one word
alpine_image_distro=
# The Python version inside the python image, numbers only (like 1.2.3)
python_version=
```

**Solution**

**`solutions/stage0/first_facts/facts.txt`**

```text
server_os=linux
python_image_distro=debian
alpine_image_distro=alpine
python_version=3.13.18
```

**The check**

- `facts`: `server_os` is `linux`, `python_image_distro` is `debian`, `alpine_image_distro` is `alpine`, `python_version` is `3.13.18`

**Why the untouched scaffold fails.** All four answers are empty.

**Hints**

1. Run the four commands one at a time. The first asks the server. The others print a file, or a version, from inside a container.
2. In the `/etc/os-release` output, find the line that starts with `ID=`. Do not use `VERSION_ID=`. Write what is after the `=`.
3. `docker run --rm alpine:3.25.1 grep ^ID= /etc/os-release` prints `ID=alpine`, so `alpine_image_distro=alpine`. Do the same with the python image. The server answer is one word, and it is not macOS or Windows.

#### Quiz topics for stage 0

- Image or container: which one runs
- What a registry is for
- What a missing Server section in `docker version` means
- Why the server says `linux` on a Mac
- `docker compose` and the old `docker-compose`
- Where to keep the course folder on WSL and why
- What `docker pull` does and does not do

### Stage 1 — Images and containers

6 items: 2 lessons, 4 exercises.

#### `images_and_containers` (lesson): Images and containers

**Goal.** Explain that one image can start many containers, and use `docker run`, `docker ps` and `docker images`.

**Outline**

- An image does not change. A container is one run of it, with its own name, its own files and its own state.
- Read an image name: `python:3.13.18-slim-bookworm` is a repository and a tag. No tag means `latest`, which changes over time. Pin exact tags.
- Take apart `docker run --rm --name NAME IMAGE COMMAND`. Flags for Docker go before the image. Words after the image go to the container.
- `-d` runs in the background and prints the container's id. `--rm` removes the container when it ends. `-it` gives you a terminal inside.
- `docker ps` lists running containers, `docker ps -a` lists stopped ones too, `docker images` lists images.
- A name can be used once. Show the real error: `Conflict. The container name "/dlearn-web" is already in use`.

**Draw.** One image box on the left, three containers on the right made from it, each with its own name and a thin "own changes" layer on top.

**Worked example.** Start two containers from `nginx:1.30.9-alpine` with the names `dlearn-a` and `dlearn-b`, read `docker ps`, remove both.

#### `run_one_off` (exercise): Run one command and leave nothing behind

**Goal.** Run a command in a container that removes itself.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage1/images_and_containers.html`.

**`exercises/stage1/run_one_off/run.sh`**

```bash
# Exercise: Run one command and leave nothing behind
#
# Print the Python version from the python:3.13.18-slim-bookworm image.
# The container must delete itself when the command ends.
#
# 1. Write one docker run command below. It needs:
#      - the flag that removes the container when it exits
#      - the name dlearn-once
#      - the image python:3.13.18-slim-bookworm
#      - the command:  python --version
# 2. Run this file:  bash run.sh
# 3. Check that it left nothing:  docker ps -a --filter name=dlearn-once
# 4. Press v.
```

**Solution**

**`solutions/stage1/run_one_off/run.sh`**

```bash
docker run --rm --name dlearn-once python:3.13.18-slim-bookworm python --version
```

**The check**

- `file_matches`: the learner's file, without comments, must match `docker (container )?run .*--name[ =]+["']?dlearn-once`
- `run_script`: run the learner's `run.sh`; it must end with exit code 0
- `output`: the output of `run.sh` must match `^Python 3\.13\.18$`
- `absent`: container `dlearn-once` must not exist

**Why the untouched scaffold fails.** The file has no docker command, so there is no output and no match for `docker run`.

**Hints**

1. The order is always: `docker run`, flags, image, command. The flag you need is short for "remove".
2. Use `--rm` and `--name dlearn-once` before the image. Put `python --version` after the image.
3. `docker run --rm --name dlearn-once IMAGE python --version`, with the image name from step 1.

#### `run_detached` (exercise): Keep a web server running

**Goal.** Start a long-running container in the background.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage1/images_and_containers.html`.

**`exercises/stage1/run_detached/run.sh`**

```bash
# Exercise: Keep a web server running in the background
#
# Start nginx so that it keeps running and gives you your terminal back.
#
# 1. Write one docker run command below:
#      - in the background (detached)
#      - named dlearn-web
#      - from the image nginx:1.30.9-alpine
# 2. Run this file:  bash run.sh
# 3. Look at it:  docker ps
# 4. Press v.
#
# Run it again? First:  docker rm -f dlearn-web
```

**Solution**

**`solutions/stage1/run_detached/run.sh`**

```bash
docker run -d --name dlearn-web nginx:1.30.9-alpine
```

**The check**

- `run_script`: run the learner's `run.sh`; it must end with exit code 0, within 60 seconds
- `inspect`: container `dlearn-web`: `{{.State.Running}} {{.Config.Image}}` must match `^true nginx:1\.30\.9-alpine$`

**Why the untouched scaffold fails.** No container `dlearn-web` exists.

**Hints**

1. Without an extra flag, nginx keeps your terminal. One short flag, for "detached", gives it back.
2. You need `-d` and `--name`, both before the image. nginx needs no command after the image: the image already has one.
3. `docker run -d --name dlearn-web` followed by the image `nginx:1.30.9-alpine`.

#### `container_lifecycle` (lesson): The life of a container

**Goal.** Follow a container from created to running to exited, and read its exit code.

**Outline**

- States: created, running, exited. Stopped is not removed: name, files and logs stay until `docker rm`.
- A container lives as long as its main process. When that process ends, the container stops. That is why `docker run -d --name dlearn-x alpine:3.25.1` stops at once.
- `docker stop` asks politely (SIGTERM, unless the image names another stop signal), waits 10 seconds, then kills (SIGKILL). `docker start` starts the same container again. `docker rm` removes it; `rm -f` kills it first.
- Exit codes: 0 is success, 1 and 2 come from the program, 126 means the command could not be run, 127 means it was not found, 137 is 128 + 9 (killed), 143 is 128 + 15 (ended by SIGTERM).
- Measured: nginx, whose stop signal is SIGQUIT, stops in less than 1 second with code 0. `sleep` as the main process ignores SIGTERM, so it stops after 10 seconds with code 137.

**Draw.** State diagram with created, running, exited, removed, and the commands on the arrows (create, start, stop, kill, rm). Highlight that exited still exists.

**Worked example.** `docker run --name dlearn-x alpine:3.25.1 sh -c 'exit 3'`, then `docker ps -a` and `docker inspect --format '{{.State.ExitCode}}' dlearn-x` prints 3.

#### `exit_codes` (exercise): Read four exit codes

**Goal.** Read exit codes and know what 0, 2, 127 and 137 mean.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage1/container_lifecycle.html`.

**`exercises/stage1/exit_codes/facts.txt`**

```text
# Exercise: Read four exit codes
#
# setup.sh starts four containers. Each one ends in a different way.
#
# 1. Run:  bash setup.sh
# 2. List them, stopped ones too:  docker ps -a --filter name=dlearn-exit
# 3. Read one exit code:
#      docker inspect --format '{{.State.ExitCode}}' dlearn-exit-ok
# 4. Write the four codes below. Then press v.

# dlearn-exit-ok: the command finished its work
ok=
# dlearn-exit-error: Python could not open a script
error=
# dlearn-exit-killed: someone ran docker kill
killed=
# dlearn-exit-notfound: the command does not exist in the image
notfound=
```

**Given**

**`exercises/stage1/exit_codes/setup.sh`**

```bash
# Starts the four containers of this exercise. Given: do not edit.
docker rm -f dlearn-exit-ok dlearn-exit-error dlearn-exit-killed dlearn-exit-notfound >/dev/null 2>&1
docker run -d --name dlearn-exit-ok alpine:3.25.1 echo done >/dev/null
docker run -d --name dlearn-exit-error python:3.13.18-slim-bookworm python missing.py >/dev/null
docker run -d --name dlearn-exit-killed alpine:3.25.1 sleep 600 >/dev/null
docker kill dlearn-exit-killed >/dev/null
docker run -d --name dlearn-exit-notfound alpine:3.25.1 lodad >/dev/null 2>&1
docker wait dlearn-exit-ok dlearn-exit-error dlearn-exit-killed >/dev/null
echo "Four containers are ready. Look: docker ps -a --filter name=dlearn-exit"
```

**Solution**

**`solutions/stage1/exit_codes/facts.txt`**

```text
ok=0
error=2
killed=137
notfound=127
```

**The check**

- `prepare`: run `setup.sh`
- `facts`: `ok` is `0`, `error` is `2`, `killed` is `137`, `notfound` is `127`

**Why the untouched scaffold fails.** All four answers are empty.

**Hints**

1. One `docker inspect` command per container. Only the name at the end changes. `docker ps -a` also shows the codes, except for one container.
2. `dlearn-exit-notfound` never started, so its status is Created and `docker ps -a` shows no code. `docker inspect` still has it.
3. Run `for c in ok error killed notfound; do docker inspect --format "$c={{.State.ExitCode}}" dlearn-exit-$c; done` and copy the four lines.

#### `stop_and_remove` (exercise): Stop one, remove one, start one

**Goal.** Tell stop, remove and start apart, and act on one container at a time.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage1/container_lifecycle.html`.

**`exercises/stage1/stop_and_remove/run.sh`**

```bash
# Exercise: Stop one, remove one, start one
#
# setup.sh makes three containers:
#   dlearn-keep     running
#   dlearn-old      running
#   dlearn-paused   created, never started
#
# 1. Run:  bash setup.sh
# 2. Write docker commands below so that:
#      - dlearn-keep is stopped, but still exists
#      - dlearn-old is gone
#      - dlearn-paused is running (the same container, not a new one)
# 3. Run this file:  bash run.sh
# 4. Look:  docker ps -a --filter name=dlearn-      Then press v.
#
# Start over:  bash setup.sh
```

**Given**

**`exercises/stage1/stop_and_remove/setup.sh`**

```bash
# Makes the three containers of this exercise. Given: do not edit.
docker rm -f dlearn-keep dlearn-old dlearn-paused >/dev/null 2>&1
docker run -d --name dlearn-keep nginx:1.30.9-alpine >/dev/null
docker run -d --name dlearn-old nginx:1.30.9-alpine >/dev/null
docker create --name dlearn-paused --label made-by=setup nginx:1.30.9-alpine >/dev/null
echo "Three containers are ready. Look: docker ps -a --filter name=dlearn-"
```

**Solution**

**`solutions/stage1/stop_and_remove/run.sh`**

```bash
docker stop dlearn-keep
docker rm -f dlearn-old
docker start dlearn-paused
```

**The check**

- `prepare`: run `setup.sh`
- `run_script`: run the learner's `run.sh`; it must end with exit code 0
- `inspect`: container `dlearn-keep`: `{{.State.Status}}` must match `^exited$`
- `absent`: container `dlearn-old` must not exist
- `inspect`: container `dlearn-paused`: `{{.State.Status}} {{index .Config.Labels "made-by"}}` must match `^running setup$`

**Why the untouched scaffold fails.** setup.sh leaves `dlearn-keep` and `dlearn-old` running and `dlearn-paused` created. An empty script changes nothing.

**Hints**

1. Three commands, one per container. Two of them have the words from the title. The third starts the container that is not running.
2. `docker run` would make a new container. To run an existing one again, use `docker start`. A running container cannot be removed without `-f`.
3. `docker stop dlearn-keep`, then `docker rm -f dlearn-old`, then `docker start` with the third name.

#### Quiz topics for stage 1

- How many containers one image can start
- What `latest` means and why to pin a tag
- Where flags go and where the command goes in `docker run`
- What `--rm` and `-d` do
- Why `docker ps` does not show a stopped container
- Exit code 127 and exit code 137
- What `docker stop` does after 10 seconds
- `docker start` and `docker run`

### Stage 2 — Look inside: logs, exec, inspect

6 items: 2 lessons, 4 exercises.

#### `logs_and_exec` (lesson): docker logs and docker exec

**Goal.** Read what a container printed, and run a command inside it while it runs.

**Outline**

- `docker logs NAME` shows what the main process wrote to stdout and stderr. It works on stopped containers too. `--tail 20`, `-f` to follow, `--since 10m`.
- A program that logs to a file inside the container shows nothing here. Python buffers its output when no terminal is attached: use `python -u` or `PYTHONUNBUFFERED=1`.
- `docker exec NAME COMMAND` starts a second process in a running container. `docker exec -it NAME sh` opens a shell. alpine images have `sh`, not `bash`.
- Who handles the `>`? In `docker exec web echo ok > file` your own shell does, and the file lands on your computer. `sh -c '...'` sends the whole line inside.
- Changes made with exec are lost when the container is removed. Fix the image instead.

**Draw.** A container box with its main process and an arrow from stdout and stderr to `docker logs`; a second small process beside it, started by `docker exec`.

**Worked example.** Start nginx, `docker exec -it dlearn-web sh`, `ls /usr/share/nginx/html`, `exit`, then `docker logs --tail 3 dlearn-web`.

#### `read_logs` (exercise): What went wrong in the load?

**Goal.** Find the cause of a failed job in its logs.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage2/logs_and_exec.html`.

**`exercises/stage2/read_logs/facts.txt`**

```text
# Exercise: What went wrong in the load?
#
# A container loaded bookings overnight. It stopped early. Its logs say why.
#
# 1. Run:  bash setup.sh
# 2. Read the logs:  docker logs dlearn-loader
#    Only the last lines:  docker logs --tail 5 dlearn-loader
# 3. Write the answers below. Then press v.

# The booking_id of the row that broke the load
bad_booking=
# The word in that row that is not a number
bad_value=
# How many rows loaded before it stopped
rows_loaded=
# The exit code of the container
exit_code=
```

**Given**

**`exercises/stage2/read_logs/load.py`**

```python
"""Pretends to load 60 bookings. One row is broken on purpose."""
import sys

for n in range(1, 61):
    booking_id = f"B{n:04d}"
    nights = "three" if n == 38 else str(1 + n % 5)
    if not nights.isdigit():
        print(f"ERROR {booking_id}: nights is '{nights}', expected a number")
        print(f"stopped after {n - 1} rows")
        sys.exit(1)
    print(f"loaded {booking_id} nights={nights}")
```

**`exercises/stage2/read_logs/setup.sh`**

```bash
# Runs the overnight load. Given: do not edit.
docker rm -f dlearn-loader >/dev/null 2>&1
docker create --name dlearn-loader python:3.13.18-slim-bookworm python /load.py >/dev/null
docker cp load.py dlearn-loader:/load.py >/dev/null 2>&1
docker start dlearn-loader >/dev/null
docker wait dlearn-loader >/dev/null
echo "The load has run. Read it: docker logs dlearn-loader"
```

**Solution**

**`solutions/stage2/read_logs/facts.txt`**

```text
bad_booking=B0038
bad_value=three
rows_loaded=37
exit_code=1
```

**The check**

- `prepare`: run `setup.sh`
- `facts`: `bad_booking` is `B0038`, `bad_value` is `three`, `rows_loaded` is `37`, `exit_code` is `1`

**Why the untouched scaffold fails.** All four answers are empty.

**Hints**

1. The interesting lines are the last ones. The loader prints one line per good row, then one line that starts with ERROR.
2. The ERROR line has the booking and the wrong value in quotes. The line after it has the number of rows. The exit code is not in the logs: ask `docker ps -a` or `docker inspect`.
3. `docker logs --tail 2 dlearn-loader` shows both lines you need. `docker inspect --format '{{.State.ExitCode}}' dlearn-loader` shows the code. Write the value without its quotes.

#### `exec_inside` (exercise): Run commands in a running container

**Goal.** Run commands in a running container, with redirection inside it.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage2/logs_and_exec.html`.

**`exercises/stage2/exec_inside/run.sh`**

```bash
# Exercise: Run commands inside a running container
#
# setup.sh starts the web server dlearn-web. Do not start a new container.
#
# 1. Run:  bash setup.sh
# 2. Look around inside it first:
#      docker exec -it dlearn-web sh      (type exit to leave)
# 3. Write two docker exec commands below:
#      a. print the nginx version:  nginx -v
#      b. write the word ok into /usr/share/nginx/html/health.txt
#         The > must run inside the container, so give the whole line to sh -c.
# 4. Run this file:  bash run.sh      Then press v.
```

**Given**

**`exercises/stage2/exec_inside/setup.sh`**

```bash
# Starts the web server. Given: do not edit.
docker rm -f dlearn-web >/dev/null 2>&1
docker run -d --name dlearn-web --label made-by=setup nginx:1.30.9-alpine >/dev/null
echo "dlearn-web is running."
```

**Solution**

**`solutions/stage2/exec_inside/run.sh`**

```bash
docker exec dlearn-web nginx -v
docker exec dlearn-web sh -c 'echo ok > /usr/share/nginx/html/health.txt'
```

**The check**

- `prepare`: run `setup.sh`
- `file_matches`: the learner's file, without comments, must match `docker (container )?exec .*nginx -v`
- `run_script`: run the learner's `run.sh`; it must end with exit code 0
- `inspect`: container `dlearn-web`: `{{.State.Status}} {{index .Config.Labels "made-by"}}` must match `^running setup$`
- `exec`: `cat /usr/share/nginx/html/health.txt` inside `dlearn-web` must match `^ok$`

**Why the untouched scaffold fails.** health.txt does not exist in the container that setup.sh starts, and the file has no `docker exec` line.

**Hints**

1. Both lines start with `docker exec dlearn-web`. The second needs a shell inside the container, because of the `>`.
2. Without `sh -c`, your own shell makes the file on your computer. Put the whole command between single quotes after `sh -c`.
3. `docker exec dlearn-web nginx -v` and `docker exec dlearn-web sh -c 'echo ok > PATH'`, where `PATH` is the path from step 3b.

#### `inspect_format` (lesson): docker inspect and --format

**Goal.** Pull one exact value out of `docker inspect`, and copy files in and out of containers.

**Outline**

- `docker inspect NAME` prints everything as JSON. `Config` is what the image and you asked for, `HostConfig` is how the host runs it, `State` is what happened, `NetworkSettings` is ports and networks, `Mounts` is storage.
- `--format '{{.State.Status}}'` follows the JSON path with dots. Names are case-sensitive. Single quotes keep your shell away from the braces.
- `{{json .Config.Env}}` prints a part as JSON.
- Memory is in bytes: `--memory 128m` shows as 134217728. 0 means no limit.
- `docker cp NAME:/path ./here` and `docker cp ./here NAME:/path`. It works on stopped containers.

**Draw.** A small JSON tree of `docker inspect` with State, Config and HostConfig, and one highlighted path from the root to `.HostConfig.Memory`.

**Worked example.** From the full JSON to the template: find `"Status": "running"` under `"State"`, write `{{.State.Status}}`.

#### `inspect_fields` (exercise): Ask Docker three exact questions

**Goal.** Turn a place in the JSON into a `--format` template.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage2/inspect_format.html`.

**`exercises/stage2/inspect_fields/run.sh`**

```bash
# Exercise: Ask Docker three exact questions
#
# setup.sh starts dlearn-api with some settings. Print three of them.
#
# 1. Run:  bash setup.sh
# 2. See everything Docker knows:  docker inspect dlearn-api
#    Find the restart policy, the memory limit and the working folder.
# 3. Replace each ____ with the path to that value, for example
#      {{.State.Status}}
# 4. Run this file:  bash run.sh      Then press v.

docker inspect --format 'restart={{____}}' dlearn-api
docker inspect --format 'memory={{____}}' dlearn-api
docker inspect --format 'workdir={{____}}' dlearn-api
```

**Given**

**`exercises/stage2/inspect_fields/setup.sh`**

```bash
# Starts dlearn-api. Given: do not edit.
docker rm -f dlearn-api >/dev/null 2>&1
docker run -d --name dlearn-api --restart unless-stopped --memory 128m --workdir /srv/api alpine:3.25.1 sleep 3600 >/dev/null
echo "dlearn-api is running."
```

**Solution**

**`solutions/stage2/inspect_fields/run.sh`**

```bash
docker inspect --format 'restart={{.HostConfig.RestartPolicy.Name}}' dlearn-api
docker inspect --format 'memory={{.HostConfig.Memory}}' dlearn-api
docker inspect --format 'workdir={{.Config.WorkingDir}}' dlearn-api
```

**The check**

- `prepare`: run `setup.sh`
- `run_script`: run the learner's `run.sh`; it must end with exit code 0
- `output`: the output of `run.sh` must match `^restart=unless-stopped$`
- `output`: the output of `run.sh` must match `^memory=134217728$`
- `output`: the output of `run.sh` must match `^workdir=/srv/api$`

**Why the untouched scaffold fails.** `____` is still in the file. Without that check, Docker answers `function "____" not defined`.

**Hints**

1. Search the output of `docker inspect dlearn-api` for `unless-stopped`, `134217728` and `/srv/api`. Then read upwards to see which block each one is in.
2. The first two are under `HostConfig`. The third is under `Config`. A path starts with a dot: `.HostConfig.Something`.
3. The restart policy is an object with a name: `.HostConfig.RestartPolicy.Name`. Memory is directly under `.HostConfig`. The folder is called `WorkingDir`.

#### `copy_out` (exercise): Rescue a file from a stopped container

**Goal.** Get a file out of a container that has stopped.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage2/inspect_format.html`.

**`exercises/stage2/copy_out/run.sh`**

```bash
# Exercise: Rescue a file from a stopped container
#
# A container wrote a report, then stopped. The file is still inside it.
#
# 1. Run:  bash setup.sh
# 2. The container is dlearn-report. The file is /out/summary.csv
# 3. Write one command below that copies it to this folder as summary.csv
#    (docker exec does not work here: the container is not running)
# 4. Run this file:  bash run.sh
# 5. Read it:  cat summary.csv      Then press v.
```

**Given**

**`exercises/stage2/copy_out/setup.sh`**

```bash
# Runs the report container, which stops when it is done. Given: do not edit.
docker rm -f dlearn-report >/dev/null 2>&1
docker run --name dlearn-report alpine:3.25.1 sh -c \
  'mkdir /out && printf "city,bookings\nHanoi,44\nDa Nang,43\nHoi An,51\nDa Lat,58\n" > /out/summary.csv'
echo "dlearn-report has finished."
```

**Solution**

**`solutions/stage2/copy_out/run.sh`**

```bash
docker cp dlearn-report:/out/summary.csv summary.csv
```

**The check**

Deletes first: `summary.csv`.

- `prepare`: run `setup.sh`
- `run_script`: run the learner's `run.sh`; it must end with exit code 0
- `file_text`: the file `summary.csv` must match `^Da Lat,58$`

**Why the untouched scaffold fails.** summary.csv is not in the exercise folder. The check deletes an older copy first.

**Hints**

1. `docker exec` needs a running container. Another command copies files and does not care about the state.
2. `docker cp SOURCE TARGET`. The container side is written `NAME:/path`.
3. `docker cp dlearn-report:/out/summary.csv` and then the target `summary.csv`.

#### Quiz topics for stage 2

- What `docker logs` shows, and what it misses
- Logs of a stopped container
- `docker exec` needs a running container
- Who handles `>` in `docker exec NAME echo ok > file`
- What happens to exec changes after `docker rm`
- Which block of `docker inspect` holds the memory limit
- What `docker cp` can do that exec cannot

### Stage 3 — Ports, environment and volumes

7 items: 2 lessons, 5 exercises.

#### `ports_and_env` (lesson): Ports and environment variables

**Goal.** Publish a container port and set up a container with environment variables.

**Outline**

- A container has its own network. nginx listens on port 80 in there, and nobody outside can reach it.
- `-p 127.0.0.1:18089:8000` reads from left to right: address on your computer, port on your computer, port in the container.
- Without an address, `-p 18089:8000` listens on every network interface. Other people on the same Wi-Fi may reach your database. Use 127.0.0.1 for local work.
- `EXPOSE` in an image is a note. It publishes nothing.
- `-e NAME=value` and `--env-file FILE`. The postgres image reads `POSTGRES_USER`, `POSTGRES_PASSWORD` and `POSTGRES_DB`, but only when its data folder is empty.
- Anyone who can run `docker inspect` can read these values. Fine for a local password, not for a real secret.

**Draw.** Browser, `127.0.0.1:18088` on the laptop edge, an arrow through to port 80 on the container edge. A second container with no published port and a closed door.

**Worked example.** A Python web server on port 8000: `docker run -d --name dlearn-demo -p 127.0.0.1:18089:8000 python:3.13.18-slim-bookworm python -m http.server 8000`, then `curl http://localhost:18089`, then `docker port dlearn-demo`.

#### `publish_port` (exercise): Open a port to your browser

**Goal.** Publish one port, only for your own computer.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage3/ports_and_env.html`.

**`exercises/stage3/publish_port/run.sh`**

```bash
# Exercise: Open a port to your browser
#
# nginx listens on port 80 inside its container. Your browser cannot reach it
# until you publish the port.
#
# 1. Write one docker run command below:
#      - detached, named dlearn-web, image nginx:1.30.9-alpine
#      - port 18088 on your computer goes to port 80 in the container
#      - only your own computer can connect: bind it to 127.0.0.1
# 2. Run this file:  bash run.sh
# 3. Open http://localhost:18088 in your browser. Then press v.
#
# Run it again? First:  docker rm -f dlearn-web
```

**Solution**

**`solutions/stage3/publish_port/run.sh`**

```bash
docker run -d --name dlearn-web -p 127.0.0.1:18088:80 nginx:1.30.9-alpine
```

**The check**

- `run_script`: run the learner's `run.sh`; it must end with exit code 0, within 60 seconds
- `inspect`: container `dlearn-web`: `{{json .HostConfig.PortBindings}}` must match `"80/tcp":\[\{"HostIp":"127\.0\.0\.1","HostPort":"18088"\}\]`
- `http`: the page `http://127.0.0.1:18088/` must match `Welcome to nginx!`, within 15 seconds

**Why the untouched scaffold fails.** No container `dlearn-web` exists, and nothing answers on 18088.

**Hints**

1. The flag is `-p`. It has three parts with colons between them. Your side comes first.
2. The three parts are the address 127.0.0.1, the port on your computer, and the port in the container.
3. `docker run -d --name dlearn-web -p 127.0.0.1:18088:80` followed by the image.

#### `env_vars` (exercise): Configure Postgres with variables

**Goal.** Start Postgres with your own user, password and database.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage3/ports_and_env.html`.

**`exercises/stage3/env_vars/run.sh`**

```bash
# Exercise: Configure Postgres with environment variables
#
# The postgres image reads its first user, password and database from
# environment variables when it starts for the first time.
#
# 1. Finish the docker run command. Set:
#      POSTGRES_USER       homestay
#      POSTGRES_PASSWORD   learn-docker
#      POSTGRES_DB         bookings
# 2. Run this file:  bash run.sh
# 3. Ask the database who you are:
#      docker exec dlearn-db psql -U homestay -d bookings -c 'select current_user'
# 4. Press v.
#
# Run it again? First:  docker rm -f -v dlearn-db

docker run -d --name dlearn-db \
  ____ \
  postgres:17.12-alpine
```

**Solution**

**`solutions/stage3/env_vars/run.sh`**

```bash
docker run -d --name dlearn-db \
  -e POSTGRES_USER=homestay -e POSTGRES_PASSWORD=learn-docker -e POSTGRES_DB=bookings \
  postgres:17.12-alpine
```

**The check**

- `run_script`: run the learner's `run.sh`; it must end with exit code 0
- `inspect`: container `dlearn-db`: `{{range .Config.Env}}{{println .}}{{end}}` must match `^POSTGRES_PASSWORD=learn-docker$`
- `sql`: the query `select current_user || '@' || current_database()` in `dlearn-db` as `homestay` on `bookings` must match `^homestay@bookings$`, within 60 seconds

**Why the untouched scaffold fails.** `____` is still in the file. Without that check, Docker answers `invalid reference format`.

**Hints**

1. One flag sets one variable. Use it three times, before the image name.
2. The flag is `-e NAME=value`, with no spaces around the `=`. If you started Postgres before with other values, remove that container and its volume first: `docker rm -f -v dlearn-db`.
3. `-e POSTGRES_USER=homestay -e POSTGRES_PASSWORD=learn-docker` and one more for `POSTGRES_DB`. Keep the backslash at the end of the line.

#### `volumes_and_mounts` (lesson): Volumes and bind mounts

**Goal.** Choose between a bind mount and a named volume, and know what disappears without one.

**Outline**

- A container's own changes live in a thin layer that is removed with the container. Show it: write `/x` in one `--rm` container, look for it in the next.
- **Bind mount**: a folder of yours appears in the container. `-v "$PWD/scripts:/work:ro"`. For code and input files. `ro` makes it read-only.
- **Named volume**: storage that Docker manages. `-v dlearn-notes:/notes`. For databases. It stays when the container goes.
- The left side decides: a path (`/...` or `./...`) is a bind mount, a plain name is a volume. A typo in a path makes `-v` create an empty folder; `--mount` stops with an error instead.
- Postgres 18 moved: images from version 18 on expect the volume at `/var/lib/postgresql`. This course pins 17, which uses `/var/lib/postgresql/data`. Check the image's page when you change the major version.
- Who owns the files? Many images run as root. On Linux and WSL, files written to a bind mount then belong to root. `--user "$(id -u):$(id -g)"` fixes it. Airflow's `AIRFLOW_UID` setting is the same idea. Docker Desktop on a Mac hides the problem.

**Draw.** Three storage places under one container: its own layer (crossed out after `docker rm`), a bind mount to a folder on the laptop, a named volume in a Docker-managed box.

**Worked example.** `docker volume create dlearn-notes`, write `/notes/a.txt` through one alpine container, read it through a second one, `docker volume rm dlearn-notes`.

#### `bind_mount` (exercise): Let a container read your files

**Goal.** Give a container read-only access to a folder.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage3/volumes_and_mounts.html`.

**`exercises/stage3/bind_mount/run.sh`**

```bash
# Exercise: Let a container read your files
#
# data/ holds bookings.csv and count.py. Run count.py in a container.
# Do not build an image and do not copy anything: mount the folder.
#
# 1. Replace ____ with a bind mount:
#      - the folder data, next to this file, appears as /data
#      - the container may read it but not change it
#    Use "$PWD/data" for the folder. Keep the quotes: your path may have spaces.
# 2. Run this file:  bash run.sh      It prints the number of bookings.
# 3. Press v.
#
# Run it again? First:  docker rm -f dlearn-count

docker run --name dlearn-count ____ python:3.13.18-slim-bookworm python /data/count.py
```

**Given**

**`exercises/stage3/bind_mount/data/count.py`**

```python
"""Count the bookings in /data/bookings.csv."""
import csv

with open("/data/bookings.csv") as f:
    print(f"{len(list(csv.DictReader(f)))} bookings")
```

- `exercises/stage3/bind_mount/data/bookings.csv` is a copy of `data/bookings.csv`

**Solution**

**`solutions/stage3/bind_mount/run.sh`**

```bash
docker run --name dlearn-count -v "$PWD/data:/data:ro" python:3.13.18-slim-bookworm python /data/count.py
```

**The check**

- `run_script`: run the learner's `run.sh`; it must end with exit code 0
- `inspect`: container `dlearn-count`: `{{range .Mounts}}{{.Type}} {{.Destination}} rw={{.RW}}{{println}}{{end}}` must match `^bind /data rw=false$`
- `logs`: the logs of `dlearn-count` must match `^240 bookings$`

**Why the untouched scaffold fails.** `____` is still in the file. Without that check, Docker answers `invalid reference format`.

**Hints**

1. The flag is `-v`. It has the same shape as a port: your side, the container's side, and one option at the end.
2. Your side is `"$PWD/data"`, the container's side is `/data`, and the option for read-only is `ro`.
3. Fill the pattern `-v "YOUR_SIDE:CONTAINER_SIDE:ro"` with the two paths from hint 2, inside one pair of quotes.

#### `named_volume` (exercise): Keep the data when the container is gone

**Goal.** Keep a database's data across two containers.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage3/volumes_and_mounts.html`.

**`exercises/stage3/named_volume/run.sh`**

```bash
# Exercise: Keep the data when the container is gone
#
# This script writes three cities with one Postgres container, removes that
# container, and reads the cities with a new one. Without a volume, the second
# container finds an empty database.
#
# 1. Replace both ____ with a volume mount:
#      - the volume is named dlearn-pgdata
#      - Postgres keeps its files in /var/lib/postgresql/data
# 2. Run this file:  bash run.sh      The last line must be 3.
# 3. Press v.
#
# Run it again? First:  docker rm -f dlearn-db-1 dlearn-db-2; docker volume rm dlearn-pgdata

set -e  # stop at the first command that fails

wait_for() {  # waits up to 60 seconds until Postgres in container $1 answers
  for _ in $(seq 60); do
    docker exec "$1" pg_isready -q -h 127.0.0.1 -U postgres && return 0
    sleep 1
  done
  return 1
}

docker run -d --name dlearn-db-1 -e POSTGRES_PASSWORD=learn-docker ____ postgres:17.12-alpine
wait_for dlearn-db-1
docker exec dlearn-db-1 psql -U postgres -c "create table city as select unnest(array['Hanoi','Hoi An','Da Lat']) as name"

docker stop dlearn-db-1
docker rm -v dlearn-db-1

docker run -d --name dlearn-db-2 -e POSTGRES_PASSWORD=learn-docker ____ postgres:17.12-alpine
wait_for dlearn-db-2
docker exec dlearn-db-2 psql -U postgres -At -c "select count(*) from city"
```

**Solution**

**`solutions/stage3/named_volume/run.sh`**

```bash
set -e  # stop at the first command that fails

wait_for() {  # waits up to 60 seconds until Postgres in container $1 answers
  for _ in $(seq 60); do
    docker exec "$1" pg_isready -q -h 127.0.0.1 -U postgres && return 0
    sleep 1
  done
  return 1
}

docker run -d --name dlearn-db-1 -e POSTGRES_PASSWORD=learn-docker -v dlearn-pgdata:/var/lib/postgresql/data postgres:17.12-alpine
wait_for dlearn-db-1
docker exec dlearn-db-1 psql -U postgres -c "create table city as select unnest(array['Hanoi','Hoi An','Da Lat']) as name"

docker stop dlearn-db-1
docker rm -v dlearn-db-1

docker run -d --name dlearn-db-2 -e POSTGRES_PASSWORD=learn-docker -v dlearn-pgdata:/var/lib/postgresql/data postgres:17.12-alpine
wait_for dlearn-db-2
docker exec dlearn-db-2 psql -U postgres -At -c "select count(*) from city"
```

**The check**

- `run_script`: run the learner's `run.sh`; it must end with exit code 0
- `output`: the output of `run.sh` must match `^3\s*\Z`
- `absent`: container `dlearn-db-1` must not exist
- `inspect`: container `dlearn-db-2`: `{{range .Mounts}}{{.Type}} {{.Name}} {{.Destination}}{{println}}{{end}}` must match `^volume dlearn-pgdata /var/lib/postgresql/data$`

**Why the untouched scaffold fails.** `____` is still in the file. Without that check, the first `docker run` fails and `set -e` stops the script.

**Hints**

1. Both containers need the same flag, with the same volume name and the same folder.
2. The left side is a plain name, not a path. Docker makes the volume by itself the first time.
3. `-v dlearn-pgdata:` followed by the folder from step 1. Put exactly the same text in both places.

#### `file_owner` (exercise): Write files you own

**Goal.** Run a container as yourself, so that its output files are yours.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage3/volumes_and_mounts.html`.

**`exercises/stage3/file_owner/run.sh`**

```bash
# Exercise: Write files you own
#
# Most images run as root. On Linux and WSL, a file that root writes into a bind
# mount belongs to root, and you cannot edit it without sudo.
# Run the container with your own user and group number instead.
#
# 1. See your numbers:  id -u      and      id -g
# 2. Replace ____ with the flag that sets the user, in the form USER:GROUP.
#    Call id -u and id -g inside the command, so it works on every computer.
# 3. Run this file:  bash run.sh
# 4. Look at the owner:  ls -l out      Then press v.
#
# Run it again? First:  docker rm -f dlearn-writer
# "Permission denied" on WSL? Root owns the old file:  rm -f out/report.txt

mkdir -p out
docker run --name dlearn-writer ____ -v "$PWD/out:/out" alpine:3.25.1 \
  sh -c 'echo "written by user $(id -u)" > /out/report.txt'
```

**Solution**

**`solutions/stage3/file_owner/run.sh`**

```bash
mkdir -p out
docker run --name dlearn-writer --user "$(id -u):$(id -g)" -v "$PWD/out:/out" alpine:3.25.1 \
  sh -c 'echo "written by user $(id -u)" > /out/report.txt'
```

**The check**

- `file_matches`: the learner's file, without comments, must match `(?s)id -u.*id -g`
- `run_script`: run the learner's `run.sh`; it must end with exit code 0
- `inspect`: container `dlearn-writer`: `{{.Config.User}}` must match `^{uid}:{gid}$`
- `file_text`: the file `out/report.txt` must match `^written by user {uid}$`

**Why the untouched scaffold fails.** `____` is still in the file. Without that check, Docker answers `invalid reference format`.

**Hints**

1. The flag is `--user`. It takes two numbers with a colon between them.
2. `$(id -u)` puts the output of `id -u` into the command. Do the same with `id -g`.
3. `--user "$(id -u):..."`, and the second half uses `id -g` in the same way.

#### Quiz topics for stage 3

- The order of the numbers in `-p`
- What 127.0.0.1 in `-p` protects
- What EXPOSE does
- When the postgres image reads POSTGRES_PASSWORD
- Bind mount or named volume: pick for code, pick for a database
- What `:ro` does
- What is lost with `docker rm`
- Why `--user` matters on Linux and WSL

### Stage 4 — Write a Dockerfile

5 items: 2 lessons, 3 exercises.

#### `dockerfile_basics` (lesson): Your first Dockerfile

**Goal.** Write a Dockerfile with FROM, WORKDIR, COPY, RUN and CMD, and build it.

**Outline**

- A Dockerfile is the recipe. `docker build -t NAME .` cooks an image from it.
- `FROM` picks the base. `WORKDIR` makes a folder and works in it. `COPY` takes files from your folder into the image. `RUN` runs a command while building. `CMD` is what a container runs when it starts.
- The dot at the end is the **build context**: the only folder COPY can read from. `COPY ../file` fails.
- `RUN` happens once, at build time. `CMD` happens at every start. That is the mistake most beginners make.
- `pip install --no-cache-dir -r requirements.txt` with exact versions (`tabulate==0.10.0`), so the image is the same next month. No virtual environment is needed: the image is the environment.
- Building again with the same name moves the name to the new image. Containers that already run keep the old one.

**Draw.** Folder with report.py and Dockerfile, arrow `docker build` to an image made of stacked instructions, arrow `docker run` to a container that prints a table.

**Worked example.** A two-line image: `FROM alpine:3.25.1` and `CMD ["echo", "hello from my image"]`, built as `dlearn-hi` and run.

#### `first_dockerfile` (exercise): Write your first Dockerfile

**Goal.** Package a script and its data as an image.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage4/dockerfile_basics.html`.

**`exercises/stage4/first_dockerfile/Dockerfile`**

```dockerfile
# Exercise: Write your first Dockerfile
#
# Build an image that runs report.py on bookings.csv. Both files are given.
#
# 1. Write these instructions below:
#      a. start from python:3.13.18-slim-bookworm
#      b. work in the folder /app
#      c. copy report.py and bookings.csv into it (one line can copy both)
#      d. when the container starts, run:  python report.py
#         Use the form with square brackets.
#    (a, b, c and d make four lines, or five if you copy the files one by one)
# 2. Build it:  docker build -t dlearn-report .
# 3. Run it:    docker run --rm dlearn-report
# 4. Press v.
```

**Given**

**`exercises/stage4/first_dockerfile/report.py`**

```python
"""Print confirmed bookings, nights and revenue per city."""
import csv
from collections import defaultdict

totals = defaultdict(lambda: [0, 0, 0])
with open("bookings.csv") as f:
    for row in csv.DictReader(f):
        if row["status"] == "confirmed":
            city = totals[row["city"]]
            city[0] += 1
            city[1] += int(row["nights"])
            city[2] += int(row["nights"]) * int(row["price_vnd"])

print("city,bookings,nights,revenue_vnd")
for name in sorted(totals):
    print(name, *totals[name], sep=",")
```

- `exercises/stage4/first_dockerfile/bookings.csv` is a copy of `data/bookings.csv`

**Solution**

**`solutions/stage4/first_dockerfile/Dockerfile`**

```dockerfile
FROM python:3.13.18-slim-bookworm
WORKDIR /app
COPY report.py bookings.csv ./
CMD ["python", "report.py"]
```

**The check**

- `build`: build the image `dlearn-report`; the build must succeed
- `inspect`: image `dlearn-report`: `{{.Config.WorkingDir}} {{json .Config.Cmd}}` must match `^/app/? \["python","report\.py"\]$`
- `image_run`: a new container from `dlearn-report` must match `^Hanoi,44,154,83500000$`

**Why the untouched scaffold fails.** The Dockerfile has only comments. Docker answers `file with no instructions`.

**Hints**

1. Write one instruction for each letter in step 1, in that order: FROM, WORKDIR, COPY, CMD.
2. `COPY a b ./` copies two files into the current folder of the image. CMD wants a list: `["program", "argument"]`, with double quotes.
3. The middle two lines are `WORKDIR /app` and `COPY report.py bookings.csv ./`. The last line is CMD with the list `["python", "report.py"]`.

#### `install_dependency` (exercise): Install a Python package in the image

**Goal.** Install pinned packages at build time.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage4/dockerfile_basics.html`.

**`exercises/stage4/install_dependency/Dockerfile`**

```dockerfile
# Exercise: Install a Python package in the image
#
# report.py now prints a table with the tabulate package. The python image does
# not have it, so the container stops with ModuleNotFoundError.
#
# 1. See the error:  docker build -t dlearn-table . && docker run --rm dlearn-table
# 2. Add two instructions between WORKDIR and the last COPY:
#      a. copy requirements.txt into the image
#      b. run pip to install from it, with --no-cache-dir
# 3. Build and run again. Then press v.

FROM python:3.13.18-slim-bookworm
WORKDIR /app

COPY report.py bookings.csv ./
CMD ["python", "report.py"]
```

**Given**

**`exercises/stage4/install_dependency/report.py`**

```python
"""Print confirmed bookings per city as a table."""
import csv
from collections import Counter

from tabulate import tabulate

with open("bookings.csv") as f:
    cities = Counter(row["city"] for row in csv.DictReader(f) if row["status"] == "confirmed")

print(tabulate(sorted(cities.items()), headers=["city", "bookings"], tablefmt="github"))
```

**`exercises/stage4/install_dependency/requirements.txt`**

```text
tabulate==0.10.0
```

- `exercises/stage4/install_dependency/bookings.csv` is a copy of `data/bookings.csv`

**Solution**

**`solutions/stage4/install_dependency/Dockerfile`**

```dockerfile
FROM python:3.13.18-slim-bookworm
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY report.py bookings.csv ./
CMD ["python", "report.py"]
```

**The check**

- `build`: build the image `dlearn-table`; the build must succeed
- `file_matches`: the learner's file, without comments, must match `pip3?\b.*\binstall\b.*(-r|--requirement)\W*[\w./]*requirements\.txt`
- `image_run`: a new container from `dlearn-table` must match `^\| Da Nang \|\s+43 \|$`
- `image_run`: a new container from `dlearn-table` with entrypoint `pip` and arguments `list --format=freeze` must match `^tabulate==0\.10\.0$`

**Why the untouched scaffold fails.** The image builds, but the container stops with `ModuleNotFoundError: No module named 'tabulate'`.

**Hints**

1. Two steps are missing: get requirements.txt into the image, then run pip there. Which instruction copies, and which one runs a command while building?
2. Add a `COPY requirements.txt .` line. Under it, add a line with `RUN pip install` and the two options from step 2b.
3. `RUN pip install --no-cache-dir -r requirements.txt`, directly after the COPY of requirements.txt.

#### `cmd_and_entrypoint` (lesson): CMD and ENTRYPOINT

**Goal.** Know what CMD and ENTRYPOINT do, alone and together.

**Outline**

- `CMD` is the default command. Words after the image name replace all of it.
- `ENTRYPOINT` is the fixed part. Words after the image name are added to it. With both, CMD holds the default arguments.
- The list form `["python", "report.py"]` runs the program directly. The plain form `python report.py` runs it through `/bin/sh -c`, and arguments after the image name are then lost for an ENTRYPOINT.
- To look inside an image that has an ENTRYPOINT: `docker run --rm -it --entrypoint sh IMAGE`. With only a CMD, `docker run --rm -it IMAGE sh` is enough.
- In the wild: the postgres image has an ENTRYPOINT script that prepares the database and then runs CMD `postgres`.

**Draw.** Table with three rows (only CMD, only ENTRYPOINT, both) and two columns (run without arguments, run with `--city Hue`), showing the final command in each cell.

**Worked example.** `alpine` with `ENTRYPOINT ["echo", "city:"]` and `CMD ["Hanoi"]`, run without and with the word `Hue`.

#### `entrypoint_args` (exercise): An image that takes arguments

**Goal.** Make an image that behaves like a command with default arguments.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage4/cmd_and_entrypoint.html`.

**`exercises/stage4/entrypoint_args/Dockerfile`**

```dockerfile
# Exercise: An image that takes arguments
#
# report.py takes a city:  python report.py --city "Da Nang"
# Today you must type all of that after the image name. Make the image behave
# like a command instead:
#
#   docker run --rm dlearn-city                       reports Hanoi (the default)
#   docker run --rm dlearn-city --city "Da Nang"      reports Da Nang
#
# 1. Replace the CMD line with two instructions, both with square brackets:
#      - the fixed part:           python report.py
#      - the default arguments:    --city Hanoi
# 2. Build it:  docker build -t dlearn-city .
# 3. Run it both ways. Then press v.

FROM python:3.13.18-slim-bookworm
WORKDIR /app
COPY report.py bookings.csv ./
CMD ["python", "report.py", "--city", "Hanoi"]
```

**Given**

**`exercises/stage4/entrypoint_args/report.py`**

```python
"""Print the confirmed bookings of one city."""
import argparse
import csv

parser = argparse.ArgumentParser()
parser.add_argument("--city", required=True)
city = parser.parse_args().city

with open("bookings.csv") as f:
    count = sum(row["city"] == city and row["status"] == "confirmed" for row in csv.DictReader(f))
print(f"{city}: {count} confirmed bookings")
```

- `exercises/stage4/entrypoint_args/bookings.csv` is a copy of `data/bookings.csv`

**Solution**

**`solutions/stage4/entrypoint_args/Dockerfile`**

```dockerfile
FROM python:3.13.18-slim-bookworm
WORKDIR /app
COPY report.py bookings.csv ./
ENTRYPOINT ["python", "report.py"]
CMD ["--city", "Hanoi"]
```

**The check**

- `build`: build the image `dlearn-city`; the build must succeed
- `image_run`: a new container from `dlearn-city` must match `^Hanoi: 44 confirmed bookings$`
- `inspect`: image `dlearn-city`: `{{json .Config.Cmd}}` must match `Hanoi`
- `image_run`: a new container from `dlearn-city` and arguments `--city Da Nang` must match `^Da Nang: 43 confirmed bookings$`

**Why the untouched scaffold fails.** With only a CMD, `--city "Da Nang"` replaces the whole command, and Docker cannot find a program called `--city`.

**Hints**

1. Words after the image name replace CMD. They do not replace the other instruction. So the program goes there.
2. Split the list in two. `python` and `report.py` must always run. `--city` and `Hanoi` are only the default.
3. `ENTRYPOINT ["python", "report.py"]`, and on the next line a CMD with a list of the other two words.

#### Quiz topics for stage 4

- RUN and CMD: build time or start time
- What the build context is
- What WORKDIR does
- Why `COPY ../file` fails
- List form and plain form of CMD
- What words after the image name do to CMD
- What they do with an ENTRYPOINT
- How to open a shell in an image with an ENTRYPOINT

### Stage 5 — Layers, cache and small images

5 items: 2 lessons, 3 exercises.

#### `layers_and_cache` (lesson): Layers and the build cache

**Goal.** Explain layers and the build cache, and order a Dockerfile by how often things change.

**Outline**

- Every `RUN` and `COPY` adds a **layer**. `docker history IMAGE` lists them with sizes. FROM brings the layers of the base.
- When you build again, Docker reuses a layer if the instruction and its input files are the same. Build output says `CACHED`.
- After the first layer that changed, everything below it is built again.
- So: what rarely changes goes first (packages), what changes daily goes last (your code).
- **`.dockerignore`** keeps files out of the build context. One pattern per line, comments with `#`. Without it, `COPY . .` takes `.env`, `.git`, `.venv` and every export. A secret in a layer stays there, even if a later line deletes the file.
- When you need a build with no cache: `docker build --no-cache`.

**Draw.** Two stacks of layers side by side after an edit to report.py. Bad order: three layers rebuilt, pip among them. Good order: one layer rebuilt, the rest marked CACHED.

**Worked example.** The Dockerfile from Stage 4 built three times: first build, nothing changed, report.py changed. Show which steps say CACHED.

#### `cache_order` (exercise): Make rebuilds fast

**Goal.** Order a Dockerfile so that a code change does not install packages again.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage5/layers_and_cache.html`.

**`exercises/stage5/cache_order/Dockerfile`**

```dockerfile
# Exercise: Make rebuilds fast
#
# This Dockerfile works, but every small edit to report.py installs the
# packages again.
#
# 1. Build it twice:  docker build -t dlearn-cache .
#    The second build says CACHED on every step after FROM.
# 2. Add a comment to the end of report.py and build again. Watch the pip step run.
# 3. Change the order (and split a line) so that editing report.py rebuilds only
#    the last layer. Keep the same files in the image.
# 4. Press v. The check edits a copy of report.py, so yours stays as it is.

FROM python:3.13.18-slim-bookworm
WORKDIR /app
COPY requirements.txt report.py bookings.csv ./
RUN pip install --no-cache-dir -r requirements.txt
CMD ["python", "report.py"]
```

**Given**

- `exercises/stage5/cache_order/bookings.csv` is a copy of `data/bookings.csv`
- `exercises/stage5/cache_order/report.py` is a copy of `exercises/stage4/install_dependency/report.py`
- `exercises/stage5/cache_order/requirements.txt` is a copy of `exercises/stage4/install_dependency/requirements.txt`

**Solution**

**`solutions/stage5/cache_order/Dockerfile`**

```dockerfile
FROM python:3.13.18-slim-bookworm
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY report.py bookings.csv ./
CMD ["python", "report.py"]
```

**The check**

- `layers_reused`: build a copy twice with an edit to `report.py` in between: exactly 1 layer may differ
- `image_run`: `ls -A /app` in a new container from `dlearn-cache` must list `bookings.csv`, `report.py` and `requirements.txt`, and nothing else
- `image_run`: a new container from `dlearn-cache` must match `^\| Hanoi\s+\|\s+44 \|$`

**Why the untouched scaffold fails.** All three files are copied in one layer above pip, so an edit to report.py rebuilds two layers. The rule allows one.

**Hints**

1. Look at what the pip step reads. Which of the three files does pip need? Only that file has to be there before the pip step.
2. Split the `COPY` line in two. The first part goes above `RUN pip install`, the second part goes below it.
3. The order after `WORKDIR /app` is: `COPY requirements.txt .`, then the `RUN` line, then a `COPY` with `report.py bookings.csv ./`, then `CMD`.

#### `dockerignore` (exercise): Keep files out of the image

**Goal.** Keep secrets and junk out of an image.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage5/layers_and_cache.html`.

**`exercises/stage5/dockerignore/.dockerignore`**

```text
# Exercise: Keep files out of the image
#
# The Dockerfile here says COPY . . so everything in this folder goes into the
# image: a password file, a virtual environment and raw exports.
#
# 1. Run:  bash setup.sh      It makes db.secret, .venv/ and raw/
# 2. Build and look:
#      docker build -t dlearn-ignore .
#      docker run --rm dlearn-ignore ls -A
# 3. Below, write one line for each thing that must stay out:
#      db.secret, the .venv folder, the raw folder, and Dockerfile
# 4. Build and look again. Only report.py, bookings.csv, setup.sh and
#    .dockerignore should be left. Then press v.
```

**Given**

**`exercises/stage5/dockerignore/Dockerfile`**

```dockerfile
FROM python:3.13.18-slim-bookworm
WORKDIR /app
COPY . .
CMD ["python", "report.py"]
```

**`exercises/stage5/dockerignore/setup.sh`**

```bash
# Makes files that must not reach the image. Given: do not edit.
mkdir -p .venv/lib raw
echo "not a real package" > .venv/lib/package.py
echo "password=learn-docker" > db.secret
echo "one raw export" > raw/export_2026_01.csv
echo "Made db.secret, .venv/ and raw/."
```

- `exercises/stage5/dockerignore/bookings.csv` is a copy of `data/bookings.csv`
- `exercises/stage5/dockerignore/report.py` is a copy of `exercises/stage4/first_dockerfile/report.py`

**Solution**

**`solutions/stage5/dockerignore/.dockerignore`**

```text
db.secret
.venv
raw
Dockerfile
```

**The check**

Deletes first: `.venv`, `raw`, `db.secret`.

- `prepare`: run `setup.sh`
- `build`: build the image `dlearn-ignore`; the build must succeed
- `image_run`: a new container from `dlearn-ignore` with entrypoint `ls` and arguments `-A /app` must not match `^(db\.secret|\.venv|raw|Dockerfile)$`
- `image_run`: a new container from `dlearn-ignore` must match `^Hanoi,44,154,83500000$`

**Why the untouched scaffold fails.** The file has only comments, so `COPY . .` takes everything, and `ls -A` shows db.secret, .venv, raw and Dockerfile.

**Hints**

1. Read step 3 in the file. Write one name per line, without a comment sign. A folder name covers everything in that folder.
2. You need four lines, one for each thing in step 3. Do not use a pattern like `*.csv`: the report needs `bookings.csv`.
3. The first two lines are `db.secret` and `.venv`. Write the other two in the same way.

#### `smaller_images` (lesson): Small images and multi-stage builds

**Goal.** Make an image smaller by choosing a base and using a multi-stage build.

**Outline**

- Why size matters: every download, on every laptop and every server, and more programs mean more security updates.
- Bases: the full python image, `-slim` (Debian without build tools), `-alpine` (another C library, so some Python packages have no ready-made wheel and must be compiled). For data work, start with slim.
- A file deleted in a later `RUN` is hidden, not gone. The layer that made it still ships. Make and delete in one RUN, or use a second stage.
- **Multi-stage build**: several `FROM` lines. `FROM ... AS build` names a stage. `COPY --from=build /path .` takes one file out of it. Only the last stage becomes your image.
- Good uses for data people: compile a package, download a big file and keep a small extract, build a dbt docs site and serve it with nginx.

**Draw.** Stage `build` with raw.csv, scripts and summary.csv; an arrow carries only summary.csv into a small final stage. The build stage is greyed out with "not shipped".

**Worked example.** Three Dockerfiles that make a 20 MB file: keep it, delete it in a second RUN, make and delete it in one RUN. Compare the layer sizes with `docker history`.

#### `multi_stage` (exercise): Leave the raw data behind

**Goal.** Ship the result of a build without the data that made it.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage5/smaller_images.html`.

**`exercises/stage5/multi_stage/Dockerfile`**

```dockerfile
# Exercise: Leave the raw data behind
#
# This image makes a big raw file, sums it up, and then only needs the summary.
# The raw file still ships with the image. Deleting it in a later RUN does not
# help: the layer that made it is still there.
#
# 1. Build and look:
#      docker build -t dlearn-stages .
#      docker run --rm --entrypoint ls dlearn-stages -lh /app
# 2. Split the Dockerfile into two stages:
#      - the first stage, named build, does everything up to summarise.py
#      - the second stage starts again from the same python image, copies only
#        /app/summary.csv out of the build stage, and has the CMD line
# 3. Build and look again. Then press v.

FROM python:3.13.18-slim-bookworm
WORKDIR /app
COPY make_raw.py summarise.py ./
RUN python make_raw.py
RUN python summarise.py
CMD ["cat", "summary.csv"]
```

**Given**

**`exercises/stage5/multi_stage/make_raw.py`**

```python
"""Write raw.csv: 400,000 fake page views. Same seed, same file."""
import random

rng = random.Random(7)
cities = ["Hanoi", "Da Nang", "Hoi An", "Da Lat"]
with open("raw.csv", "w") as f:
    f.write("view_id,city,seconds\n")
    for n in range(400_000):
        f.write(f"{n:08d},{cities[int(rng.random() * 4)]},{int(rng.random() * 300)}\n")
```

**`exercises/stage5/multi_stage/summarise.py`**

```python
"""Write summary.csv: page views per city."""
import csv
from collections import Counter

with open("raw.csv") as f:
    views = Counter(row["city"] for row in csv.DictReader(f))
with open("summary.csv", "w") as f:
    f.write("city,views\n")
    for city in sorted(views):
        f.write(f"{city},{views[city]}\n")
```

**Solution**

**`solutions/stage5/multi_stage/Dockerfile`**

```dockerfile
FROM python:3.13.18-slim-bookworm AS build
WORKDIR /app
COPY make_raw.py summarise.py ./
RUN python make_raw.py
RUN python summarise.py

FROM python:3.13.18-slim-bookworm
WORKDIR /app
COPY --from=build /app/summary.csv .
CMD ["cat", "summary.csv"]
```

**The check**

- `build`: build the image `dlearn-stages`; the build must succeed
- `file_matches`: the learner's file, without comments, must match `(?i)^\s*COPY\s.*--from=build\s`
- `image_run`: a new container from `dlearn-stages` with entrypoint `ls` and arguments `-A /app` must match `\Asummary\.csv\s*\Z`
- `image_run`: a new container from `dlearn-stages` must match `^Hanoi,100126$`

**Why the untouched scaffold fails.** The image has one stage. `/app` holds raw.csv, both scripts and summary.csv. (The scaffold prints the right summary, so only the other checks fail.)

**Hints**

1. You need a second `FROM` line. Everything above it is the build stage and does not ship.
2. Name the first stage: `FROM python:3.13.18-slim-bookworm AS build`. After the second `FROM`, set `WORKDIR` again, because a new stage starts without your files.
3. The copy line in the last stage is `COPY --from=build /app/summary.csv .` and `CMD` goes after it.

#### Quiz topics for stage 5

- Which layers are built again after a change
- Where the pip step belongs
- What `CACHED` means
- What `.dockerignore` protects
- Is a secret gone after `RUN rm`
- slim and alpine for Python data work
- Which stage becomes the image
- What `COPY --from=build` does

### Stage 6 — Networks and Docker Compose

7 items: 3 lessons, 4 exercises.

#### `networks` (lesson): Container networks

**Goal.** Connect two containers by name on a network of their own.

**Outline**

- By default, every container joins a network called `bridge`. Names do not work there: `ping: bad address 'dlearn-db'`.
- On a network you create, Docker runs a small name server. A container's name is its host name.
- `docker network create NAME`, then `--network NAME` on each `docker run`.
- Inside a container, `localhost` is that container. It is not your computer and not the container next to it.
- Between containers, use the container's port (5432), not the published one (15432). No `-p` is needed.
- From a container to your own computer: `host.docker.internal` on Docker Desktop. On Linux, add `--add-host host.docker.internal:host-gateway`.

**Draw.** Laptop with a network box that holds `dlearn-db` and `dlearn-client`. A blue arrow `dlearn-db:5432` between them. A second arrow from psql on the laptop to `localhost:15432`, which leads to the same container.

**Worked example.** Two alpine containers: `ping` by name fails on the default network and works on a created one.

#### `two_containers` (exercise): Two containers that talk by name

**Goal.** Let a client reach a database by its container name.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage6/networks.html`.

**`exercises/stage6/two_containers/run.sh`**

```bash
# Exercise: Two containers that talk by name
#
# A client container must reach a Postgres container by its name, dlearn-db.
# Names work only on a network that you create.
#
# 1. Replace each ____:
#      a. the command that creates the network dlearn-net
#      b. the flag that starts dlearn-db on that network
#      c. the same flag for the client
#      d. the host name the client connects to
# 2. Run this file:  bash run.sh
#    The last line must end with: accepting connections
# 3. Press v.
#
# Run it again? First:  docker rm -f -v dlearn-db; docker network rm dlearn-net

docker ____

docker run -d --name dlearn-db ____ -e POSTGRES_PASSWORD=learn-docker postgres:17.12-alpine

# Tries for up to 60 seconds, because Postgres needs a moment to start.
docker run --rm --name dlearn-client ____ postgres:17.12-alpine \
  sh -c 'for i in $(seq 60); do pg_isready -h ____ && exit 0; sleep 1; done; exit 1'
```

**Solution**

**`solutions/stage6/two_containers/run.sh`**

```bash
docker network create dlearn-net

docker run -d --name dlearn-db --network dlearn-net -e POSTGRES_PASSWORD=learn-docker postgres:17.12-alpine

# Tries for up to 60 seconds, because Postgres needs a moment to start.
docker run --rm --name dlearn-client --network dlearn-net postgres:17.12-alpine \
  sh -c 'for i in $(seq 60); do pg_isready -h dlearn-db && exit 0; sleep 1; done; exit 1'
```

**The check**

- `run_script`: run the learner's `run.sh`; it must end with exit code 0
- `output`: the output of `run.sh` must match `^dlearn-db:5432 - accepting connections$`
- `inspect`: container `dlearn-db`: `{{json .NetworkSettings.Networks}}` must match `"dlearn-net"`

**Why the untouched scaffold fails.** `____` is still in the file. Without that check, `docker ____` is unknown and both `docker run` lines fail.

**Hints**

1. First make the network. Then both containers must join it. The host name is the other container's name.
2. The first line is `docker network create` and a name. The flag to join is `--network` and the same name.
3. `docker network create dlearn-net`, then `--network dlearn-net` in both `docker run` lines, and `-h dlearn-db` for the client.

#### `compose_basics` (lesson): Docker Compose

**Goal.** Describe a stack in compose.yaml and run it with `docker compose`.

**Outline**

- Compose turns long `docker run` lines into a file you can keep in Git.
- Map the flags: `--name` becomes the service name, `-e` becomes `environment`, `-p` becomes `ports`, `-v` becomes `volumes`, the image stays `image`, `docker build` becomes `build`.
- YAML rules that matter: spaces, never tabs; two spaces per level; quotes around ports.
- `docker compose up -d`, `ps`, `logs SERVICE`, `down`. Run them in the folder of the file.
- `name:` sets the project. Compose puts it in front of everything: container `dlearn-stack-db-1`, volume `dlearn-stack_pgdata`, network `dlearn-stack_default`.
- Compose makes one network per project. The service name is the host name.
- A volume needs two entries: the mount in the service, and its name under `volumes:` at the bottom.
- Older files start with `version:`. Compose ignores it now and prints a warning.

**Draw.** Left, the `docker run` line with coloured flags. Right, compose.yaml with the same colours on the matching keys.

**Worked example.** nginx with one port and one read-only bind mount, first as `docker run`, then as compose.yaml.

#### `compose_first` (exercise): From docker run to compose

**Goal.** Translate a `docker run` line into a compose service.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage6/compose_basics.html`.

**`exercises/stage6/compose_first/compose.yaml`**

```yaml
# Exercise: From docker run to compose
#
# Turn this command into a compose file:
#
#   docker run -d -p 127.0.0.1:15432:5432 \
#     -e POSTGRES_USER=homestay -e POSTGRES_PASSWORD=learn-docker -e POSTGRES_DB=bookings \
#     postgres:17.12-alpine
#
# 1. Under db, add the keys image, environment and ports.
#    Put quotes around the port line.
# 2. Check that Docker can read the file:  docker compose config
# 3. Start it:  docker compose up -d       Look:  docker compose ps
# 4. Press v.
#
# Start over:  docker compose down -v

name: dlearn-first

services:
  db:
```

**Solution**

**`solutions/stage6/compose_first/compose.yaml`**

```yaml
name: dlearn-first

services:
  db:
    image: postgres:17.12-alpine
    environment:
      POSTGRES_USER: homestay
      POSTGRES_PASSWORD: learn-docker
      POSTGRES_DB: bookings
    ports:
      - "127.0.0.1:15432:5432"
```

**The check**

- `compose_up`: `docker compose up -d --build` must succeed
- `inspect`: container `dlearn-first-db-1`: `{{json .HostConfig.PortBindings}}` must match `"5432/tcp":\[\{"HostIp":"127\.0\.0\.1","HostPort":"15432"\}\]`
- `sql`: the query `select current_user || '@' || current_database()` in `dlearn-first-db-1` as `homestay` on `bookings` must match `^homestay@bookings$`, within 60 seconds

**Why the untouched scaffold fails.** `db:` has no keys. Compose answers `services.db must be a mapping`.

**Hints**

1. Three keys under `db`, each four spaces from the left: image, environment, ports.
2. Under environment, write `NAME: value` with six spaces in front. Under ports, write a list item: a dash, a space, and the text in quotes.
3. The ports item is `- "127.0.0.1:15432:5432"`. The environment has three lines, the first is `POSTGRES_USER: homestay`.

#### `compose_stack` (exercise): A database and a loader in one stack

**Goal.** Run a database and a job that writes into it, with data that survives.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage6/compose_basics.html`.

**`exercises/stage6/compose_stack/compose.yaml`**

```yaml
# Exercise: A database and a loader in one stack
#
# The folder load/ has a Dockerfile and a Python script that writes 240 bookings
# into Postgres. Run it next to the database.
#
# 1. Add a second service named load:
#      - build it from the folder ./load
#      - give it these environment variables:
#          DB_HOST       the name of the database service
#          DB_PASSWORD   learn-docker
# 2. Keep the database files in a named volume called pgdata:
#      - mount it in db at /var/lib/postgresql/data
#      - declare it at the bottom of the file, under volumes:
# 3. Start it:  docker compose up -d --build
#    Read the loader:  docker compose logs load
# 4. Press v.
#
# Start over:  docker compose down -v

name: dlearn-stack

services:
  db:
    image: postgres:17.12-alpine
    environment:
      POSTGRES_USER: homestay
      POSTGRES_PASSWORD: learn-docker
      POSTGRES_DB: bookings
```

**Given**

**`exercises/stage6/compose_stack/load/Dockerfile`**

```dockerfile
FROM python:3.13.18-slim-bookworm
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY load.py bookings.csv ./
CMD ["python", "load.py"]
```

**`exercises/stage6/compose_stack/load/load.py`**

```python
"""Load bookings.csv into Postgres. Tries for 60 seconds until the database answers."""
import os
import time

import psycopg

settings = dict(host=os.environ["DB_HOST"], password=os.environ["DB_PASSWORD"],
                user="homestay", dbname="bookings", connect_timeout=5)

for attempt in range(1, 61):
    try:
        conn = psycopg.connect(**settings)
        break
    except psycopg.OperationalError as e:
        print(f"try {attempt}: {str(e).splitlines()[0]}", flush=True)
        time.sleep(1)
else:
    raise SystemExit("the database never answered")

with conn, open("bookings.csv") as f:
    conn.execute("drop table if exists bookings")
    conn.execute("create table bookings (booking_id text primary key, city text, booked_on date,"
                 " nights int, price_vnd int, status text)")
    with conn.cursor().copy("copy bookings from stdin with (format csv, header)") as copy:
        copy.write(f.read())
    count = conn.execute("select count(*) from bookings").fetchone()[0]
print(f"loaded {count} bookings")
```

**`exercises/stage6/compose_stack/load/requirements.txt`**

```text
psycopg[binary]==3.3.10
```

- `exercises/stage6/compose_stack/load/bookings.csv` is a copy of `data/bookings.csv`

**Solution**

**`solutions/stage6/compose_stack/compose.yaml`**

```yaml
name: dlearn-stack

services:
  db:
    image: postgres:17.12-alpine
    environment:
      POSTGRES_USER: homestay
      POSTGRES_PASSWORD: learn-docker
      POSTGRES_DB: bookings
    volumes:
      - pgdata:/var/lib/postgresql/data

  load:
    build: ./load
    environment:
      DB_HOST: db
      DB_PASSWORD: learn-docker

volumes:
  pgdata:
```

**The check**

- `compose_config`: `services/load/build/context` must match `/load$`
- `compose_up`: `docker compose up -d --build` must succeed
- `inspect`: container `dlearn-stack-load-1`: `{{.State.Status}} {{.State.ExitCode}}` must match `^exited 0$`, within 90 seconds
- `sql`: the query `select count(*) from bookings` in `dlearn-stack-db-1` as `homestay` on `bookings` must match `^240$`
- `inspect`: container `dlearn-stack-db-1`: `{{range .Mounts}}{{.Type}} {{.Name}} {{.Destination}}{{println}}{{end}}` must match `^volume dlearn-stack_pgdata /var/lib/postgresql/data$`

**Why the untouched scaffold fails.** There is no service `load` and no volume.

**Hints**

1. `load` stands at the same level as `db`. Its host for the database is not an address, it is the name of the other service.
2. `build: ./load` takes the place of `image`. For the volume you need two places: a list under `db`, and a `volumes:` block at the left edge of the file.
3. In db: `volumes:` with the item `- pgdata:/var/lib/postgresql/data`. At the bottom: `volumes:` and under it `pgdata:` with nothing after it. In load: `DB_HOST: db`.

#### `env_files` (lesson): Variables and .env files

**Goal.** Keep settings out of compose.yaml with variables, defaults and `.env`.

**Outline**

- Compose replaces `${NAME}` in the file with a value. It looks in your shell first, then in a file called `.env` next to compose.yaml.
- `${WEB_PORT:-18088}` has a default. `${API_KEY:?message}` stops with your message when the value is missing. A plain `${NAME}` becomes empty text and a warning.
- `.env` fills in compose.yaml. It does not reach the container by itself. For that, use `environment:` or `env_file: app.env`. This is the point most people mix up.
- Commit `env.example` with harmless values. Put `.env` in `.gitignore`.
- `docker compose config` prints the file after all replacements. Use it before you guess. It prints passwords too, so do not paste it in a chat.

**Draw.** Three sources (shell, `.env`, default) in a queue with an arrow into compose.yaml, then a second, separate arrow from `environment:` into the container.

**Worked example.** `${WEB_PORT:-18088}` with nothing set, with `.env`, and with `WEB_PORT=18089 docker compose config`. Show the published port each time.

#### `compose_env` (exercise): Take the password out of the file

**Goal.** Move a password and a port into variables.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage6/env_files.html`.

**`exercises/stage6/compose_env/compose.yaml`**

```yaml
# Exercise: Take the password out of the file
#
# This file has a password in it, so it cannot go to Git. Move it to .env, a file
# that Compose reads by itself and that Git ignores.
#
# 1. Make your .env from the example:  cp env.example .env
#    It sets POSTGRES_PASSWORD. Read it.
# 2. Below, replace the password with the variable POSTGRES_PASSWORD.
#    If it is missing, Compose must stop with the message: set it in .env
# 3. Replace your computer's port 15432 with the variable DB_PORT, default 15432.
# 4. See the result:  docker compose config
#    Try another port:  DB_PORT=15999 docker compose config
# 5. Press v.

name: dlearn-env

services:
  db:
    image: postgres:17.12-alpine
    environment:
      POSTGRES_USER: homestay
      POSTGRES_PASSWORD: learn-docker
      POSTGRES_DB: bookings
    ports:
      - "127.0.0.1:15432:5432"
```

**Given**

**`exercises/stage6/compose_env/env.example`**

```text
POSTGRES_PASSWORD=from-the-env-file
```

**`exercises/stage6/compose_env/setup.sh`**

```bash
# Used by the check: makes .env if you have not made it yet. Given: do not edit.
[ -f .env ] || cp env.example .env
```

**Solution**

**`solutions/stage6/compose_env/compose.yaml`**

```yaml
name: dlearn-env

services:
  db:
    image: postgres:17.12-alpine
    environment:
      POSTGRES_USER: homestay
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:?set it in .env}
      POSTGRES_DB: bookings
    ports:
      - "127.0.0.1:${DB_PORT:-15432}:5432"
```

**The check**

- `prepare`: run `setup.sh`
- `file_matches`: the learner's file, without comments, must not match `learn-docker`
- `file_matches`: the learner's file, without comments, must match `POSTGRES_PASSWORD["']?\s*[:=]\s*["']?\$\{POSTGRES_PASSWORD:?\?`
- `compose_config`: `services/db/environment/POSTGRES_PASSWORD` in `docker compose config` with `POSTGRES_PASSWORD=check-value` must match `^check-value$`
- `compose_config`: `services/db/ports/0/published` in `docker compose config` with `POSTGRES_PASSWORD=check-value` must match `^15432$`
- `compose_config`: `services/db/ports/0/published` in `docker compose config` with `POSTGRES_PASSWORD=check-value` and `DB_PORT=15999` must match `^15999$`. The check passes `--env-file /dev/null`, so the learner's `.env` is not read

**Why the untouched scaffold fails.** The password `learn-docker` is still in the file, and `config` ignores both variables.

**Hints**

1. Compose reads `${NAME}`. Two extra signs after the name give a default or an error message.
2. `:-` means "or use this value". `:?` means "or stop with this message". The password must stop, the port has a default.
3. `POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:?set it in .env}`. The port line is the old one with `15432` replaced by `${DB_PORT:-15432}`.

#### Quiz topics for stage 6

- What `localhost` means inside a container
- Why names fail on the default network
- Which port to use between containers
- What a service name does on the network
- The two places a named volume appears in compose.yaml
- `${A:-x}` and `${A:?x}`
- Does `.env` reach the container by itself
- What `docker compose config` shows

### Stage 7 — Healthchecks and a full stack

6 items: 2 lessons, 4 exercises.

#### `healthchecks` (lesson): Healthchecks and start order

**Goal.** Add a healthcheck and make one service wait for another.

**Outline**

- Started is not ready. Postgres needs a few seconds on first start, and a loader that connects at once gets "Connection refused".
- A **healthcheck** is a command Docker runs in the container again and again. Exit code 0 means healthy. States: starting, healthy, unhealthy.
- The keys: `test`, `interval`, `timeout`, `retries`, `start_period`. `["CMD", ...]` runs a program directly. `["CMD-SHELL", "..."]` runs it in a shell.
- For Postgres, use `pg_isready -h 127.0.0.1`. On first start the image runs a temporary server that listens only on a socket file, then restarts. Without `-h`, `pg_isready` can say yes to the temporary one. (Measured in a loop: socket yes and TCP no, then both no, then both yes.)
- `depends_on: [db]` only orders the starts. `condition: service_healthy` waits for the check. `condition: service_completed_successfully` waits for a job to end with code 0.
- A healthcheck does not restart anything. `restart: unless-stopped` acts when the process ends, not when it is unhealthy.

**Draw.** Timeline of the first seconds of Postgres: process starts, temporary server (socket only), restart, ready on 5432. Above it, two loaders: one starts at once and fails, one waits for healthy.

**Worked example.** nginx with `wget -q --spider http://127.0.0.1/` as the healthcheck, and `docker compose ps` while it goes from starting to healthy.

#### `healthcheck_db` (exercise): Teach Docker when Postgres is ready

**Goal.** Give Postgres a healthcheck that is only true when it is ready.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage7/healthchecks.html`.

**`exercises/stage7/healthcheck_db/compose.yaml`**

```yaml
# Exercise: Teach Docker when Postgres is ready
#
# "Up" only means that the process started. Add a healthcheck, so Docker knows
# when the database answers.
#
# 1. Add a healthcheck to db that runs this command:
#      pg_isready -h 127.0.0.1 -U homestay -d bookings
#    Check every 2 seconds, give each try 3 seconds, allow 15 tries.
#    (-h 127.0.0.1 matters: the lesson says why.)
# 2. Start it:  docker compose up -d
# 3. Watch the status go from starting to healthy:  docker compose ps
# 4. Press v.
#
# Start over:  docker compose down -v

name: dlearn-health

services:
  db:
    image: postgres:17.12-alpine
    environment:
      POSTGRES_USER: homestay
      POSTGRES_PASSWORD: learn-docker
      POSTGRES_DB: bookings
```

**Solution**

**`solutions/stage7/healthcheck_db/compose.yaml`**

```yaml
name: dlearn-health

services:
  db:
    image: postgres:17.12-alpine
    environment:
      POSTGRES_USER: homestay
      POSTGRES_PASSWORD: learn-docker
      POSTGRES_DB: bookings
    healthcheck:
      test: ["CMD", "pg_isready", "-h", "127.0.0.1", "-U", "homestay", "-d", "bookings"]
      interval: 2s
      timeout: 3s
      retries: 15
```

**The check**

- `compose_up`: `docker compose up -d --build` must succeed
- `inspect`: container `dlearn-health-db-1`: `{{json .Config.Healthcheck.Test}}` must match `pg_isready.*-h.*127\.0\.0\.1`
- `inspect`: container `dlearn-health-db-1`: `{{with .Config.Healthcheck}}{{.Interval}} {{.Timeout}} {{.Retries}}{{end}}` must match `^2s 3s 15$`
- `inspect`: container `dlearn-health-db-1`: `{{if .State.Health}}{{.State.Health.Status}}{{else}}no healthcheck{{end}}` must match `^healthy$`, within 60 seconds

**Why the untouched scaffold fails.** The container has no healthcheck, so its test is `null` and there is no health status.

**Hints**

1. `healthcheck:` stands at the same level as `image:`. The command goes in the key `test`.
2. Write the command as a list that starts with "CMD". Then the keys `interval: 2s`, `timeout: 3s`, `retries: 15`.
3. `test: ["CMD", "pg_isready", "-h", "127.0.0.1", "-U", "homestay", "-d", "bookings"]`, plus the three keys from hint 2.

#### `wait_for_db` (exercise): Make the loader wait

**Goal.** Start a job only when the database is healthy.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage7/healthchecks.html`.

**`exercises/stage7/wait_for_db/compose.yaml`**

```yaml
# Exercise: Make the loader wait
#
# This loader tries once. Postgres is not ready yet, so the load fails:
#
#   docker compose up -d --build
#   docker compose logs load        "Connection refused"
#
# 1. Change depends_on, so load starts only when db is healthy.
# 2. Start from zero and look again:
#      docker compose down -v
#      docker compose up -d --build
#      docker compose logs load     "loaded 240 bookings"
# 3. Press v.

name: dlearn-wait

services:
  db:
    image: postgres:17.12-alpine
    environment:
      POSTGRES_USER: homestay
      POSTGRES_PASSWORD: learn-docker
      POSTGRES_DB: bookings
    healthcheck:
      test: ["CMD", "pg_isready", "-h", "127.0.0.1", "-U", "homestay", "-d", "bookings"]
      interval: 2s
      timeout: 3s
      retries: 15

  load:
    build: ./load
    environment:
      DB_HOST: db
      DB_PASSWORD: learn-docker
    depends_on:
      - db
```

**Given**

**`exercises/stage7/wait_for_db/load/load.py`**

```python
"""Load bookings.csv into Postgres. Connects once: the database must be ready."""
import os

import psycopg

with psycopg.connect(host=os.environ["DB_HOST"], password=os.environ["DB_PASSWORD"],
                     user="homestay", dbname="bookings", connect_timeout=5) as conn, open("bookings.csv") as f:
    conn.execute("drop table if exists bookings")
    conn.execute("create table bookings (booking_id text primary key, city text, booked_on date,"
                 " nights int, price_vnd int, status text)")
    with conn.cursor().copy("copy bookings from stdin with (format csv, header)") as copy:
        copy.write(f.read())
    count = conn.execute("select count(*) from bookings").fetchone()[0]
print(f"loaded {count} bookings")
```

- `exercises/stage7/wait_for_db/load/Dockerfile` is a copy of `exercises/stage6/compose_stack/load/Dockerfile`
- `exercises/stage7/wait_for_db/load/bookings.csv` is a copy of `data/bookings.csv`
- `exercises/stage7/wait_for_db/load/requirements.txt` is a copy of `exercises/stage6/compose_stack/load/requirements.txt`

**Solution**

**`solutions/stage7/wait_for_db/compose.yaml`**

```yaml
name: dlearn-wait

services:
  db:
    image: postgres:17.12-alpine
    environment:
      POSTGRES_USER: homestay
      POSTGRES_PASSWORD: learn-docker
      POSTGRES_DB: bookings
    healthcheck:
      test: ["CMD", "pg_isready", "-h", "127.0.0.1", "-U", "homestay", "-d", "bookings"]
      interval: 2s
      timeout: 3s
      retries: 15

  load:
    build: ./load
    environment:
      DB_HOST: db
      DB_PASSWORD: learn-docker
    depends_on:
      db:
        condition: service_healthy
```

**The check**

- `compose_config`: `services/load/depends_on/db/condition` in `docker compose config` must match `^service_healthy$`
- `compose_up`: `docker compose up -d --build` must succeed
- `inspect`: container `dlearn-wait-load-1`: `{{.State.Status}} {{.State.ExitCode}}` must match `^exited 0$`, within 30 seconds
- `sql`: the query `select count(*) from bookings` in `dlearn-wait-db-1` as `homestay` on `bookings` must match `^240$`

**Why the untouched scaffold fails.** The short form `- db` means the condition `service_started`. The loader connects once, too early, and ends with code 1.

**Hints**

1. `depends_on` has a longer form. In place of a list, it takes the service name as a key with settings under it.
2. Under `depends_on:` write `db:` without a dash. Under that, the key `condition`.
3. The condition you need is `service_healthy`.

#### `serve_results` (exercise): Database, loader and API

**Goal.** Chain three services: database, one-time load, API.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage7/healthchecks.html`.

**`exercises/stage7/serve_results/compose.yaml`**

```yaml
# Exercise: Database, loader and API
#
# Add the last piece: a small API that answers with bookings per city. It must
# start only after the load has finished without an error.
#
# 1. Add a service named api:
#      - build it from ./api
#      - DB_HOST and DB_PASSWORD, the same values as load
#      - it listens on port 8000 in the container; publish that on your
#        computer as 18088, for 127.0.0.1 only
#      - it depends on load, with the condition that load completed successfully
# 2. Start it:  docker compose up -d --build
# 3. Open http://localhost:18088/cities in your browser. Then press v.
#
# Start over:  docker compose down -v

name: dlearn-app

services:
  db:
    image: postgres:17.12-alpine
    environment:
      POSTGRES_USER: homestay
      POSTGRES_PASSWORD: learn-docker
      POSTGRES_DB: bookings
    healthcheck:
      test: ["CMD", "pg_isready", "-h", "127.0.0.1", "-U", "homestay", "-d", "bookings"]
      interval: 2s
      timeout: 3s
      retries: 15

  load:
    build: ./load
    environment:
      DB_HOST: db
      DB_PASSWORD: learn-docker
    depends_on:
      db:
        condition: service_healthy
```

**Given**

**`exercises/stage7/serve_results/api/Dockerfile`**

```dockerfile
FROM python:3.13.18-slim-bookworm
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY api.py .
CMD ["python", "-u", "api.py"]
```

**`exercises/stage7/serve_results/api/api.py`**

```python
"""Answer GET /cities with confirmed bookings per city, as JSON. Listens on port 8000."""
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

import psycopg

QUERY = "select city, count(*) from bookings where status = 'confirmed' group by city order by city"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/cities":
            self.send_error(404)
            return
        with psycopg.connect(host=os.environ["DB_HOST"], password=os.environ["DB_PASSWORD"],
                             user="homestay", dbname="bookings", connect_timeout=5) as conn:
            body = json.dumps(dict(conn.execute(QUERY).fetchall())).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)


print("api listens on port 8000")
HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
```

- `exercises/stage7/serve_results/api/requirements.txt` is a copy of `exercises/stage6/compose_stack/load/requirements.txt`
- `exercises/stage7/serve_results/load/Dockerfile` is a copy of `exercises/stage6/compose_stack/load/Dockerfile`
- `exercises/stage7/serve_results/load/bookings.csv` is a copy of `data/bookings.csv`
- `exercises/stage7/serve_results/load/load.py` is a copy of `exercises/stage7/wait_for_db/load/load.py`
- `exercises/stage7/serve_results/load/requirements.txt` is a copy of `exercises/stage6/compose_stack/load/requirements.txt`

**Solution**

**`solutions/stage7/serve_results/compose.yaml`**

```yaml
name: dlearn-app

services:
  db:
    image: postgres:17.12-alpine
    environment:
      POSTGRES_USER: homestay
      POSTGRES_PASSWORD: learn-docker
      POSTGRES_DB: bookings
    healthcheck:
      test: ["CMD", "pg_isready", "-h", "127.0.0.1", "-U", "homestay", "-d", "bookings"]
      interval: 2s
      timeout: 3s
      retries: 15

  load:
    build: ./load
    environment:
      DB_HOST: db
      DB_PASSWORD: learn-docker
    depends_on:
      db:
        condition: service_healthy

  api:
    build: ./api
    environment:
      DB_HOST: db
      DB_PASSWORD: learn-docker
    ports:
      - "127.0.0.1:18088:8000"
    depends_on:
      load:
        condition: service_completed_successfully
```

**The check**

- `compose_config`: `services/api/depends_on/load/condition` in `docker compose config` must match `^service_completed_successfully$`
- `compose_up`: `docker compose up -d --build` must succeed
- `inspect`: container `dlearn-app-api-1`: `{{json .HostConfig.PortBindings}}` must match `"8000/tcp":\[\{"HostIp":"127\.0\.0\.1","HostPort":"18088"\}\]`
- `http`: the page `http://127.0.0.1:18088/cities` must match `"Hanoi": 44`, within 30 seconds

**Why the untouched scaffold fails.** There is no service `api`.

**Hints**

1. Copy the load service and change four things: the name, the build folder, the ports, and what it waits for.
2. The condition is `service_completed_successfully`, and it belongs under `load:`, not under `db:`.
3. Ports: `- "127.0.0.1:18088:8000"`. Then `depends_on:`, `load:`, `condition: service_completed_successfully`, each one level deeper.

#### `operate_a_stack` (lesson): Run a stack day to day

**Goal.** Use the daily commands on a running stack, and know when to build again.

**Outline**

- `docker compose ps -a`, `logs -f SERVICE`, `exec SERVICE sh`, `restart SERVICE`, `stop`, `down`.
- What picks up a change? Code copied into an image: `up -d --build`. Settings in compose.yaml: `up -d`. Code in a bind mount: often nothing, or a restart of the service. `restart` never uses a new image or new settings.
- `docker compose run --rm SERVICE COMMAND` starts a one-time container, for a load by hand or a SQL shell.
- `down` removes containers and the network, and keeps named volumes. `down -v` removes the volumes too. Changing POSTGRES_PASSWORD on an old volume does nothing, because the image reads it only for an empty data folder.

**Draw.** Decision tree: what did you change? Three branches (code in the image, compose.yaml, mounted code) that end in the command to use.

**Worked example.** Change one line of a page, run `restart` (old page), then `up -d --build` (new page).

#### `rebuild_service` (exercise): Why does my change not show up?

**Goal.** Know that code in an image needs a new build.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage7/operate_a_stack.html`.

**`exercises/stage7/rebuild_service/run.sh`**

```bash
# Exercise: Why does my change not show up?
#
# setup.sh writes a small page, builds the site and starts it: version 1. Then it
# changes site/index.html to version 2. The page still says version 1, because the file
# was copied into the image when it was built.
#
# 1. Run:  bash setup.sh
# 2. See it:  curl http://localhost:18088
# 3. Try a restart:  docker compose restart      It still says version 1.
# 4. Below, write the one docker compose command that builds the image again
#    and starts the service from it, in the background.
# 5. Run this file:  bash run.sh      Then press v.
```

**Given**

**`exercises/stage7/rebuild_service/compose.yaml`**

```yaml
name: dlearn-site

services:
  web:
    build: ./site
    ports:
      - "127.0.0.1:18088:80"
```

**`exercises/stage7/rebuild_service/setup.sh`**

```bash
# Starts version 1, then changes the source to version 2. Given: do not edit.
set -e
docker compose down
echo '<h1>homestay version 1</h1>' > site/index.html
docker compose up -d --build
echo '<h1>homestay version 2</h1>' > site/index.html
echo "The site runs version 1. site/index.html now says version 2."
```

**`exercises/stage7/rebuild_service/site/Dockerfile`**

```dockerfile
FROM nginx:1.30.9-alpine
COPY index.html /usr/share/nginx/html/
```

**Solution**

**`solutions/stage7/rebuild_service/run.sh`**

```bash
docker compose up -d --build
```

**The check**

- `clean_files`: `site/index.html`
- `prepare`: run `setup.sh`
- `run_script`: run the learner's `run.sh`; it must end with exit code 0, within 60 seconds
- `inspect`: container `dlearn-site-web-1`: `{{.State.Status}}` must match `^running$`
- `http`: the page `http://127.0.0.1:18088/` must match `homestay version 2`, within 15 seconds

**Why the untouched scaffold fails.** The file has no command, so the page still says version 1.

**Hints**

1. A restart starts the same image again. Which option of `docker compose up` makes a new image first?
2. You need `up`, the flag for the background, and the flag for building.
3. `docker compose up -d` plus `--build`.

#### Quiz topics for stage 7

- Started and healthy
- What `depends_on: [db]` guarantees
- Which condition waits for a one-time job
- Why `pg_isready` gets `-h 127.0.0.1`
- Does an unhealthy container restart by itself
- `restart` and `up -d --build`
- What `down` keeps
- Why a new POSTGRES_PASSWORD does nothing on an old volume

### Stage 8 — When a container will not start

7 items: 1 lesson, 6 exercises.

#### `debug_method` (lesson): A method for broken containers

**Goal.** Work through a broken container in a fixed order, and not by guessing.

**Outline**

- Step 1, state: `docker ps -a` or `docker compose ps -a`. Did it never start (Created), stop (Exited, which code), restart in a loop, or run but unhealthy?
- Step 2, logs: `docker logs NAME`. Read the first error message about the cause. In a Python traceback that is the last line.
- Step 3, settings: `docker inspect` or `docker compose config`. Is the value what you think it is?
- Step 4, look inside: `docker exec -it NAME sh` if it runs. If it stops at once: `docker run --rm -it IMAGE sh`, or `--entrypoint sh` when the image has an ENTRYPOINT.
- Change one thing, try again.
- Table of messages and meanings, with the real text: `port is already allocated` or `address already in use` (host port), `executable file not found in $PATH` (127), `can't open file` (path or WORKDIR), `Connection refused` to 127.0.0.1 (localhost in a container), `could not translate host name` or `failed to resolve host` (wrong service name or network), `password authentication failed` (value differs, or an old volume), exit 137 with no message (`OOMKilled`).
- Memory: a container that goes over its limit is killed. The program cannot log anything. The whole Docker VM has a limit too: on a Mac in Docker Desktop, Settings, Resources; on WSL 2 in the `.wslconfig` file. Spark is where you will meet this.

**Draw.** Flowchart with the four steps, and the exit code or state that leads to each next step.

**Worked example.** A container that exits with 1: `ps -a`, `logs`, find a missing variable, fix, run. One command per step, with real output.

#### `wrong_command` (exercise): The container that stops at once

**Goal.** Fix an image whose start command cannot find its file.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage8/debug_method.html`.

**`exercises/stage8/wrong_command/Dockerfile`**

```dockerfile
# Exercise: The container that stops at once
#
# The build works. The container does not.
#
# 1. Build and run:
#      docker build -t dlearn-broken .
#      docker run --rm dlearn-broken
# 2. Read the error. Then look inside the image, with a shell in place of the
#    normal command:
#      docker run --rm -it dlearn-broken sh
#    Which folder are you in? Where is report.py?      (type exit to leave)
# 3. Fix the Dockerfile. There are two mistakes. Build and run again.
# 4. Press v.

FROM python:3.13.18-slim-bookworm
WORKDIR /app
COPY report.py bookings.csv /src/
CMD ["python", "reports.py"]
```

**Given**

- `exercises/stage8/wrong_command/bookings.csv` is a copy of `data/bookings.csv`
- `exercises/stage8/wrong_command/report.py` is a copy of `exercises/stage4/first_dockerfile/report.py`

**Solution**

**`solutions/stage8/wrong_command/Dockerfile`**

```dockerfile
FROM python:3.13.18-slim-bookworm
WORKDIR /app
COPY report.py bookings.csv ./
CMD ["python", "report.py"]
```

**The check**

- `build`: build the image `dlearn-broken`; the build must succeed
- `image_run`: a new container from `dlearn-broken` must match `^Hanoi,44,154,83500000$`

**Why the untouched scaffold fails.** CMD names `reports.py`, which does not exist, and the files are in `/src`, not in `/app`. The container prints `can't open file '/app/reports.py'`.

**Hints**

1. Compare three things: the file name in `CMD`, the file name on disk, and the folder the files were copied to.
2. Python looks in the `WORKDIR`, `/app`. `COPY` puts the files in `/src/`. The name in `CMD` has one letter too many.
3. `COPY report.py bookings.csv ./` puts them in the `WORKDIR`. `CMD` must say `report.py`.

#### `missing_env` (exercise): The database that will not start

**Goal.** Read why Postgres refuses to start, and fix it.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage8/debug_method.html`.

**`exercises/stage8/missing_env/compose.yaml`**

```yaml
# Exercise: The database that will not start
#
# 1. Start it:  docker compose up -d
#    Compose says Started. Now look:  docker compose ps -a
# 2. Read why it stopped:  docker compose logs db
# 3. Fix this file. Use the password learn-docker.
#    Do not switch the password check off.
# 4. Start it again. Then press v.
#
# Start over:  docker compose down -v

name: dlearn-noenv

services:
  db:
    image: postgres:17.12-alpine
    environment:
      POSTGRES_USER: homestay
      POSTGRES_DB: bookings
```

**Solution**

**`solutions/stage8/missing_env/compose.yaml`**

```yaml
name: dlearn-noenv

services:
  db:
    image: postgres:17.12-alpine
    environment:
      POSTGRES_USER: homestay
      POSTGRES_PASSWORD: learn-docker
      POSTGRES_DB: bookings
```

**The check**

- `compose_up`: `docker compose up -d --build` must succeed
- `inspect`: container `dlearn-noenv-db-1`: `{{range .Config.Env}}{{println .}}{{end}}` must match `^POSTGRES_PASSWORD=learn-docker$` and must not match `^POSTGRES_HOST_AUTH_METHOD=trust$`
- `sql`: the query `select 1` in `dlearn-noenv-db-1` as `homestay` on `bookings` must match `^1$`, within 60 seconds

**Why the untouched scaffold fails.** Postgres stops with code 1: "Database is uninitialized and superuser password is not specified."

**Hints**

1. Run `docker compose logs db`. The log says what is missing, and it shows how to set it.
2. Add one line under `environment`, next to `POSTGRES_USER`. The message also offers `trust`. Do not use that one.
3. The line starts with `POSTGRES_PASSWORD:`. Its value is the password from step 3 of the exercise.

#### `port_clash` (exercise): Port is already allocated

**Goal.** Fix two services that want the same port on your computer.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage8/debug_method.html`.

**`exercises/stage8/port_clash/compose.yaml`**

```yaml
# Exercise: Port is already allocated
#
# Two web servers, and one of them does not start.
#
# 1. Start them:  docker compose up -d      Read the error.
# 2. Which of the two numbers in a ports line must be unique on your computer?
# 3. Keep site on 18088. Move docs to 18089. Change nothing else.
# 4. Start again and open both pages. Then press v.
#
# Start over:  docker compose down

name: dlearn-clash

services:
  site:
    image: nginx:1.30.9-alpine
    ports:
      - "127.0.0.1:18088:80"

  docs:
    image: nginx:1.30.9-alpine
    ports:
      - "127.0.0.1:18088:80"
```

**Solution**

**`solutions/stage8/port_clash/compose.yaml`**

```yaml
name: dlearn-clash

services:
  site:
    image: nginx:1.30.9-alpine
    ports:
      - "127.0.0.1:18088:80"

  docs:
    image: nginx:1.30.9-alpine
    ports:
      - "127.0.0.1:18089:80"
```

**The check**

- `compose_up`: `docker compose up -d --build` must succeed
- `http`: the page `http://127.0.0.1:18088/` must match `Welcome to nginx!`, within 15 seconds
- `http`: the page `http://127.0.0.1:18089/` must match `Welcome to nginx!`, within 15 seconds
- `inspect`: container `dlearn-clash-docs-1`: `{{json .HostConfig.PortBindings}}` must match `"HostIp":"127\.0\.0\.1","HostPort":"18089"`

**Why the untouched scaffold fails.** Both services publish 18088, so `docker compose up` fails and names one of the two containers.

**Hints**

1. Two containers may both use port 80 inside, because each has its own network. Your computer has only one port 18088.
2. In `127.0.0.1:18088:80`, the number in the middle is the port on your computer. Change it for `docs`.
3. The line for `docs` becomes `- "127.0.0.1:18089:80"`.

#### `wrong_host` (exercise): Connection refused

**Goal.** Know what `localhost` means inside a container.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage8/debug_method.html`.

**`exercises/stage8/wrong_host/compose.yaml`**

```yaml
# Exercise: Connection refused
#
# The database is healthy. The loader still cannot reach it.
#
# 1. Start it:  docker compose up -d --build
# 2. Read the loader:  docker compose logs load
#    Which address does it try? What is that address, seen from inside the
#    load container?
# 3. Fix one value in this file. Do not publish any port.
# 4. Start it again:  docker compose up -d      Then press v.
#
# Start over:  docker compose down -v

name: dlearn-host

services:
  db:
    image: postgres:17.12-alpine
    environment:
      POSTGRES_USER: homestay
      POSTGRES_PASSWORD: learn-docker
      POSTGRES_DB: bookings
    healthcheck:
      test: ["CMD", "pg_isready", "-h", "127.0.0.1", "-U", "homestay", "-d", "bookings"]
      interval: 2s
      timeout: 3s
      retries: 15

  load:
    build: ./load
    environment:
      DB_HOST: localhost
      DB_PASSWORD: learn-docker
    depends_on:
      db:
        condition: service_healthy
```

**Given**

- `exercises/stage8/wrong_host/load/Dockerfile` is a copy of `exercises/stage6/compose_stack/load/Dockerfile`
- `exercises/stage8/wrong_host/load/bookings.csv` is a copy of `data/bookings.csv`
- `exercises/stage8/wrong_host/load/load.py` is a copy of `exercises/stage7/wait_for_db/load/load.py`
- `exercises/stage8/wrong_host/load/requirements.txt` is a copy of `exercises/stage6/compose_stack/load/requirements.txt`

**Solution**

**`solutions/stage8/wrong_host/compose.yaml`**

```yaml
name: dlearn-host

services:
  db:
    image: postgres:17.12-alpine
    environment:
      POSTGRES_USER: homestay
      POSTGRES_PASSWORD: learn-docker
      POSTGRES_DB: bookings
    healthcheck:
      test: ["CMD", "pg_isready", "-h", "127.0.0.1", "-U", "homestay", "-d", "bookings"]
      interval: 2s
      timeout: 3s
      retries: 15

  load:
    build: ./load
    environment:
      DB_HOST: db
      DB_PASSWORD: learn-docker
    depends_on:
      db:
        condition: service_healthy
```

**The check**

- `compose_up`: `docker compose up -d --build` must succeed
- `inspect`: container `dlearn-host-load-1`: `{{.State.Status}} {{.State.ExitCode}}` must match `^exited 0$`, within 30 seconds
- `sql`: the query `select count(*) from bookings` in `dlearn-host-db-1` as `homestay` on `bookings` must match `^240$`
- `inspect`: container `dlearn-host-db-1`: `ports={{json .HostConfig.PortBindings}}` must match `^ports=(\{\}|null)$`

**Why the untouched scaffold fails.** DB_HOST is `localhost`, so the loader calls itself, gets "Connection refused" and ends with code 1.

**Hints**

1. Inside `load`, `localhost` is the `load` container itself. The database is in another container.
2. On a compose network, the host name of a container is its service name. Look at the names under `services:`.
3. Change `DB_HOST: localhost` so that the value is the name of the database service.

#### `out_of_memory` (exercise): The job with no error message

**Goal.** Recognise a container that was killed for using too much memory.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage8/debug_method.html`.

**`exercises/stage8/out_of_memory/facts.txt`**

```text
# Exercise: The job with no error message
#
# A job read a big file and died. Its logs show no error at all.
#
# 1. Run:  bash setup.sh
# 2. Read the logs:  docker logs dlearn-bigjob
# 3. Ask Docker how it ended:
#      docker inspect --format '{{json .State}}' dlearn-bigjob
#    And how much memory it was allowed to use, in bytes:
#      docker inspect --format '{{.HostConfig.Memory}}' dlearn-bigjob
# 4. Write the answers below. Then press v.

# The last line in the logs
last_log_line=
# The exit code
exit_code=
# Did it run out of memory? true or false
oom_killed=
# The memory limit in megabytes (bytes / 1024 / 1024)
limit_mb=
```

**Given**

**`exercises/stage8/out_of_memory/setup.sh`**

```bash
# Runs a job that needs more memory than it may use. Given: do not edit.
docker rm -f dlearn-bigjob >/dev/null 2>&1
docker run -d --name dlearn-bigjob --memory 64m --memory-swap 64m python:3.13.18-slim-bookworm python -u -c '
print("reading file")
data = []
while len(data) < 40:
    data.append(b"x" * 10_000_000)
print("done")
' >/dev/null
docker wait dlearn-bigjob >/dev/null
echo "The job has ended. Look: docker ps -a --filter name=dlearn-bigjob"
```

**Solution**

**`solutions/stage8/out_of_memory/facts.txt`**

```text
last_log_line=reading file
exit_code=137
oom_killed=true
limit_mb=64
```

**The check**

- `prepare`: run `setup.sh`
- `facts`: `last_log_line` is `reading file`, `exit_code` is `137`, `oom_killed` is `True`, `limit_mb` is `64`

**Why the untouched scaffold fails.** All four answers are empty.

**Hints**

1. The logs stop in the middle of the work. The `State` block has a field about OOM, which means out of memory.
2. 137 is 128 + 9: the process was killed from outside. Look at `OOMKilled` to see why.
3. The limit is 67108864 bytes. Divide by 1024 twice. For the log line, copy the only line you see.

#### `broken_stack` (exercise): Fix the whole stack

**Goal.** Debug a stack with several mistakes, one after another.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage8/debug_method.html`.

**`exercises/stage8/broken_stack/compose.yaml`**

```yaml
# Exercise: Fix the whole stack
#
# Database, loader, API. A colleague changed this file late on a Friday. It has
# four mistakes. The code in load/ and api/ is correct.
#
# 1. Start it:  docker compose up -d --build
# 2. Work from the first error to the next:
#      docker compose ps -a
#      docker compose logs <service>
#      docker compose config
# 3. Done when http://localhost:18088/cities shows four cities. Then press v.
#
# Start over:  docker compose down -v

name: dlearn-final

services:
  db:
    image: postgres:17.12-alpin
    environment:
      POSTGRES_USER: homestay
      POSTGRES_PASSWORD: learn-docker
      POSTGRES_DB: bookings
    healthcheck:
      test: ["CMD", "pg_isready", "-h", "127.0.0.1", "-p", "15432", "-U", "homestay", "-d", "bookings"]
      interval: 2s
      timeout: 3s
      retries: 10

  load:
    build: ./load
    environment:
      DB_HOST: db
      DB_PASSWORD: learn_docker
    depends_on:
      db:
        condition: service_healthy

  api:
    build: ./api
    environment:
      DB_HOST: db
      DB_PASSWORD: learn-docker
    ports:
      - "127.0.0.1:18088:80"
    depends_on:
      load:
        condition: service_completed_successfully
```

**Given**

- `exercises/stage8/broken_stack/api/Dockerfile` is a copy of `exercises/stage7/serve_results/api/Dockerfile`
- `exercises/stage8/broken_stack/api/api.py` is a copy of `exercises/stage7/serve_results/api/api.py`
- `exercises/stage8/broken_stack/api/requirements.txt` is a copy of `exercises/stage6/compose_stack/load/requirements.txt`
- `exercises/stage8/broken_stack/load/Dockerfile` is a copy of `exercises/stage6/compose_stack/load/Dockerfile`
- `exercises/stage8/broken_stack/load/bookings.csv` is a copy of `data/bookings.csv`
- `exercises/stage8/broken_stack/load/load.py` is a copy of `exercises/stage7/wait_for_db/load/load.py`
- `exercises/stage8/broken_stack/load/requirements.txt` is a copy of `exercises/stage6/compose_stack/load/requirements.txt`

**Solution**

**`solutions/stage8/broken_stack/compose.yaml`**

```yaml
name: dlearn-final

services:
  db:
    image: postgres:17.12-alpine
    environment:
      POSTGRES_USER: homestay
      POSTGRES_PASSWORD: learn-docker
      POSTGRES_DB: bookings
    healthcheck:
      test: ["CMD", "pg_isready", "-h", "127.0.0.1", "-U", "homestay", "-d", "bookings"]
      interval: 2s
      timeout: 3s
      retries: 10

  load:
    build: ./load
    environment:
      DB_HOST: db
      DB_PASSWORD: learn-docker
    depends_on:
      db:
        condition: service_healthy

  api:
    build: ./api
    environment:
      DB_HOST: db
      DB_PASSWORD: learn-docker
    ports:
      - "127.0.0.1:18088:8000"
    depends_on:
      load:
        condition: service_completed_successfully
```

**The check**

- `compose_up`: `docker compose up -d --build` must succeed
- `inspect`: container `dlearn-final-db-1`: `{{.State.Health.Status}}` must match `^healthy$`, within 30 seconds
- `inspect`: container `dlearn-final-load-1`: `{{.State.Status}} {{.State.ExitCode}}` must match `^exited 0$`, within 30 seconds
- `http`: the page `http://127.0.0.1:18088/cities` must match `"Da Lat": 58`, within 30 seconds

**Why the untouched scaffold fails.** The first mistake is an image tag that does not exist, so `up` fails before anything starts.

**Hints**

1. Fix one mistake, start again, read the next error. The four are in: an image name, a healthcheck, a password and a port.
2. Which tag did the other exercises use? On which port does Postgres listen inside its container? Compare the password in `load` with the one in `db`. What port does `docker compose logs api` print?
3. Use `postgres:17.12-alpine`. Remove `"-p", "15432"` from the healthcheck. Write `learn-docker` with a dash, not an underscore. The right side of the port line for `api` is 8000.

#### Quiz topics for stage 8

- The first command for a broken container
- Where to see the exit code
- `port is already allocated`: which number to change
- `Connection refused` to 127.0.0.1 from a container
- Exit 137 and `OOMKilled`
- How to look inside a container that stops at once
- Which error to read first in a stack
- What `docker compose config` finds

### Stage 9 — Clean up and read bigger stacks

5 items: 2 lessons, 3 exercises.

#### `disk_and_prune` (lesson): Disk space and safe cleanup

**Goal.** See what Docker keeps on your disk and remove it without hurting other projects.

**Outline**

- `docker system df` shows images, containers, volumes and build cache, and how much you can get back.
- What piles up: stopped containers, old images with no name (`<none>`, called dangling), build cache, volumes nobody uses.
- Remove by name first: `docker rm`, `docker rmi`, `docker volume rm`, `docker compose down`.
- `docker ... prune` removes everything that is not in use, **in every project on this computer**. `docker container prune` takes all stopped containers. `docker system prune -a` also takes every image without a container. `docker volume prune -a` also takes named volumes, and that is data.
- Look first, with the same filter: `docker ps -a --filter label=dlearn.team=finance`, then the same with `-aq` in `docker rm $(...)`. A filter on only the key, `label=dlearn.team`, matches every value. Labels come from `--label key=value` or `LABEL`.
- A whole stack: `docker compose down` removes its containers and network and keeps its named volumes. `down -v` removes the volumes too. `docker compose ls` lists the projects, and `-p PROJECT` picks one, as in `docker compose -p dlearn-demo down`.
- `docker builder prune` clears the build cache. It is safe, and the next build is slower.
- Remove everything from this course: `docker-learn cleanup`.

**Draw.** A disk with four shelves (images, containers, volumes, build cache). Volumes have a lock: "your data". Each shelf has its narrow command and its broad one.

**Worked example.** `docker system df` before and after `docker compose down` and `docker rmi` of one course image. Do not run a prune without a filter in the example.

#### `remove_by_label` (exercise): Clean up only what is yours

**Goal.** Remove a group of containers by label and nothing else.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage9/disk_and_prune.html`.

**`exercises/stage9/remove_by_label/run.sh`**

```bash
# Exercise: Clean up only what is yours
#
# You share this Docker with your other projects. Remove old test runs, and
# nothing else.
#
# setup.sh makes four stopped containers. Three have the label dlearn.job=nightly.
# The fourth, dlearn-monthly, must survive.
#
# 1. Run:  bash setup.sh
# 2. Replace ____ with a filter for that label. First run only the inner part,
#    without -q, to see what it would remove:
#      docker ps -a --filter "..."
#    Do you see a name that does not start with dlearn-night? Then the filter is
#    wrong. Do not run the file yet.
# 3. Run this file:  bash run.sh      Then press v.

docker rm $(docker ps -aq --filter "____")
```

**Given**

**`exercises/stage9/remove_by_label/setup.sh`**

```bash
# Makes four stopped containers. Given: do not edit.
docker rm -f dlearn-night-1 dlearn-night-2 dlearn-night-3 dlearn-monthly >/dev/null 2>&1
for n in 1 2 3; do
  docker run --name "dlearn-night-$n" --label dlearn.job=nightly alpine:3.25.1 true
done
docker run --name dlearn-monthly --label dlearn.job=monthly alpine:3.25.1 true
echo "Four stopped containers are ready. Look: docker ps -a --filter name=dlearn-"
```

**Solution**

**`solutions/stage9/remove_by_label/run.sh`**

```bash
docker rm $(docker ps -aq --filter "label=dlearn.job=nightly")
```

**The check**

- `prepare`: run `setup.sh`
- `run_script`: run the learner's `run.sh`; it must end with exit code 0
- `file_matches`: the learner's file, without comments, must match `label=["']?dlearn\.job`
- `absent`: container `dlearn-night-1` must not exist
- `absent`: container `dlearn-night-2` must not exist
- `absent`: container `dlearn-night-3` must not exist
- `inspect`: container `dlearn-monthly`: `{{.State.Status}}` must match `^exited$`

**Why the untouched scaffold fails.** `____` is still in the file. Without that check, Docker rejects the filter, the list is empty, and `docker rm` stops for want of an argument.

**Hints**

1. Look at the `docker run` lines in `setup.sh`. A filter has the form `key=value`. Here the key is the word `label`, and the value is the label itself.
2. The label itself also has an `=` in it. If you give only `label=dlearn.job`, you match the monthly container too.
3. The filter is `label=KEY=VALUE`. The key is `dlearn.job`, and the value is the one the three old runs have.

#### `down_or_down_v` (exercise): Down, with and without the data

**Goal.** Take a stack down with or without its data, on purpose.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage9/disk_and_prune.html`.

**`exercises/stage9/down_or_down_v/run.sh`**

```bash
# Exercise: Down, with and without the data
#
# setup.sh starts the same stack twice, as two projects:
#   dlearn-shop    you want its data next week
#   dlearn-trial   you are done with it, data too
#
# 1. Run:  bash setup.sh      Look:  docker compose ls
#    and:  docker volume ls --filter name=dlearn-
# 2. Below, write one docker compose command for each project. Use -p to choose
#    the project. Both projects lose their containers. Only dlearn-trial loses
#    its volume.
# 3. Run this file:  bash run.sh      Then press v.
```

**Given**

**`exercises/stage9/down_or_down_v/compose.yaml`**

```yaml
services:
  db:
    image: postgres:17.12-alpine
    environment:
      POSTGRES_PASSWORD: learn-docker
    volumes:
      - pgdata:/var/lib/postgresql/data

volumes:
  pgdata:
```

**`exercises/stage9/down_or_down_v/setup.sh`**

```bash
# Starts the two projects. Given: do not edit.
set -e
docker compose -p dlearn-shop up -d
docker compose -p dlearn-trial up -d
```

**Solution**

**`solutions/stage9/down_or_down_v/run.sh`**

```bash
docker compose -p dlearn-shop down
docker compose -p dlearn-trial down -v
```

**The check**

- `prepare`: run `setup.sh`
- `run_script`: run the learner's `run.sh`; it must end with exit code 0
- `absent`: container `dlearn-shop-db-1` must not exist
- `inspect`: volume `dlearn-shop_pgdata`: `{{.Name}}` must match `^dlearn-shop_pgdata$`
- `absent`: container `dlearn-trial-db-1` must not exist
- `absent`: volume `dlearn-trial_pgdata` must not exist

**Why the untouched scaffold fails.** The file has no commands, so both projects still run.

**Hints**

1. The command is the same for both projects. One of them gets an extra flag.
2. Use `docker compose -p PROJECT down`. One flag after `down` also removes the project's volumes.
3. Write `docker compose -p dlearn-shop down` for the shop. Write the same for `dlearn-trial`, and add `-v` at the end.

#### `read_a_big_compose` (lesson): Read a big compose file

**Goal.** Read the compose file of a tool like Airflow or Spark without fear.

**Outline**

- Start with the names under `services:`. For each one: which image, which command, which ports, what does it wait for.
- `x-something: &name` keeps shared settings. `<<: *name` pastes them into a service. A key written in the service wins over a pasted one, and a list or a nested block is replaced as a whole, not merged. That is why these files also name the inner blocks.
- `${NAME:-default}`: look for the settings you may change.
- A job that runs once (`init`) and services that wait for it with `service_completed_successfully`.
- `command:` replaces CMD, `entrypoint:` replaces ENTRYPOINT.
- `profiles: ["debug"]`: a plain `docker compose up` does not start it. `--profile debug` does, and so does naming the service, as in `docker compose up SERVICE`.
- Let Compose do the work: `docker compose config`, `config --services`, `config --images`.
- What to take from here to the tool courses: ports in use, memory for the Docker VM, `ps -a` and `logs` first, `down` and `down -v`.
- Next in the hub: the tool courses, then the capstone.

**Draw.** The services of `reports.yaml`, the lesson's own file, as boxes: prepare, an arrow labelled completed, report. shell is dashed. Do not draw the stack of the exercise: that gives its answers away.

**Worked example.** One service from a file with an anchor, before and after `docker compose config`.

#### `read_a_stack` (exercise): Read a stack you did not write

**Goal.** Answer practical questions about a stack from its compose file.

**Task and scaffold.** The comments are the task text the learner reads. Lesson page: `lessons/stage9/read_a_big_compose.html`.

**`exercises/stage9/read_a_stack/facts.txt`**

```text
# Exercise: Read a stack you did not write
#
# stack.yaml looks like the files that come with Airflow and Spark: shared
# settings, variables with defaults, health conditions, a job that runs once.
# You do not start it. You read it.
#
# 1. Open stack.yaml.
# 2. Let Compose fill in the variables and shared settings for you:
#      docker compose -f stack.yaml config
# 3. Write the answers below. Then press v.

# How many services start with a plain "docker compose up"? (one has a profile)
services_started=
# The port you open in your browser for the web page
web_host_port=
# The service that runs once and must finish before scheduler starts
runs_once=
# The value of APP__DATABASE inside the worker service, only the host name in it
database_host=
# May the containers write to the dags folder? yes or no
dags_writable=
# The name of the profile that also starts monitor
monitor_profile=
```

**Given**

**`exercises/stage9/read_a_stack/stack.yaml`**

```yaml
# A teaching file in the style of a workflow tool's stack. Given: do not edit.
name: dlearn-read

x-common: &common
  image: ${APP_IMAGE:-python:3.13.18-slim-bookworm}
  environment: &common-env
    APP__DATABASE: postgresql://app:app@metadata/app
    APP__LOAD_EXAMPLES: "false"
  volumes:
    - ./dags:/opt/app/dags:ro
    - ./logs:/opt/app/logs
  user: "${APP_UID:-50000}:0"
  depends_on: &common-depends
    metadata:
      condition: service_healthy

services:
  metadata:
    image: postgres:17.12-alpine
    environment:
      POSTGRES_USER: app
      POSTGRES_PASSWORD: app
      POSTGRES_DB: app
    healthcheck:
      test: ["CMD", "pg_isready", "-h", "127.0.0.1", "-U", "app"]
      interval: 5s
      retries: 5
    volumes:
      - metadata-data:/var/lib/postgresql/data

  init:
    <<: *common
    command: ["python", "-c", "print('create tables')"]

  scheduler:
    <<: *common
    command: ["python", "-c", "print('scheduler')"]
    depends_on:
      <<: *common-depends
      init:
        condition: service_completed_successfully

  worker:
    <<: *common
    command: ["python", "-c", "print('worker')"]
    environment:
      <<: *common-env
      APP__WORKER_SLOTS: "4"

  web:
    <<: *common
    command: ["python", "-m", "http.server", "8080"]
    ports:
      - "127.0.0.1:${WEB_PORT:-18090}:8080"

  monitor:
    <<: *common
    command: ["python", "-c", "print('monitor')"]
    profiles: ["debug"]

volumes:
  metadata-data:
```

**Solution**

**`solutions/stage9/read_a_stack/facts.txt`**

```text
services_started=5
web_host_port=18090
runs_once=init
database_host=metadata
dags_writable=no
monitor_profile=debug
```

**The check**

- `facts`: `services_started` is `5`, `web_host_port` is `18090`, `runs_once` is `init`, `database_host` is `metadata`, `dags_writable` is `no`, `monitor_profile` is `debug`

**Why the untouched scaffold fails.** All six answers are empty.

**Hints**

1. `docker compose -f stack.yaml config --services` lists the services that start. The other answers are in `config` or in the file itself.
2. The page is served by `web`. Look for `published`. For the job that runs once, look at what `scheduler` waits for, and with which condition.
3. The database host is between `@` and `/` in `APP__DATABASE`. `:ro` after the dags folder means read-only. The profile name is in `profiles` under `monitor`.

#### Quiz topics for stage 9

- What `docker system df` shows
- What a dangling image is
- Which prune can delete data
- How to look before you delete
- `label=key` and `label=key=value`
- `down` and `down -v`
- What `<<: *common` does
- When a service with a profile starts

## 9. Course code

The code that ran all 38 exercises. `facts.txt` answers were compared with the real output of each `setup.sh` by hand once, because the verifier only compares text.

**`cli/__init__.py`**

```python
```

**`cli/main.py`**

```python
"""docker-learn: Learn Docker."""

from pathlib import Path

import typer
from learn_engine import Course, Hooks, run

from verifier.docker import DockerVerifier, remove_course_images, remove_course_objects

ROOT = Path(__file__).resolve().parent.parent


def clean_docker(course: Course, yes: bool) -> None:
    remove_course_objects()
    remove_course_images()


app = run(
    ROOT,
    name="docker-learn",
    verifiers={"docker": DockerVerifier},
    hooks=Hooks(reset_steps=[clean_docker]),
    reset_warning="It also removes the containers, networks, volumes and images whose names start with dlearn-.",
)


@app.command()
def cleanup() -> None:
    """Remove every container, network, volume and image this course made. Progress stays."""
    remove_course_objects()
    remove_course_images()
    typer.echo("Removed everything named dlearn-. The four base images are still here.")


if __name__ == "__main__":
    app()
```

**`verifier/__init__.py`**

```python
```

**`verifier/docker.py`**

```python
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
```

**`tests/test_exercises.py`**

```python
"""Every untouched scaffold fails and every solution passes. Needs Docker; about 6 minutes.

Works on a copy of the course, so your own exercise files stay as they are. It does remove
Docker objects named dlearn-*. Never run it twice at the same time on one computer.
"""

import shutil
import time
from pathlib import Path

import pytest
import yaml

import verifier.docker as docker

ROOT = Path(__file__).resolve().parent.parent
ITEMS = [item for stage in yaml.safe_load((ROOT / "curriculum.yaml").read_text())["stages"]
         for item in stage["items"] if item["type"] == "exercise"]


@pytest.fixture(scope="module")
def course(tmp_path_factory):
    root = tmp_path_factory.mktemp("course with a space")
    shutil.copytree(ROOT / "exercises", root / "exercises")
    shutil.copy(ROOT / "curriculum.yaml", root)
    old, docker.ROOT = docker.ROOT, root
    yield root
    docker.ROOT = old
    docker.remove_course_objects()


@pytest.mark.parametrize("item", ITEMS, ids=lambda i: i["id"])
def test_scaffold_fails_and_solution_passes(item, course, monkeypatch):
    target = course / item["exercise"]
    scaffold = (ROOT / item["original"]).read_text()
    assert (ROOT / item["exercise"]).read_text() == scaffold, "exercises/ and originals/ differ"
    solution = (ROOT / item["exercise"].replace("exercises/", "solutions/", 1)).read_text()

    target.write_text(scaffold)
    assert not docker.DockerVerifier().verify(str(target)).passed, "the untouched scaffold passes"

    target.write_text(solution)
    result = docker.DockerVerifier().verify(str(target))
    assert result.passed, result.syntax_error or [f"{t.name}: {t.message}" for t in result.failed_tests]

    # Docker objects from the solution must not make the scaffold pass. The blank check is off here.
    target.write_text(scaffold)
    monkeypatch.setattr(docker, "BLANK", "\0")
    assert not docker.DockerVerifier().verify(str(target)).passed, "the scaffold passes after the solution ran"


def test_a_wrong_answer_keeps_the_containers(course):
    """The learner must be able to look at them again."""
    target = course / "exercises/stage1/exit_codes/facts.txt"
    target.write_text("ok=1\n")
    assert not docker.DockerVerifier().verify(str(target)).passed
    assert docker.sh(["docker", "container", "inspect", "dlearn-exit-killed"]).returncode == 0


def test_a_command_on_several_lines_passes(course):
    target = course / "exercises/stage1/run_one_off/run.sh"
    target.write_text("docker run --rm \\\n  --name dlearn-once \\\n  python:3.13.18-slim-bookworm python --version\n")
    assert docker.DockerVerifier().verify(str(target)).passed


@pytest.mark.parametrize("file, answer, says", [
    ("stage0/first_facts/facts.txt", "# What stands after ID=\nalpine_image_distro=ID=alpine\n",
     "The question: What stands after ID="),
    ("stage1/run_one_off/run.sh", "docker run --name dlearn-once python:3.13.18-slim-bookworm --rm python --version\n",
     "before the image"),
    ("stage1/run_detached/run.sh", "docker run --name dlearn-web nginx:1.30.9-alpine -d\n", "before the image"),
    ("stage4/install_dependency/Dockerfile", "FROM python:3.13.18-slim-bookworm\nWORKDIR /app\n"
     "RUN pip install --no-cache-dir tabulate==0.10.0\nCOPY report.py bookings.csv ./\n"
     'CMD ["python", "report.py"]\n', "Install from the file"),
    ("stage5/cache_order/Dockerfile", "FROM python:3.13.18-slim-bookworm\nWORKDIR /app\nCOPY requirements.txt .\n"
     'RUN pip install --no-cache-dir -r requirements.txt\nCOPY . .\nCMD ["python", "report.py"]\n',
     "also copies the Dockerfile"),
    ("stage9/remove_by_label/run.sh", 'docker rm $(docker ps -aq --filter "name=dlearn-night")\n', "by their label"),
])
def test_a_wrong_answer_gets_a_useful_message(course, file, answer, says):
    target = course / "exercises" / file
    target.write_text(answer)
    assert says in " ".join(t.message for t in docker.DockerVerifier().verify(str(target)).failed_tests)


def test_what_the_check_says_about_its_containers(course):
    blank = course / "exercises/stage0/first_facts/facts.txt"
    blank.write_text("server_os=\n")
    assert docker.DockerVerifier().verify(str(blank)).extra is None  # it started nothing
    target = course / "exercises/stage1/run_detached/run.sh"
    target.write_text((ROOT / "solutions/stage1/run_detached/run.sh").read_text())
    assert "removed its containers" in docker.DockerVerifier().verify(str(target)).extra


def test_the_same_answer_passes_twice(course):
    """On OrbStack a container cannot write to a file that was just deleted on the Mac."""
    target = course / "exercises/stage3/file_owner/run.sh"
    target.write_text((ROOT / "solutions/stage3/file_owner/run.sh").read_text())
    assert all(docker.DockerVerifier().verify(str(target)).passed for _ in range(3))


def test_a_timeout_also_ends_what_the_script_started(tmp_path):
    with pytest.raises(docker.StepError, match="took longer than 1s"):
        docker.sh(["bash", "-c", "(sleep 3; touch late) & wait"], cwd=tmp_path, timeout=1)
    time.sleep(3)
    assert not (tmp_path / "late").exists()


@pytest.mark.parametrize("code, unsafe", [
    ("docker rm $(docker ps -aq)", True),
    ("docker rm -f $(docker ps --quiet -a)", True),
    ("docker volume rm $(docker volume ls -q)", True),
    ("docker system prune -f", True),
    ("docker container prune -f --filter label=dlearn.job=nightly", False),
    ('docker rm $(docker ps -aq --filter "label=dlearn.job=nightly")', False),
    ('docker rm $(docker ps -aq --filter "status=exited")', True),
    ("docker container prune -f --filter until=1h", True),
    ("docker container prune -f --filter label!=dlearn.job=monthly", True),
    ("docker ps -a", False),
    ("docker ps -a | grep exited", False),
    ('docker rm $(docker ps -a --filter "status=exited")', True),
    ("docker ps -a --filter status=exited --format '{{.ID}}' | xargs docker rm", True),
    ("docker rm `docker ps -a --filter status=exited --format '{{.ID}}'`", True),
    ("docker rm $(docker ps -a --filter label=dlearn.job=nightly --format '{{.ID}}')", False),
])
def test_commands_that_touch_other_projects_do_not_run(code, unsafe):
    assert docker.touches_other_projects(code) is unsafe  # text only: nothing is executed
```

**`data/make_bookings.py`**

```python
"""Write bookings.csv: 240 homestay bookings. Same seed, same file."""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

rng = random.Random(42)
CITIES = {"Hanoi": 450_000, "Da Nang": 600_000, "Hoi An": 550_000, "Da Lat": 400_000}
rows = []
for n in range(1, 241):
    city = list(CITIES)[int(rng.random() * 4)]
    rows.append({
        "booking_id": f"B{n:04d}",
        "city": city,
        "booked_on": (date(2026, 1, 1) + timedelta(days=int(rng.random() * 90))).isoformat(),
        "nights": 1 + int(rng.random() * 6),
        "price_vnd": CITIES[city] + 50_000 * int(rng.random() * 5),
        "status": "cancelled" if rng.random() < 0.15 else "confirmed",
    })
with open(Path(__file__).with_name("bookings.csv"), "w", newline="") as f:
    out = csv.DictWriter(f, rows[0], lineterminator="\n")
    out.writeheader()
    out.writerows(rows)
```

**`pyproject.toml`**

```toml
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "docker-learn"
version = "0.1.0"
description = "Learn Docker: an interactive terminal course for people who work with data."
readme = "README.md"
requires-python = ">=3.11"
dependencies = [
    "learn-engine @ git+https://github.com/marks-mentorships/learn_engine@v0.1.2",
]

[dependency-groups]
dev = ["pytest>=9"]

[project.scripts]
docker-learn = "cli.main:app"

[tool.setuptools.packages.find]
where = ["."]
include = ["cli*", "verifier*"]

[tool.pytest.ini_options]
testpaths = ["tests"]
pythonpath = ["."]
```

**`.gitignore`**

```text
.venv/
__pycache__/
*.py[cod]
*.egg-info/
.pytest_cache/
build/

# Learner state and files the exercises make
progress.txt
curriculum.html
certificate.html
exercises/stage2/copy_out/summary.csv
exercises/stage3/file_owner/out/
exercises/stage5/dockerignore/db.secret
exercises/stage5/dockerignore/raw/
exercises/stage6/compose_env/.env
exercises/stage7/rebuild_service/site/index.html
.DS_Store
node_modules
```
