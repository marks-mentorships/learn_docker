# Your first Dockerfile

So far you ran images that other people made. Now An makes one, so that Tuan can run An's report without installing anything.

## A Dockerfile is the recipe

A **Dockerfile** is a text file named `Dockerfile`, with one instruction per line. `docker build` reads it and makes an image.

```bash
docker build -t dlearn-report .
```

- `docker build` makes an image from a Dockerfile.
- `-t dlearn-report` gives the image a name.
- `.` is the folder to build from. Here: the folder you are in.

![A folder with Dockerfile, report.py and bookings.csv. docker build turns it into an image made of the instructions FROM, WORKDIR, COPY and CMD. docker run starts a container that prints a table. RUN and COPY happen at build time, CMD at every start.](../../images/stage4/dockerfile_basics/01_build_and_run.png)

## The five instructions

| Instruction | What it does |
|---|---|
| `FROM python:3.13.18-slim-bookworm` | picks the base image to start from |
| `WORKDIR /app` | makes the folder `/app` in the image and works in it |
| `COPY one.py two.csv ./` | copies files from your folder into the image |
| `RUN pip install ...` | runs a command while the image is built |
| `CMD ["python", "one.py"]` | says what a container runs when it starts |

`COPY` takes the sources first and the destination last. `./` means the current folder of the image, the one `WORKDIR` set. When you copy several files, end the destination with `/`, so that it is a folder.

`CMD` takes a list in square brackets: the program, then each argument, each in double quotes. A Dockerfile has one `CMD`. If you write two, only the last one counts.

## The build context

The dot in `docker build -t NAME .` is the **build context**: the only folder `COPY` can read from. A line like `COPY ../notes.txt ./` cannot reach the folder above. Docker looks for `notes.txt` inside the context, and the build stops:

```
ERROR: failed to build: failed to solve: failed to compute cache key: failed to calculate checksum of ref ...: "/notes.txt": not found
```

Put every file you need in the folder you build.

## RUN is build time, CMD is start time

`RUN` happens once, when you build. The result is saved in the image. `CMD` does not run during the build. It runs every time a container starts. Most beginners mix these two up.

- Installing a package: `RUN`.
- Printing today's report: `CMD`.

## Installing Python packages

A **requirements.txt** file lists packages, one per line, with exact versions such as `tabulate==0.10.0`. The exact version keeps the image the same next month.

The command that installs them in the image is:

```bash
pip install --no-cache-dir -r requirements.txt
```

- `-r requirements.txt` installs everything in the file.
- `--no-cache-dir` does not keep the downloaded files, so the image is smaller.

pip runs inside the image, so the file must be in the image before pip reads it. You need no virtual environment: the image is the environment.

The build output may show `WARNING: Running pip as the 'root' user ...` and a notice about a newer pip. Both are harmless here.

## A worked example

Make an empty folder, go into it, and create a file named `Dockerfile` with two lines:

```dockerfile
FROM alpine:3.25.1
CMD ["echo", "hello from my image"]
```

Build it:

```bash
docker build -t dlearn-hi .
```

The output ends like this. Ids, times and the text after `docker:` differ on your computer:

```
[+] Building 1.8s (5/5) FINISHED                                docker:orbstack
 => [internal] load build definition from Dockerfile                       0.1s
 ...
 => CACHED [1/1] FROM docker.io/library/alpine:3.25.1@sha256:deacde40308b  0.1s
 => exporting to image                                                     0.2s
 ...
 => => naming to docker.io/library/dlearn-hi:latest                        0.0s
```

`CACHED` means Docker already had that step. Now run it:

```bash
docker run --rm dlearn-hi
```

```
hello from my image
```

## Building again

If you change a file, build again. A container never sees your edit by itself.

Building with the same name moves the name to the new image. Containers that already run keep the old image. To use the new one, start a new container.

## Common mistakes

- Leaving out the dot at the end of `docker build`.
- Editing a file and running the image again without a build.
- Using `RUN` for the program that should run at start.
- Single quotes in `CMD ['python', 'report.py']`. The build only warns, then the container fails with `/bin/sh: 1: [python,: not found`.
- `COPY a.txt b.txt /app` without `/` at the end, when `/app` is not a folder yet. You get one file named `/app`, not a folder.
- Copying a script but not the data file it reads.

Press `n` and do the exercise.
