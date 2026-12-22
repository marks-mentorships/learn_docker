# Variables and .env files

A password written in `compose.yaml` goes to Git with the file. Compose can take the value from somewhere else.

## Variables in compose.yaml

Compose replaces `${NAME}` in the file with a value before it does anything else.

| Form | When `NAME` has no value |
|---|---|
| `${NAME}` | empty text, and a warning |
| `${NAME:-18088}` | uses the default, `18088` |
| `${NAME:?some message}` | stops and shows your message |

`:-` and `:?` treat an empty value like a missing one.

## Where the value comes from

Compose looks in your **shell** first, then in a file called `.env` next to `compose.yaml`. After that comes the default.

![Three boxes in a row: your shell, then the .env file, then the default. The first one that has a value fills in compose.yaml. A separate arrow goes from environment in compose.yaml into the container.](../../images/stage6/env_files/01_where_values_come_from.png)

Try it in a new folder of its own, not in an exercise folder. The commands below write `compose.yaml` and `.env`, and would overwrite the files there.

```bash
mkdir ~/env-demo
cd ~/env-demo
```

Save this as `compose.yaml` in it:

```yaml
name: dlearn-var

services:
  web:
    image: nginx:1.30.9-alpine
    ports:
      - "127.0.0.1:${WEB_PORT:-18088}:80"
```

With no `.env` and nothing in the shell, `docker compose config` prints this under `web` (cut to the port):

```yaml
    ports:
      - mode: ingress
        host_ip: 127.0.0.1
        target: 80
        published: "18088"
        protocol: tcp
```

`published` is the port on your computer. Now make `.env`:

```bash
echo WEB_PORT=18089 > .env
docker compose config | grep published
```

```
        published: "18089"
```

Keep `.env` and set the variable in the shell, for this one command:

```bash
WEB_PORT=18090 docker compose config | grep published
```

```
        published: "18090"
```

The shell wins.

## .env does not reach the container

This is the point most people mix up. `.env` fills in `compose.yaml`. It does **not** give the container any variable.

Add a line to `.env`, start the stack, and look for it inside:

```bash
echo API_KEY=abc123 >> .env
docker compose up -d
docker compose exec web env | grep API_KEY
```

Nothing is printed. `exec web env` lists the variables inside the running `web` container. Now ask for the variable in the service:

```yaml
    environment:
      API_KEY: ${API_KEY:?add it to .env}
```

```bash
docker compose up -d
docker compose exec web env | grep API_KEY
```

```
API_KEY=abc123
```

Another way is `env_file: app.env` in the service. It puts **every** line of that file into the container.

## A missing value

Move `.env` out of the way and Compose stops:

```bash
mv .env .env.off
docker compose config
```

```
error while interpolating services.web.environment.API_KEY: required variable API_KEY is missing a value: add it to .env
```

*Interpolating* means replacing the `${...}` parts. Every `docker compose` command reads the file, so `down` stops with this error too. Put the file back:

```bash
mv .env.off .env
```

A plain `${NOTE}` with no value does not stop. It warns and goes on with empty text:

```
level=warning msg="The \"NOTE\" variable is not set. Defaulting to a blank string."
```

## What goes to Git

- Commit `env.example` with harmless values. It tells others which variables to set.
- Put `.env` in `.gitignore`. It holds the real values.

`docker compose config` shows the file after all replacements. Use it before you guess. It also prints passwords, so do not paste its output into a chat or an issue.

## Clean up

```bash
docker compose down
```

## Common mistakes

- Expecting a line in `.env` to show up inside the container.
- A plain `${NAME}` for a password, so a missing value becomes empty text.
- An old value left in your shell that wins over `.env`.
- Committing `.env`.

Press `n` and do the exercise.
