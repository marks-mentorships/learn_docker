# A method for broken containers

A container that worked on Friday is broken on Monday. Do not guess. Go through four steps, in order: **state**, **logs**, **settings**, **look inside**. Then change one thing and try again.

![A flowchart. Step 1, state: Created means read the error from run or up. Exited or Restarting leads to step 2, logs. Created includes exit code 127, command not found. Unhealthy leads to the healthcheck result. Exit code 137 means check OOMKilled. Step 3 is settings, step 4 is look inside. Then change one thing and try again.](../../images/stage8/debug_method/01_four_steps.png)

## Step 1: state

```bash
docker ps -a
docker compose ps -a
```

`-a` also lists containers that are not running. Read the `STATUS` column.

| Status | Meaning | Next |
|---|---|---|
| `Created` | it never started | read the error that `run` or `up` printed |
| `Exited (1)` | the main process ended, with this exit code | logs |
| `Restarting (1)` | a restart policy starts it again and again | logs |
| `Up ... (unhealthy)` | it runs, but the healthcheck fails | the healthcheck |
| `Up` | it runs | logs, then the port |

A `Created` container has empty logs, because no program ran. The error is also kept here:

```bash
docker inspect --format '{{.State.Error}}' NAME
```

For an unhealthy container, the service log may say nothing. Read what the healthcheck itself got:

```bash
docker inspect --format '{{json .State.Health}}' NAME
```

Look for `"Output"`, for example `127.0.0.1:6000 - no response`.

## Step 2: logs

```bash
docker logs NAME
docker compose logs SERVICE
```

Start at the **first** error. Later errors are often caused by it. In a Python traceback, skip the lines that start with `File`. Find the first line that starts with an error name, such as `KeyError:` or `psycopg.OperationalError:`.

In a stack, fix the service that fails first. A service that waits for it stays in `Created` and has nothing to tell you.

## Step 3: settings

Is the value what you think it is? `docker inspect` shows what one container really got. `docker compose config` shows the whole file as Compose reads it: it finds YAML mistakes, and it shows ports, variables and healthchecks.

If a container runs but the page does not answer, compare two numbers: the **right** side of the `ports` line, and the port the program says it listens on in its log. When they differ, `curl` may say `Empty reply from server` or `Connection reset by peer`.

## Step 4: look inside

```bash
docker exec -it NAME sh                        # it is running
docker run --rm -it IMAGE sh                   # it stops at once
docker run --rm -it --entrypoint sh IMAGE      # the image has an ENTRYPOINT
```

Then `pwd` and `ls` show the folder you are in and the files that are there.

## Messages and meanings

| Message | Meaning |
|---|---|
| `port is already allocated` or `address already in use` | the port on your computer is taken: change your computer's port, the `18088` in `127.0.0.1:18088:80` |
| `not found` after an image name | no such image or tag |
| `executable file not found in $PATH` (code 127) | the command is not in the image |
| `can't open file '/app/reports.py'` | wrong file name, folder or `WORKDIR` |
| `Connection refused` to `127.0.0.1` | `localhost` in a container is the container itself |
| `could not translate host name` or `failed to resolve host` | wrong service name, or not on the same network |
| `password authentication failed` | the two passwords differ, or an old volume keeps the old one |
| exit code 137 and no error | often out of memory: check `OOMKilled` |

A program that is not Docker may also hold your port, and you may get no error at all. The page you open is then the other program's page.

## Worked example

A container should print a report. It does not.

```bash
docker run -d --name dlearn-report python:3.13.18-slim-bookworm python -c 'import os; city = os.environ["CITY"]; print("report for", city)'
docker ps -a --filter name=dlearn-report
```

```text
CONTAINER ID   IMAGE                          COMMAND                  CREATED         STATUS                    PORTS     NAMES
0cdf42998d05   python:3.13.18-slim-bookworm   "python -c 'import o…"   3 seconds ago   Exited (1) 1 second ago             dlearn-report
```

It ended with code 1. Your id and times will differ. Read the logs:

```bash
docker logs dlearn-report
```

```text
Traceback (most recent call last):
  File "<string>", line 1, in <module>
...
KeyError: 'CITY'
```

The program wants a variable named `CITY`. Check what the container got:

```bash
docker inspect --format '{{.Config.Env}}' dlearn-report
```

```text
[PATH=/usr/local/bin:... LANG=C.UTF-8 ... PYTHON_VERSION=3.13.18 ...]
```

There is no `CITY`. That is the cause. A container keeps its settings, so remove it and run a new one:

```bash
docker rm dlearn-report
docker run --rm -e CITY=Hanoi python:3.13.18-slim-bookworm python -c 'import os; city = os.environ["CITY"]; print("report for", city)'
```

```text
report for Hanoi
```

## Memory

A container can have a memory limit, set with `--memory`. A process that goes over it is killed from outside, so it cannot log anything. The log just stops.

```bash
docker inspect --format '{{.State.ExitCode}} {{.State.OOMKilled}} {{.HostConfig.Memory}}' NAME
```

```text
137 true 134217728
```

**OOM** means out of memory. The last number is the limit in bytes: divide by 1024 twice to get megabytes (here 128). Code 137 alone is not proof. `docker kill` gives 137 too, with `OOMKilled` false.

On Mac and Windows, containers also share the memory of one virtual machine:

- **Mac:** Docker Desktop, Settings, Resources.
- **WSL:** the `.wslconfig` file in your Windows user folder sets the limit for WSL 2.

## Common mistakes

- Using `docker ps` without `-a`, so the dead container is invisible.
- Changing several things at once. You do not learn which one helped.
- Editing `compose.yaml` and not running `docker compose up -d` again. After a code change, add `--build`.

Press `n` and do the exercise.
