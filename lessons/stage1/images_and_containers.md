# Images and containers

Two words carry most of Docker. An **image** is a packaged set of files: a small Linux system, a program and its packages. A **container** is one run of an image.

## One image, many containers

An image does not change when you run it. Each container gets its own name, its own files and its own state. When a container writes a file, it writes into its own thin layer on top of the image. The other containers do not see that file.

So An can start three containers from one `python` image, break one, remove it and start again. The image stays as it was.

![One nginx image on the left. Three containers made from it on the right, named dlearn-a, dlearn-b and dlearn-c, each with its own thin layer of changes on top of the same image.](../../images/stage1/images_and_containers/01_one_image_three_containers.png)

## Read an image name

```text
python:3.13.18-slim-bookworm
```

- `python` is the **repository**: the name of a family of images.
- `3.13.18-slim-bookworm` is the **tag**: one member of that family.

If you write no tag, Docker uses the tag `latest`. `latest` is only a name. Its publisher can move it to a newer image at any time, so the same command can give you a different version next month. Write the full tag, so that your computer and Tuan's computer run the same thing.

When you run an image that is not on your computer yet, Docker downloads it first.

## Take apart docker run

```text
docker run --rm --name dlearn-hello alpine:3.25.1 echo hello from alpine
```

It prints:

```text
hello from alpine
```

- `docker run` makes a new container and starts it.
- `--rm` and `--name dlearn-hello` are flags for Docker.
- `alpine:3.25.1` is the image.
- `echo hello from alpine` is the command that runs inside the container.

**Flags for Docker go before the image. Words after the image go to the container.** Put a flag after the image and Docker does not read it. Here `--rm` is only a word that `echo` prints:

```text
$ docker run --name dlearn-flag alpine:3.25.1 echo --rm
--rm
```

This container was not removed. Remove it with `docker rm dlearn-flag`.

## Three flags you will use often

- `-d` (detached) runs the container in the background. It prints the container's id and gives you your terminal back. Without it, a web server keeps your terminal until you stop it.
- `--rm` removes the container when it ends.
- `-it` gives you a terminal inside the container. Type `exit` to leave.

```text
$ docker run --rm -it --name dlearn-shell alpine:3.25.1 sh
/ # hostname
0948d2509f39
/ # exit
```

`/ #` is the prompt inside the container. The name it prints is the container's id, so yours differs.

## See what you have

Start two containers from one nginx image. Each `docker run` prints a long id, different on every computer.

```bash
docker run -d --name dlearn-a nginx:1.30.9-alpine
docker run -d --name dlearn-b nginx:1.30.9-alpine
docker ps --filter name=dlearn-
```

```text
CONTAINER ID   IMAGE                 COMMAND                  CREATED         STATUS         PORTS     NAMES
96fbceb2cb40   nginx:1.30.9-alpine   "/docker-entrypoint.…"   2 seconds ago   Up 1 second    80/tcp    dlearn-b
48c53f9adf88   nginx:1.30.9-alpine   "/docker-entrypoint.…"   3 seconds ago   Up 2 seconds   80/tcp    dlearn-a
```

- `docker ps` lists running containers.
- `docker ps -a` lists stopped containers too.
- `--filter name=dlearn-` shows only names that contain `dlearn-`.

`docker images` lists the images on your computer. Give it a name to see one:

```text
$ docker images nginx:1.30.9-alpine
IMAGE                 ID             DISK USAGE   CONTENT SIZE   EXTRA
nginx:1.30.9-alpine   83cc137be609        103MB         29.6MB   U
```

`U` means that a container uses the image. Older Docker versions show other columns, and sizes differ between computers.

## A name can be used once

Start `dlearn-a` again while it still exists:

```text
$ docker run -d --name dlearn-a nginx:1.30.9-alpine
docker: Error response from daemon: Conflict. The container name "/dlearn-a" is already in use by container "48c53f9adf88d827ea8da0477d6381a52c5c33653b9c60fcb16de65730cbce20". You have to remove (or rename) that container to be able to reuse that name.
```

Remove both containers. `-f` also removes a running one.

```bash
docker rm -f dlearn-a dlearn-b
```

## Common mistakes

- **A flag after the image.** `docker run --name dlearn-a nginx:1.30.9-alpine -d` gives `-d` to the container, not to Docker.
- **No tag.** `nginx` means `nginx:latest`, which can change.
- **Forgetting `-d` for a server.** Your terminal seems stuck. Press `Ctrl+C` to stop the server.
- **Reusing a name.** Remove the old container first with `docker rm -f NAME`.

Press `n` and do the exercise.
