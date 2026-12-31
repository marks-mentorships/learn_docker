# Course card: Learn Docker

Docker for people who work with data: containers, Dockerfiles and Compose stacks. The learner completes one file per exercise (`run.sh`, `facts.txt`, `Dockerfile` or `compose.yaml`) and types Docker commands in a second terminal. The course runs the file from a clean start and looks at what Docker then has.

- **Command:** `docker-learn`, installed in the course's `.venv`. From your shell, run it as `.venv/bin/docker-learn`. If `.venv` is missing, the learner has not installed the course yet: send them to "Start" in `README.md`.
- **Stages and place:** `.venv/bin/docker-learn list`. `>>` marks the item the course is on. Its id is the first line of `progress.txt` after the warning (no file yet: the first item).
- **Files of an item:** the folder `exercises/stageN/<id>/`. The file that the learner edits starts with `# Exercise:` and has the task and its steps at the top. The other files in the folder are given. Hints `hints/stageN/<id>.md`. Lesson pages `lessons/stageN/*.md` (not the `.html`).
- **Must be running:** Docker. `docker version --format '{{.Server.Version}}'` prints a version number when it runs. If it prints an error, ask the learner to start Docker Desktop, and do not run the check.
- **Check:** `.venv/bin/docker-learn verify`. It checks only the item the course is on. While the file still has a `____` gap, the check only says so. Otherwise it first removes every container, network and volume whose name starts with `dlearn-`, also those that the learner made by hand. Then it runs the learner's file from a clean start. Tell the learner this in one sentence before you run it. It exits with 0 on a fail too: read the `PASS` and `FAIL` lines. After a fail its containers stay. A pass removes them and is saved in the learner's progress.
- **See what the learner made:** only look, with `docker ps -a --filter name=dlearn-`, `docker logs <name>` and `docker inspect <name>`. The learner types the steps of the exercise file in their second terminal, inside the exercise's folder. Do not start, stop or remove a container yourself. Never touch anything whose name does not start with `dlearn-`: the learner's Docker holds other projects.
- **Move to another item:** the learner types `docker-learn --go <number from list>` in the course terminal. Do not run it yourself: it opens the course screen. A jump is safe: the exercises do not depend on each other, and an image that is missing downloads on first use.
- **Skill map:** the 10 stages from `list`, one line each.
- **Closed, never open:** `solutions/`, `SPEC.md`, `curriculum.yaml`, `tests/`, and the `answer` and `explanation` lines in `quiz/`.
- **Your eyes only, never show or reword:** `hints/` (Hint 3 is nearly the answer) and the quiz prompts. Read prompts only with `grep "prompt:" quiz/stageN.yaml`, and change the numbers when you use one.
- **Open:** `README.md`, `GLOSSARY.md`, `lessons/`, `exercises/`, `originals/` (the untouched exercise files), `data/`.
