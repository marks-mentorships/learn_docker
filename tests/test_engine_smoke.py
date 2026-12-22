"""One exercise through the real `docker-learn verify`: the scaffold fails, the solution passes.

test_exercises.py walks all 38 exercises with the verifier alone. This covers the wiring in cli/main.py.
"""

import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILE = "stage1/run_one_off/run.sh"


def verify(course):
    (course / "progress.txt").write_text("run_one_off\n")
    env = {k: v for k, v in os.environ.items() if k not in ("STATE_DIR", "COURSE_ROOT")}
    env |= {"PYTHONPATH": str(course), "COLUMNS": "200"}
    done = subprocess.run([sys.executable, "-m", "cli.main", "verify"], cwd=course, env=env,
                          capture_output=True, text=True, timeout=600)
    assert done.returncode == 0, done.stdout + done.stderr
    return done.stdout


def test_verify_command(tmp_path):
    course = tmp_path / "course"
    shutil.copytree(ROOT, course, ignore=shutil.ignore_patterns(
        ".git", ".venv", "node_modules", "__pycache__", "progress.txt"))

    shutil.copyfile(ROOT / "originals" / FILE, course / "exercises" / FILE)
    before = verify(course)
    assert "FAIL" in before and "Exercise passed" not in before, before

    shutil.copyfile(ROOT / "solutions" / FILE, course / "exercises" / FILE)
    after = verify(course)
    assert "Exercise passed" in after, after
