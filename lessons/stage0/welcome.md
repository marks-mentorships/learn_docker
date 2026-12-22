# What Docker is for

## It works on my machine

An is the first analyst at a small homestay booking app. She writes `report.py` to count bookings. It fails on her laptop, which has Python 3.11. It runs on Tuan's laptop, which has 3.13. Linh, the founder, has no Python at all.

The script is fine. The computers are different. The same happens with a database: one laptop has Postgres installed, another does not, and a third has an older version.

**Docker** runs a program together with everything it needs: the right Python, the script and its packages. You hand over all of it at once, so it runs the same way on every computer that has Docker.

![Three laptops, shown twice. Without Docker, An has Python 3.11 and Linh has no Python, so report.py fails for both and runs only for Tuan, who has 3.13. With Docker, all three run the same container, which holds Python 3.13, report.py and its packages.](../../images/stage0/welcome/01_same_box.png)

## Four words

- An **image** is a package of files plus a start command. It holds the program and everything the program needs. An image does not run. It is the thing you download and keep.
- A **container** is one run of an image. You can make many containers from one image. Each one has its own copy of the files to work in.
- A **registry** is the place images are downloaded from. This course uses Docker Hub, the registry Docker uses when you name no other.
- **Compose** is the part of Docker that starts several containers from one file. You meet it in stage 6.

An image has a name and a **tag**, written `name:tag`. In `python:3.13.18-slim-bookworm`, the name is `python` and the tag is `3.13.18-slim-bookworm`. The tag says which version you get.

## Where data people meet Docker

- A local Postgres database for a project, without installing Postgres.
- Airflow, a tool that runs data jobs on a schedule. Its local setup is several containers.
- A Spark cluster on one laptop, to try out big data tools.
- A loading job that runs on a cloud server, the same way it ran on your laptop.

## A first look

You do not have to type this yet. The next lesson installs Docker. This command runs `echo hello` inside a small Linux image called `alpine`:

```bash
docker run --rm alpine:3.25.1 echo hello
```

```
hello
```

- `docker run` makes a container from an image and starts it.
- `--rm` removes the container when it ends.
- `alpine:3.25.1` is the image.
- `echo hello` is the command to run inside the container. It goes after the image name.

In slow motion, four things happen:

1. Docker looks for the image on your computer. If it is not there, Docker says `Unable to find image 'alpine:3.25.1' locally` and downloads it.
2. Docker makes a new container from the image.
3. `echo hello` runs in the container and prints `hello`.
4. The command ends, so the container stops. `--rm` removes it. The image stays.

## How this course works

Each exercise is one file: `run.sh`, `Dockerfile`, `.dockerignore`, `compose.yaml` or `facts.txt`.

1. Open the file and read the steps at the top.
2. Try the commands in a second terminal tab, inside the exercise folder.
3. Put your answer in the file and save it.
4. Press `v` in the course window.

When you press `v`, the check removes the containers, volumes and networks whose names start with `dlearn-`. Then it runs your file from a clean start and looks at what Docker has. So a command you typed by hand does not count. Only what is in the file counts.

This also means that `v` deletes what you started by hand under a `dlearn-` name. Downloaded images stay. If a check fails, the containers from that run stay too, so you can look at them. If it passes, the check removes them again. To look around after a pass, run the commands again in your terminal.

## What the course leaves alone

You may already have containers, volumes or networks for other projects. The course never touches one whose name does not start with `dlearn-`.

## Common mistakes

- Calling an image a container. The image is the package on disk. The container is one run of it.
- Keeping something important under a `dlearn-` name. The next check deletes it.
- Typing the right command in the terminal but not saving it in the exercise file.
- Writing the command before the image name. Options such as `--rm` go before the image. The command goes after it.

Press `n` to move on.
