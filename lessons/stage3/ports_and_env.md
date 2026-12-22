# Ports and environment variables

An wants to open a web server from her browser and to set up a database with her own password. Both are settings you give `docker run`.

## A container has its own network

nginx listens on port 80 inside its container. A **port** is a numbered door for network connections. That port 80 belongs to the container, not to your computer. So `localhost` on your computer does not lead to it.

## Publish a port

To **publish** a port is to connect a port on your computer to a port in the container. The flag is `-p`. Here a small Python web server listens on port 8000:

```
$ docker run -d --name dlearn-demo -p 127.0.0.1:18089:8000 python:3.13.18-slim-bookworm python -m http.server 8000
```

With `-d`, Docker prints the new container's long id. The examples on this page leave it out.

Read `127.0.0.1:18089:8000` from left to right:

- `127.0.0.1`: the address on your computer that accepts connections
- `18089`: the port on your computer
- `8000`: the port in the container

![A browser on your computer connects to 127.0.0.1:18089. An arrow goes through to port 8000 in the container dlearn-demo. A second container has no published port and its door is closed.](../../images/stage3/ports_and_env/01_published_port.png)

Ask the server for its page. It answers with a list of the container's files. These are the first lines:

```
$ curl -s http://localhost:18089 | head -8
<!DOCTYPE HTML>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Directory listing for /</title>
</head>
<body>
<h1>Directory listing for /</h1>
```

`docker port` shows what is published:

```
$ docker port dlearn-demo
8000/tcp -> 127.0.0.1:18089
```

Only one container at a time can use a port on your computer. A second one fails with a long message that ends like this:

```
Bind for 127.0.0.1:18089 failed: port is already allocated
```

The second container still exists, in the state `Created`. Remove it with `docker rm` before you use its name again.

## Why write 127.0.0.1

`127.0.0.1` is the address that only your own computer can use. Leave it out, as in `-p 18089:8000`, and Docker listens on every network interface:

```
8000/tcp -> 0.0.0.0:18089
8000/tcp -> [::]:18089
```

Other people on the same Wi-Fi may then reach your server, or your database. Use `127.0.0.1` for local work.

## EXPOSE publishes nothing

An image can carry a note called `EXPOSE`. It says which port the program listens on. The nginx image has one for port 80. A container from it, started without `-p`, shows `80/tcp` under PORTS in `docker ps`, with no address in front. `docker port` prints nothing for it. You still need `-p`.

## Environment variables

An **environment variable** is a named value that a program can read. Set one with `-e NAME=value`:

```
$ docker run --rm -e CITY=Hanoi -e NIGHTS=2 alpine:3.25.1 sh -c 'echo $CITY $NIGHTS'
Hanoi 2
```

For many values, write them in a file, one `NAME=value` per line, and pass it with `--env-file`. Here `app.env` holds two lines:

```
CITY=Hoi An
GREETING="hello"
```

```
$ docker run --rm --env-file app.env alpine:3.25.1 env
PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
HOSTNAME=67330611dff9
CITY=Hoi An
GREETING="hello"
HOME=/root
```

The quotes became part of the value. Do not quote values in this file. Your `HOSTNAME` differs.

## The postgres variables

The postgres image reads `POSTGRES_USER`, `POSTGRES_PASSWORD` and `POSTGRES_DB`. It reads them only when its data folder is empty, which means on the first start. If the folder already holds a database, the log says so and the new values are ignored:

```
PostgreSQL Database directory appears to contain a database; Skipping initialization
```

To start again with other values, remove the container and its data: `docker rm -f -v NAME`. The `-v` also removes the unnamed storage that was made for this container. It does not remove a named volume. The next lesson explains volumes.

## These values are not secret

Anyone who can run `docker inspect` can read them:

```
$ docker run -d --name dlearn-env -e CITY=Hanoi nginx:1.30.9-alpine
$ docker inspect --format '{{json .Config.Env}}' dlearn-env
["CITY=Hanoi","PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin","NGINX_VERSION=1.30.9", ...]
```

That is fine for a password on your own computer. It is not fine for a real secret.

## Common mistakes

- Swapping the two ports. Your computer's port comes first.
- Leaving out `127.0.0.1`.
- Writing `-p` or `-e` after the image name. Everything after the image is the command for the container.
- Writing spaces around `=` in `-e NAME=value`.
- Changing `POSTGRES_PASSWORD` and expecting an existing database to change.

Press `n` and do the exercise.
