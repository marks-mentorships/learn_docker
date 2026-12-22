# The life of a container

A container is created, runs, and ends. When it ends it is still there until somebody removes it.

## Three states

- **Created:** the container exists, but its program has not run.
- **Running:** its program is running.
- **Exited:** its program has ended.

**Stopped is not removed.** A stopped container keeps its name, its files and its logs until you run `docker rm`. `docker ps` hides it. `docker ps -a` shows it.

![State diagram. docker create makes a created container, docker start makes it running, docker stop or docker kill makes it exited, and docker start runs an exited one again. docker rm removes a created or exited container. The exited container still exists.](../../images/stage1/container_lifecycle/01_states.png)

`docker run` does two steps in one: `docker create`, then `docker start`.

## The main process

The **main process** is the program that the container was started to run. A container lives as long as its main process. When that process ends, the container stops.

That is why this container stops at once. The `alpine` image starts a shell, and a shell with no terminal and no input has nothing to do:

```bash
docker run -d --name dlearn-quick alpine:3.25.1
docker ps -a --filter name=dlearn-quick
```

```text
CONTAINER ID   IMAGE           COMMAND     CREATED         STATUS                    PORTS     NAMES
065c37f6edc7   alpine:3.25.1   "/bin/sh"   2 seconds ago   Exited (0) 1 second ago             dlearn-quick
```

Do you see `Up Less than a second`? Then you looked before the shell ended. Run `docker ps -a` again.

nginx stays up because it is a server: it waits for requests and does not end by itself.

## Stop, start, remove

- `docker stop NAME` asks the main process to end (it sends the signal SIGTERM, unless the image names another stop signal). After 10 seconds it forces it (SIGKILL).
- `docker kill NAME` forces it at once.
- `docker start NAME` starts the same container again: same name, same files. It also works on a created container.
- `docker rm NAME` removes a container that is not running. `docker rm -f NAME` kills it first.

```text
$ docker run -d --name dlearn-b nginx:1.30.9-alpine
96fbceb2cb409c70987e3ea77bb144f1f7d389c150a75734948ee3012f4ddd01
$ docker rm dlearn-b
Error response from daemon: cannot remove container "dlearn-b": container is running: stop the container before removing or force remove
```

The nginx image names SIGQUIT as its stop signal. nginx reacts to it and stops in less than 1 second, with exit code 0. `sleep 600` as the main process is different. Linux ignores a signal for the main process when the program has no code for that signal. `sleep` has none, so Docker waits 10 seconds and then kills it. The exit code is 137.

## Exit codes

When the main process ends, it leaves a number: the **exit code**.

| Code | Meaning |
|---|---|
| 0 | Success |
| 1, 2 | The program reported an error itself |
| 126 | The command was found but could not be run |
| 127 | The command was not found |
| 137 | 128 + 9: killed with SIGKILL |
| 143 | 128 + 15: ended by SIGTERM |

`docker ps -a` shows the code in the STATUS column. `docker inspect` prints only the value you ask for:

```bash
docker run --name dlearn-x alpine:3.25.1 sh -c 'exit 3'
docker ps -a --filter name=dlearn-x
docker inspect --format '{{.State.ExitCode}}' dlearn-x
```

```text
CONTAINER ID   IMAGE           COMMAND            CREATED        STATUS                              PORTS     NAMES
1122135cca92   alpine:3.25.1   "sh -c 'exit 3'"   1 second ago   Exited (3) Less than a second ago             dlearn-x
3
```

`sh -c 'exit 3'` asks a shell inside the container to end with code 3.

## A command that never started

If the command does not exist in the image, the container is made but the program cannot start. Here `lsit` is a typing mistake for `ls`:

```bash
docker run --name dlearn-nf alpine:3.25.1 lsit
```

Docker prints a long error. It contains this:

```text
exec: "lsit": executable file not found in $PATH
```

The container stays in the state **Created**. `docker ps -a` shows `Created` and no code. `docker inspect` still has it:

```text
$ docker inspect --format '{{.State.Status}} {{.State.ExitCode}}' dlearn-nf
created 127
```

## Clean up

```bash
docker rm -f dlearn-quick dlearn-x dlearn-nf dlearn-b
```

## Common mistakes

- **Thinking that stop removes.** The name is still taken until `docker rm`.
- **Using `docker run` to restart.** `docker run` makes a new container. `docker start` runs the one you have.
- **Looking only at `docker ps`.** A container that crashed is not in that list. Add `-a`.
- **Reading 137 as a bug in your code.** It says that something killed the process: `docker kill`, a `docker stop` that waited too long, or too little memory.

Press `n` and do the exercise.
