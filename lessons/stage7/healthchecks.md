# Healthchecks and start order

## Started is not ready

A container is "Up" as soon as its main process starts. That says nothing about the program inside. A new Postgres needs a few seconds to prepare its data folder. A loader that connects at once gets `Connection refused` and ends with an error.

![Timeline of a new Postgres container: first a temporary server on a socket file only, then a restart, then the real server on port 5432. A loader that starts at once fails. A loader that waits for healthy loads 240 bookings.](../../images/stage7/healthchecks/01_started_not_ready.png)

## Healthcheck

A **healthcheck** is a command that Docker runs inside the container again and again. Exit code 0 means the check passed. The container has one of three states:

- `starting`: no check has passed yet
- `healthy`: the last check that counts passed
- `unhealthy`: too many checks in a row failed

In `compose.yaml`, `healthcheck:` is a key of a service:

- `test`: the command. `["CMD", "program", "arg"]` runs a program directly. `["CMD-SHELL", "one line"]` runs the line in a shell, so you can use `||` or a pipe.
- `interval`: the time between two checks
- `timeout`: how long one check may take
- `retries`: how many failures in a row make it `unhealthy`
- `start_period`: extra time at the start. Failures in this time do not count.

## Postgres needs `-h 127.0.0.1`

`pg_isready` asks a Postgres server whether it accepts connections. It does not test your password.

On the first start, the Postgres image runs a temporary server to set up the database. That server listens only on a **socket file** (a way to connect from inside the same container), not on the network. Without `-h`, `pg_isready` asks the socket and can say yes too early. With `-h 127.0.0.1` it connects over the network, as your loader does, and says yes only when the real server is there.

## Start order

The short form `depends_on: [web]` only orders the starts: `web` starts first. Nobody waits until it is ready. The long form has a **condition**:

| Condition | The service starts when the other one |
|---|---|
| `service_started` | has started (the short form means this) |
| `service_healthy` | passes its healthcheck |
| `service_completed_successfully` | has ended with exit code 0 |

The last one is for a **job**: a container that does one task and ends.

## Example: a web server and two jobs

```yaml
name: dlearn-hello

services:
  web:
    image: nginx:1.30.9-alpine
    healthcheck:
      test: ["CMD", "wget", "-q", "--spider", "http://127.0.0.1/"]
      interval: 5s
      timeout: 3s
      retries: 3

  hello:
    image: alpine:3.25.1
    command: wget -q -O /dev/null http://web/
    depends_on:
      web:
        condition: service_healthy

  report:
    image: alpine:3.25.1
    command: echo web answered
    depends_on:
      hello:
        condition: service_completed_successfully
```

`wget -q --spider` asks for the page and saves nothing. `docker compose up -d` shows the waiting (part of the output):

```
 Container dlearn-hello-web-1 Waiting 
 Container dlearn-hello-web-1 Healthy 
 Container dlearn-hello-hello-1 Starting 
 Container dlearn-hello-hello-1 Started 
 Container dlearn-hello-hello-1 Waiting 
 Container dlearn-hello-hello-1 Exited 
 Container dlearn-hello-report-1 Starting 
```

A few seconds later, `docker compose ps -a` shows all three. The two jobs have ended with code 0:

```
NAME                    IMAGE                 COMMAND                  SERVICE   CREATED         STATUS                     PORTS
dlearn-hello-hello-1    alpine:3.25.1         "wget -q -O /dev/nul…"   hello     9 seconds ago   Exited (0) 2 seconds ago   
dlearn-hello-report-1   alpine:3.25.1         "echo web answered"      report    9 seconds ago   Exited (0) 2 seconds ago   
dlearn-hello-web-1      nginx:1.30.9-alpine   "/docker-entrypoint.…"   web       9 seconds ago   Up 8 seconds (healthy)     80/tcp
```

To watch `web` change state, remove the example and start only `web`. Then run `ps` at once, and again about 8 seconds later:

```bash
docker compose down
docker compose up -d web
docker compose ps
```

```
NAME                 IMAGE                 COMMAND                  SERVICE   CREATED                  STATUS                                     PORTS
dlearn-hello-web-1   nginx:1.30.9-alpine   "/docker-entrypoint.…"   web       Less than a second ago   Up Less than a second (health: starting)   80/tcp
```

```
NAME                 IMAGE                 COMMAND                  SERVICE   CREATED         STATUS                   PORTS
dlearn-hello-web-1   nginx:1.30.9-alpine   "/docker-entrypoint.…"   web       8 seconds ago   Up 7 seconds (healthy)   80/tcp
```

Times differ on every computer.

To see what the checks returned:

```bash
docker inspect --format '{{json .State.Health}}' dlearn-hello-web-1
```

`docker compose down` removes the example.

## Unhealthy does not mean restarted

A healthcheck only reports. Docker does not restart an unhealthy container. `restart: unless-stopped` acts when the main process ends, not when a check fails. With a wrong URL in the test above and that restart setting, the container shows `Up 20 seconds (unhealthy)` after 20 seconds, with 0 restarts.

A service that waits for it does not start:

```
dependency failed to start: container dlearn-hello-web-1 is unhealthy
```

## Common mistakes

- Using `depends_on: [db]` and expecting it to wait until the database is ready.
- Using `service_healthy` when the other service has no healthcheck.
- Putting the condition under the wrong service name. It goes under the service you wait **for**, inside the service that waits.
- Calling `pg_isready` without `-h 127.0.0.1`.
- Reading `docker compose ps` without `-a` and missing a job that has ended.

Press `n` and do the exercise.
