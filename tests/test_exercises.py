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
