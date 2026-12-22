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
])
def test_commands_that_touch_other_projects_do_not_run(code, unsafe):
    assert docker.touches_other_projects(code) is unsafe  # text only: nothing is executed
