# Learn Docker

An interactive course that teaches Docker in your terminal, for people who work with data. You run containers, write Dockerfiles and build a small stack with Postgres, a loader and an API. The course checks your work by looking at what Docker really did.

You are An, the first analyst at a small homestay booking app. You need the bookings in a database on your own computer, a load that runs the same way everywhere, and a way out when a container will not start.

## Who it is for

Students and early-career people who want to work as a data analyst, analytics engineer or data engineer. You need:

- a terminal and basic git: [learn_terminal](https://github.com/marks-mentorships/learn_terminal) and [learn_git_github](https://github.com/marks-mentorships/learn_git_github)
- basic SQL and enough Python to read a short script

You do not need to know Docker.

## What you'll be able to do

- Say what an image and a container are, and start, stop and remove containers
- Read logs, open a shell in a container and read exit codes
- Publish a port, set environment variables, and keep data in a volume
- Write a Dockerfile for a Python job, and make its rebuilds fast
- Run a database, a loader and an API together with Docker Compose
- Make services wait for each other with healthchecks
- Find out why a container will not start
- Clean up without deleting another project's data
- Read the compose files that come with tools like Airflow and Spark

## What you need

- **Mac**, or **Windows with WSL** (Ubuntu)
- **git**
- **Docker**, running, with Engine 24 or newer and Compose 2.20 or newer. [Docker Desktop](https://docs.docker.com/get-started/get-docker/) has both. On Windows, turn on its WSL integration for Ubuntu. Stage 0 helps you check.
- About **3 GB** of free disk space, and internet for the first downloads (about 200 MB of images)
- Ports **15432**, **18088** and **18089** free on your computer
- **uv**, the tool that installs Python packages. Check with `uv --version`. If it is missing:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Then close the terminal and open it again. uv can also install Python for you. The course needs 3.11 or newer.

You do not need a Docker Hub account or a cloud account.

## Start

On Windows, type these commands in Ubuntu, not in PowerShell.

```bash
cd ~
git clone https://github.com/marks-mentorships/learn_docker.git
cd learn_docker
uv venv --python 3.13
source .venv/bin/activate
uv pip install -e .
docker-learn doctor
docker-learn
```

`doctor` checks Python, uv, git, that Docker is running, and that the three ports are free. It does not check versions of Docker or disk space. Check those yourself:

```bash
docker version --format '{{.Server.Version}}'
docker compose version
df -h ~
```

Next time, only this:

```bash
cd ~/learn_docker
source .venv/bin/activate
docker-learn
```

The course remembers where you stopped.

## How it works

The course runs in one terminal window. Do the exercises in a second one.

- **Lessons**: press `l` to open the page in your browser, then `n` for the next item.
- **Exercises**: open the file that the course names. The task is at the top. Type the commands in your second terminal, inside the exercise's folder, and complete the file. Press `v` to check it.
- **Quizzes**: a short one after each stage.

| Key | Action |
|---|---|
| `l` | Open the lesson |
| `v` | Check your work |
| `h` | Show the hints |
| `n` | Next item (an exercise must pass first). `docker-learn list` shows a lesson as done after this, and an exercise as done once it passes |
| `s` | Skip this exercise |
| `p` | Previous item |
| `c` | Open the list of all lessons |
| `x` | Get a fresh copy of the exercise file |
| `r` | Start again from item 1 |
| `q` | Quit |

### What the course does to your Docker

Everything the course makes has a name that starts with `dlearn-`. When you press `v`, the course removes all containers, networks and volumes with such a name, runs your file from a clean start, and looks at the result. Do not give your own containers names that start with `dlearn-`. The course does not remove anything with another name.

If the check fails, its containers stay, so you can look at them. If it passes, the course removes them again.

To remove everything the course made, but keep your progress:

```bash
docker-learn cleanup
```

## Study with an AI tutor

If you use an AI coding agent (Claude Code, Codex, Copilot, Cursor or Gemini CLI), the course has a tutor for it. Open the agent in the course folder and type:

```
tutor me
```

- The tutor asks a few questions to see what you already know. Then it teaches with one question at a time.
- Say `I'm stuck` when an exercise does not pass. The tutor checks your file with the course's own check and helps you find the mistake. It does not hand you the solution.
- Say `resume` next time. The tutor keeps your skill map in `tutor-state.md`, a private file that git ignores.
- Say `just tell me` if you want the answer to one question anyway.

You do not need an agent for the course. Everything works without one.

## The stages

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

Each stage ends with a short quiz: 79 questions in total.

## Where it sits in the learning path

1. [Terminal](https://github.com/marks-mentorships/learn_terminal)
2. [Git and GitHub](https://github.com/marks-mentorships/learn_git_github)
3. SQL
4. Python for data
5. **Docker** (this course)
6. The tool courses, for example [Snowflake](https://github.com/marks-mentorships/learn_snowflake) and [AI agents](https://github.com/marks-mentorships/learn_ai_agents). The Airflow and Spark courses use Docker from the start or from an early stage, so take this one first.
7. The capstone, a project that puts the pieces together
