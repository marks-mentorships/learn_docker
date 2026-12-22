# Run a stack day to day

## Daily commands

Run these in the folder with `compose.yaml`. `SERVICE` is a name under `services:`.

| Command | What it does |
|---|---|
| `docker compose ps -a` | lists the containers, also stopped ones |
| `docker compose logs -f SERVICE` | follows the output. `Ctrl+C` stops following, not the service |
| `docker compose exec SERVICE sh` | opens a shell in the running container |
| `docker compose restart SERVICE` | stops and starts the same container |
| `docker compose stop` | stops the containers and keeps them |
| `docker compose down` | removes the containers and the network |

`docker compose run --rm SERVICE COMMAND` starts a **one-time container** from a service, runs your command and removes it. Use it for a load by hand or a SQL shell.

## What picks up a change?

![A decision tree. Code copied into the image needs up -d --build. Settings in compose.yaml need up -d. Code in a bind mount needs a restart of the service, or nothing.](../../images/stage7/operate_a_stack/01_what_did_you_change.png)

- **Code copied into an image:** `docker compose up -d --build`. The image holds the copy from build time.
- **Settings in `compose.yaml`:** `docker compose up -d`. Compose sees the difference and makes a new container.
- **Code in a bind mount:** the new file is already in the container. A program that reads it for each request shows it at once. A running Python script does not: restart the service.

`restart` never uses a new image or new settings.

## Example: a small room service

Tuan has a Python service that answers with one line of text. Its folder has `web/app.py`, a `web/Dockerfile` that copies `app.py` into the image, and this `compose.yaml`:

```yaml
name: dlearn-rooms

services:
  web:
    build: ./web
    environment:
      CITY: Hanoi
    ports:
      - "127.0.0.1:18089:8000"
```

After `docker compose up -d --build`, the page says:

```
Open rooms in Hanoi: 4
```

Tuan changes the 4 to 7 in `app.py`, then tries each command and reads the page with `curl http://localhost:18089`. Wait a second after each one.

| Command | Page says |
|---|---|
| `docker compose restart web` | `Open rooms in Hanoi: 4` |
| `docker compose up -d` | `Open rooms in Hanoi: 4` |
| `docker compose up -d --build` | `Open rooms in Hanoi: 7` |

Next he changes `CITY: Hanoi` to `CITY: Hoi An` in `compose.yaml`. After `restart` the page still says Hanoi. After `docker compose up -d` it says `Open rooms in Hoi An: 7`.

Last, he adds a bind mount to the service:

```yaml
    volumes:
      - ./web:/app:ro
```

He runs `docker compose up -d` once. From now on, a change in `app.py` needs only `docker compose restart web`.

## `down` and your data

`down` removes containers and the network. **Named volumes stay**, so the database is still there at the next `up`. `down -v` removes the named volumes of the stack too. The data is then gone for good.

This has a side effect. The Postgres image reads `POSTGRES_PASSWORD` only when the data folder is empty. An was running a database with the password `first-word`, ran `down`, changed the file to `second-word` and ran `up -d`. The new password is refused, checked from a one-time container that connects over the network:

```bash
docker compose run --rm -e PGPASSWORD=second-word db psql -h db -U postgres -c 'select 1'
```

```
psql: error: connection to server at "db" (192.168.164.2), port 5432 failed: FATAL:  password authentication failed for user "postgres"
```

The address differs on every computer. The log of `db` says why:

```
PostgreSQL Database directory appears to contain a database; Skipping initialization
```

`first-word` still works. On a practice database you can run `down -v` and start again. On real data, change the password with SQL.

## Common mistakes

- Using `restart` after a change to code in an image or to `compose.yaml`.
- Forgetting `--build`. Plain `up -d` keeps the old image.
- Running `down -v` to "clean up" and losing the database.
- Changing `POSTGRES_PASSWORD` and expecting an old volume to follow.

Press `n` and do the exercise.
