# Docker Compose

A `docker run` line grows fast, and you must type it again each time. **Docker Compose** reads a file, `compose.yaml`, that says which containers to run. You keep that file in Git.

## From flags to keys

Here is a web server with one port and one folder from your computer, mounted read-only. Make a new folder `docker-demo` outside the exercise folders, and in it `site/index.html` with the text `<h1>Homestay</h1>`.

```bash
docker run -d --name dlearn-web -p 127.0.0.1:18088:80 \
  -v "$PWD/site:/usr/share/nginx/html:ro" nginx:1.30.9-alpine
```

Remove it with `docker rm -f dlearn-web`. The same thing as `compose.yaml`:

```yaml
name: dlearn-site

services:
  web:
    image: nginx:1.30.9-alpine
    ports:
      - "127.0.0.1:18088:80"
    volumes:
      - ./site:/usr/share/nginx/html:ro
```

![On the left, the parts of a docker run command, numbered 1 to 4: name, port, folder and image. On the right, compose.yaml with the same numbers next to the service name, ports, volumes and image.](../../images/stage6/compose_basics/01_flags_to_keys.png)

A **service** is one entry under `services:`. A **stack** is all of them together.

| `docker run` | `compose.yaml` |
|---|---|
| `--name` | the service name |
| image | `image:` |
| `docker build` | `build:` |
| `-p` | `ports:` |
| `-v` | `volumes:` |
| `-e NAME=value` | `environment:`, then `NAME: value` |

A service that needs variables gets an `environment:` block, at the same indent as `image:`:

```yaml
services:
  web:
    image: nginx:1.30.9-alpine
    environment:
      NOTE: hello
```

## YAML rules

- Indent with spaces, never tabs. Use two spaces per level.
- A list item starts with a dash and a space.
- Put quotes around port lines.

`docker compose config` reads the file and prints what Compose understood. A tab gives `found character that cannot start any token`. A service with nothing under it gives `services.db must be a mapping`.

## Run the stack

Run these in the folder that holds `compose.yaml`. Elsewhere you get `no configuration file provided: not found`.

```bash
docker compose up -d
docker compose ps
```

```
NAME                IMAGE                 COMMAND                  SERVICE   CREATED         STATUS         PORTS
dlearn-site-web-1   nginx:1.30.9-alpine   "/docker-entrypoint.…"   web       7 seconds ago   Up 2 seconds   127.0.0.1:18088->80/tcp
```

- `up -d` creates and starts everything in the background.
- `ps` lists the running containers of this stack. `ps -a` also lists stopped ones.
- `docker compose logs web` shows the output of one service.
- `down` removes the containers and the network.

## Names and the network

`name:` sets the **project** name. Compose puts it in front of what it makes: the container `dlearn-site-web-1`, the network `dlearn-site_default`.

Each project gets its own network, so you do not create one. The service name is the host name: another service in this file would reach the web server at `http://web`.

## More than one service

A second service goes at the same indent as the first. With `build:`, Compose builds the image from a folder that holds a `Dockerfile`.

```yaml
services:
  web:
    image: nginx:1.30.9-alpine

  report:
    build: ./job
```

Start it with `docker compose up -d --build`. Without `--build`, Compose reuses the image it built before, even if your code changed.

Compose starts a service, but it does not wait until the program inside is ready. A job that needs a database must try again until it answers. Stage 7 fixes this properly.

## Named volumes

A named volume appears **twice**: where the service mounts it, and under `volumes:` at the left edge. In this example, `command:` replaces the default command of the image.

```yaml
services:
  box:
    image: alpine:3.25.1
    command: sleep 600
    volumes:
      - notes:/notes

volumes:
  notes:
```

If you forget the second part, you get `service "box" refers to undefined volume notes`. In a project named `dlearn-demo`, the volume is called `dlearn-demo_notes`.

`docker compose down` keeps named volumes. `docker compose down -v` deletes them, **with all their data**.

## Old files

Older files start with `version:`. Compose ignores it and warns: ``the attribute `version` is obsolete``. Delete the line.

## Common mistakes

- Tabs, or keys at the wrong indent.
- A volume mounted in a service but not declared at the bottom.
- `down -v` when you wanted to keep the data.
- Editing code and running `up` without `--build`.

Press `n` and do the exercise.
