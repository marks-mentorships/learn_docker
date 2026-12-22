# docker logs and docker exec

A container runs apart from your terminal. When something goes wrong inside it, you need two tools. `docker logs` shows what it printed. `docker exec` runs a command inside it.

![A container box holds two processes. The main process is nginx: what it writes to stdout and stderr goes to docker logs. A second small process, sh, is started from outside by docker exec.](../../images/stage2/logs_and_exec/01_logs_and_exec.png)

## Read what a container printed

Start a web server to look at:

```bash
docker run -d --name dlearn-web nginx:1.30.9-alpine
docker logs --tail 3 dlearn-web
```

```text
2026/12/22 13:15:24 [notice] 1#1: start worker process 38
2026/12/22 13:15:24 [notice] 1#1: start worker process 39
2026/12/22 13:15:24 [notice] 1#1: start worker process 40
```

Your times and numbers will differ.

`docker logs` shows what the **main process** wrote to **stdout** (normal output) and **stderr** (errors and warnings).

- `--tail 20` shows only the last 20 lines.
- `-f` follows the log and prints new lines as they come. `Ctrl+C` stops following. The container keeps running.
- `--since 10m` shows the lines of the last 10 minutes.

To search a log, send both outputs through the pipe. A plain `|` passes on stdout only, so add `2>&1`:

```bash
docker logs dlearn-web 2>&1 | grep "nginx/"
```

`docker logs` also works on a stopped container. `docker ps -a` lists stopped containers too. Its `STATUS` column shows the exit code, for example `Exited (3)`.

## When the log is empty

`docker logs` does not see a file. A program that writes its log to a file inside the container shows nothing here.

Python can also hold lines back. With no terminal attached, it **buffers** normal output: it keeps lines in memory and writes them later. This job prints two lines, then waits:

```bash
docker run -d --name dlearn-job python:3.13.18-slim-bookworm python -c 'import sys,time; print("job started"); print("warning: 2 cities have no bookings", file=sys.stderr); time.sleep(600)'
docker logs dlearn-job
```

```text
warning: 2 cities have no bookings
```

The warning went to stderr, which is written at once. `job started` is still in memory. Remove the job with `docker rm -f dlearn-job` and run it again with `python -u`:

```text
job started
warning: 2 cities have no bookings
```

`-u` turns buffering off. Remove this job too when you have read it. The variable `PYTHONUNBUFFERED=1` does the same. Without it, error lines can also appear **before** normal lines in a log. So read the whole log, not only its end.

## Run a command inside

`docker exec` starts a second process in a **running** container:

```bash
docker exec -it dlearn-web sh
```

- `-i` keeps your keyboard connected.
- `-t` gives the shell a terminal, so you see a prompt.
- `sh` is the command to run. Alpine images have `sh`, not `bash`.

```text
/ # ls /usr/share/nginx/html
50x.html    index.html
/ # exit
```

`exit` ends the shell, not the container. For one command you do not need `-it`. In an exercise file, leave out `-t`: the check has no terminal.

```bash
docker exec dlearn-web ls /usr/share/nginx/html
```

On a stopped container, `docker exec` fails with `Error response from daemon: container <id> is not running`.

## Who handles the `>`?

```bash
docker exec dlearn-web echo hello > note.txt
```

Your own shell reads `>` first. It runs `docker exec` and saves the output in `note.txt` **on your computer**. Nothing is written in the container.

To redirect inside the container, give the whole line to a shell there:

```bash
docker exec dlearn-web sh -c 'echo hello > /usr/share/nginx/html/note.txt'
docker exec dlearn-web cat /usr/share/nginx/html/note.txt
```

```text
hello
```

`sh -c` means: run this text as a command line. The single quotes stop your shell from reading the `>`.

## Changes do not last

A change made with `docker exec` lives in that one container. Remove the container, start a new one from the same image, and `note.txt` is gone. To make a change stay, fix the image. Stage 4 shows how.

Clean up:

```bash
docker rm -f dlearn-web
```

## Common mistakes

- Running `docker exec` on a stopped container. Use `docker logs` there.
- Typing `bash` in an alpine image. Use `sh`.
- Leaving out the quotes after `sh -c`.
- Reading an empty log as "nothing happened". Check buffering and log files.

Press `n` and do the exercise.
