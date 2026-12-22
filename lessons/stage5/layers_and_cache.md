# Layers and the build cache

An changes one line in `report.py` and builds again. Some builds take seconds. Others install every package again. The order of the Dockerfile decides which.

## An image is a stack of layers

A **layer** is the set of files that one step of a build adds or changes. `RUN` and `COPY` add layers. `docker history` lists them, newest first. Here is an image built from `report.py` and `bookings.csv`, as in Stage 4:

```bash
docker history dlearn-cache
```

```text
IMAGE          CREATED         CREATED BY                                      SIZE
83e3983f13d5   2 seconds ago   CMD ["python" "report.py"]                      0B
<missing>      2 seconds ago   COPY report.py bookings.csv ./ # buildkit       16.4kB
<missing>      2 hours ago     WORKDIR /app                                    0B
<missing>      3 days ago      CMD ["python3"]                                 0B
```

The list goes on with the layers of the base image: `FROM` brings all of them. The output is cut here, and so is the last column. Ids, times and sizes differ on your computer. `<missing>` is normal. `CMD` only sets something, so it shows `0B`.

## Docker reuses layers

The **build cache** holds layers from earlier builds. Docker reuses a layer when the instruction and its input files are the same as before. The build output then says `CACHED`.

An builds this Dockerfile three times:

```dockerfile
FROM python:3.13.18-slim-bookworm
WORKDIR /app
COPY report.py bookings.csv ./
CMD ["python", "report.py"]
```

```bash
docker build -t dlearn-cache .
```

These are the step lines of each build. The other lines are left out.

First build. Stage 4 images start with the same `FROM` and `WORKDIR` lines, so `WORKDIR` is already cached and only `COPY` runs:

```text
 => [1/3] FROM docker.io/library/python:3.13.18-slim-bookworm@sha256:e7eb637a371cde6969075753
 => CACHED [2/3] WORKDIR /app
 => [3/3] COPY report.py bookings.csv ./
```

Second build, nothing changed:

```text
 => [1/3] FROM docker.io/library/python:3.13.18-slim-bookworm@sha256:e7eb637a371cde6969075753
 => CACHED [2/3] WORKDIR /app
 => CACHED [3/3] COPY report.py bookings.csv ./
```

The `FROM` line may not say `CACHED`, but Docker does not download the base again.

Third build, after a new comment in `report.py`:

```text
 => [1/3] FROM docker.io/library/python:3.13.18-slim-bookworm@sha256:e7eb637a371cde6969075753
 => CACHED [2/3] WORKDIR /app
 => [3/3] COPY report.py bookings.csv ./
```

Docker compares the contents of the files, not their dates. If you undo an edit, the old layer can be used again.

## One change rebuilds everything below it

After the first step that changed, Docker builds every step below it again. It does this even when those instructions are the same.

So order the Dockerfile by how often things change:

1. The base image. It almost never changes.
2. The list of packages, then the step that installs them. They change sometimes.
3. Your code and data. They change every day.

To follow this order, use two `COPY` lines. The first copies only what the install step reads. The second comes after the install.

![Two stacks of build steps after an edit to report.py. When the code is copied before pip install, the copy and pip are built again. When the package list is copied first, only the last copy is built again.](../../images/stage5/layers_and_cache/01_order.png)

## Keep files out with .dockerignore

`docker build .` sends the folder to Docker as the build context. `COPY . .` then copies all of it: `.env`, `.git`, `.venv` and every export.

A file named `.dockerignore`, next to the Dockerfile, lists what to leave out:

```text
# one pattern per line, comments start with #
.env
.git
*.log
exports
```

- A name matches in the top folder of the build context only. `exports` also leaves out everything inside that folder.
- Write `**/exports` to match a folder with that name at any depth. This differs from `.gitignore`.
- You may list `Dockerfile` itself. The build still works.

A secret that reaches a layer stays there. A later `RUN rm` only hides the file. Anyone who has the image can still read the layer. So keep secrets out of the context.

## Build without the cache

Sometimes you want the `RUN` and `COPY` steps to run again, for example to get newer system packages:

```bash
docker build --no-cache -t dlearn-cache .
```

## Common mistakes

- **Copying all the code before installing packages.** Every code edit then installs them again.
- **Thinking `rm` removes a secret.** The earlier layer still holds it.
- **Ignoring a file that the program needs.** The build works, but the container fails.
- **Expecting `raw` to match `data/raw`.** Write `**/raw` for that.

Press `n` and do the exercise.
