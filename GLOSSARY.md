# Glossary

Words used in this course. The words every course shares (stage, item, lesson, exercise) are in the [engine glossary](https://github.com/marks-mentorships/learn_engine/blob/main/GLOSSARY.md).

## Images and containers

**Image**:
A packaged file system plus the settings for starting it, such as the default command. It does not change after it is built.
_Avoid_: Template, snapshot

**Container**:
One run of an image, with its own name, files and state. It still exists after it stops, until you remove it.
_Avoid_: Virtual machine, instance

**Main process**:
The program a container starts first. When it ends, the container stops.
_Avoid_: PID 1 (except once, to explain it)

**Exit code**:
The number a program gives back when it ends. 0 means success, and any other number means that something went wrong.
_Avoid_: Return value, error number

**Tag**:
The part of an image name after the colon, such as `17.12-alpine`. Without one, Docker uses `latest`.
_Avoid_: Version label

**Registry**:
A server that stores images, so that other computers can download them. This course uses Docker Hub.
_Avoid_: Repository, store

**Docker client**:
The `docker` command you type. It sends your request to the Docker server.
_Avoid_: CLI tool

**Docker server**:
The program that builds images and runs containers. On a Mac it runs inside a small Linux virtual machine.
_Avoid_: Daemon (except to explain an error message), engine (except in the name Docker Engine)

## Ports, settings and data

**Publish a port**:
Connect a port on your computer to a port in a container with `-p`, so that programs on your computer can reach it.
_Avoid_: Expose, open

**Environment variable**:
A named value that a program reads when it starts. Containers get their settings this way, with `-e` or in compose.yaml.
_Avoid_: Parameter

**Named volume**:
Storage that Docker manages under a name. It stays when the container is removed.
_Avoid_: Mount, disk

**Bind mount**:
A folder or file on your computer that a container sees at a path of its own. Both sides use the same files.
_Avoid_: Mount, shared folder

## Building images

**Dockerfile**:
A text file with the steps that build an image.
_Avoid_: Docker script

**Layer**:
The file changes made by one build step, stored on top of the layers below. Images that share layers store them once.
_Avoid_: Level

**Build cache**:
The saved results of earlier build steps. Docker uses a result again until a step or its files change, and then runs that step and all later ones.
_Avoid_: Temporary files

**Build context**:
The folder you give to `docker build`. The build can copy files only from there.
_Avoid_: Working folder

**`.dockerignore`**:
A file that lists what to leave out of the build context, such as secrets and large data files.
_Avoid_: Gitignore

**Multi-stage build**:
A Dockerfile with more than one `FROM`. The last stage copies only what it needs, so the final image stays small.
_Avoid_: Stage without "build" (a stage is a part of this course)

## Several containers

**Network**:
A private connection between containers. On a network that you create, containers find each other by name.
_Avoid_: Link

**Docker Compose**:
The part of Docker that starts several containers from one file, with `docker compose`.
_Avoid_: docker-compose (the old version 1 command)

**Service**:
One entry under `services:` in compose.yaml. It describes how to run one part of the stack, and its name works as a host name.
_Avoid_: Container (a service starts containers)

**Stack**:
All the services in one compose.yaml, running together.
_Avoid_: Cluster, system

**Compose project**:
The name that groups what Compose made for one stack. It comes from `name:` in the file, from `-p`, or from the folder name.
_Avoid_: App

**Healthcheck**:
A command that Docker runs again and again inside a container to see if the program is ready, not only started.
_Avoid_: Test, ping

**Prune**:
Remove everything of one kind that is not in use. Without a filter it also removes what belongs to your other projects.
_Avoid_: Clean, reset
