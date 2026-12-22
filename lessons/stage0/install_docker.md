# Install Docker and check it

## Install

**Mac:** install [Docker Desktop](https://docs.docker.com/desktop/setup/install/mac-install/), open it and wait until it says the engine is running. OrbStack and Colima work too.

**WSL:** on Windows, use WSL with Ubuntu. Pick one of these:

- Docker Desktop on Windows, with [WSL integration](https://docs.docker.com/desktop/features/wsl/) turned on for Ubuntu.
- [Docker Engine](https://docs.docker.com/engine/install/ubuntu/) installed inside Ubuntu, with systemd turned on.

Run every command of this course in Ubuntu. Keep the course folder in your Linux home folder, such as `/home/an/learn_docker`. Do not keep it under `/mnt/c`: that is the Windows disk, and file access from Linux to it is much slower.

On Linux with Docker Engine (also inside Ubuntu), your user must be in the `docker` group:

```bash
sudo usermod -aG docker $USER
```

Then log in again. On WSL, close Ubuntu, run `wsl --shutdown` in PowerShell, and open Ubuntu again. Know what this does: a user in the `docker` group has root-level power over the computer.

Docker Desktop is free for personal use, education and small companies. For the current rule, read [Docker's pricing page](https://www.docker.com/pricing/).

## Client and server

Docker has two parts. The **client** is the `docker` command you type. The **server** is the program in the background that downloads images and runs containers. The client sends your request to the server.

![Your terminal runs the docker client. It sends a request to the Docker server. On Mac and Windows the server and its containers run inside a small Linux virtual machine. On plain Linux there is no virtual machine.](../../images/stage0/install_docker/01_client_server.png)

Ask both for their version:

```bash
docker version --format '{{.Client.Version}} {{.Server.Version}} {{.Server.Os}}'
```

```
29.8.2 29.8.2 linux
```

- `--format` picks the values to print. The three are the client version, the server version and the server's operating system.
- Your version numbers may differ.

Plain `docker version` prints two long blocks, `Client` and `Server`. When the server cannot be reached, you get only the first one and an error:

```
Client:
 Version:           29.8.2
 API version:       1.56
 Go version:        go1.26.8
 Git commit:        7fc2dff
 Built:             Sun Oct 11 12:42:20 2026
 OS/Arch:           darwin/arm64
 Context:           default
failed to connect to the docker API at unix:///tmp/no-docker.sock; check if the path is correct and if the daemon is running: dial unix /tmp/no-docker.sock: connect: no such file or directory
```

**No Server section means Docker is not started**, or your terminal cannot reach it. Start Docker and try again. The path, the context and the numbers differ between computers. Older versions say `Cannot connect to the Docker daemon`.

## Containers are Linux

A container runs Linux programs. A Mac or Windows computer cannot run them directly, so Docker keeps a small Linux **virtual machine** (a computer inside your computer) and runs the server there. That is why the server says `linux`.

`uname -s` prints the name of an operating system. Run it on your computer, then inside a container:

```bash
uname -s
docker run --rm alpine:3.25.1 uname -s
```

```
Darwin
Linux
```

`Darwin` is macOS. On WSL both lines say `Linux`, because Ubuntu is already Linux.

A container also brings its own files. `cat /etc/os-release` shows which Linux distribution (which kind of Linux) those files come from. The line that starts with `ID=` names it.

## Pull and run

- `docker pull IMAGE` downloads an image. It starts nothing.
- `docker run IMAGE` makes a container from an image and starts it. It downloads the image first if it is missing.
- `docker run --name NAME IMAGE` also gives the container a name.

Anything after the image name is the command to run in the container, such as `python --version`. With `--rm`, the container is removed when the command ends.

Try all three steps of one container's life:

```bash
docker pull alpine:3.25.1
docker run --name dlearn-demo alpine:3.25.1 echo hello
docker rm dlearn-demo
```

```
3.25.1: Pulling from library/alpine
Digest: sha256:deacde40308b959536d03736c06b3d40e090189155a25fe244ec5c606cf9dc2e
Status: Image is up to date for alpine:3.25.1
docker.io/library/alpine:3.25.1
hello
dlearn-demo
```

The first four lines come from `pull`. Here the image was already there. A first download also shows progress lines. Then `run` prints `hello`. Last, `docker rm` removes the stopped container and prints its name.

## Check Compose

```bash
docker compose version
```

```
Docker Compose version v5.5.0
```

You need **v2.20 or newer**. Write it with a space: `docker compose`. You may see `docker-compose`, with a dash, in old guides. That is the old spelling from version 1, which is no longer supported. Some computers still have a command with that name, but this course never uses it.

## Common mistakes

- Docker Desktop is installed but not open. There is no Server section.
- Using a name twice. A stopped container still owns its name:

```
docker: Error response from daemon: Conflict. The container name "/dlearn-demo" is already in use by container "51c4...". You have to remove (or rename) that container to be able to reuse that name.
```

Remove the old one with `docker rm dlearn-demo`. The long id differs every time.

- Expecting `docker pull` to start something. It only downloads.
- **WSL:** Docker Desktop is running, but WSL integration is off for Ubuntu.

Press `n` and do the exercise.
