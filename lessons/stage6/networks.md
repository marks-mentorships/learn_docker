# Container networks

An's loader must talk to Postgres, and each one runs in its own container. A **network** is what lets containers reach each other.

## Names do not work on the default network

Every container joins a network called `bridge` unless you say otherwise. On it, containers have IP addresses, but they cannot find each other by name.

```bash
docker run -d --name dlearn-a alpine:3.25.1 sleep 600
docker run --rm alpine:3.25.1 ping -c 1 dlearn-a
```

```
ping: bad address 'dlearn-a'
```

`ping` asks "is this machine there?". Here it cannot even turn the name into an address.

```bash
docker rm -f dlearn-a
```

## A network you create

On a network that you create, Docker runs a small name server. A container's name is its host name.

```bash
docker network create dlearn-lab
docker run -d --name dlearn-web --network dlearn-lab -p 127.0.0.1:18088:80 nginx:1.30.9-alpine
docker run --rm --network dlearn-lab alpine:3.25.1 ping -c 1 dlearn-web
```

```
PING dlearn-web (192.168.164.2): 56 data bytes
64 bytes from 192.168.164.2: seq=0 ttl=64 time=0.236 ms

--- dlearn-web ping statistics ---
1 packets transmitted, 1 packets received, 0% packet loss
round-trip min/avg/max = 0.236/0.236/0.236 ms
```

- `docker network create dlearn-lab` makes the network.
- `--network dlearn-lab` puts a container on it. Every container that must talk needs this flag.

Your IP address and times will differ. Use the name, never the address.

![A box for your computer holds a network with two containers, dlearn-client and dlearn-db. The client reaches dlearn-db:5432 inside the network. A program on your computer reaches the same database at localhost:15432.](../../images/stage6/networks/01_two_ways_in.png)

## localhost is the container itself

Inside a container, `localhost` means that container. It is not your computer, and it is not the container next to it.

```bash
docker run --rm --network dlearn-lab alpine:3.25.1 wget -qO- http://localhost
```

```
wget: can't connect to remote host: Connection refused
```

`wget -qO-` fetches a page and prints it. No web server runs in this alpine container, so nothing answers.

## Use the container's port

The web server has two addresses:

| Who asks | Address |
|---|---|
| Your computer (browser, `curl`) | `http://localhost:18088` |
| A container on `dlearn-lab` | `http://dlearn-web` (port 80) |

Between containers, use the port the program listens on **inside** its container. The published port exists only on your computer, so containers need no `-p` to talk to each other.

```bash
docker run --rm --network dlearn-lab alpine:3.25.1 wget -qO- http://dlearn-web:18088
```

```
wget: can't connect to remote host (192.168.164.2): Connection refused
```

The same rule holds for Postgres: containers use 5432, even if you published it as 15432.

A database client takes the host name with `-h`. `pg_isready -h SOME_NAME` asks the Postgres on that host whether it accepts connections. It does not log in.

## From a container to your computer

Sometimes a container must reach a program that runs on your computer. Use the name `host.docker.internal`.

- **Mac:** Docker Desktop and OrbStack know this name already.
- **WSL:** Docker Desktop knows it too. With Docker Engine installed inside Ubuntu, add `--add-host host.docker.internal:host-gateway` to `docker run`. There, a program that listens only on `127.0.0.1` still cannot be reached.

## Clean up

A network cannot be removed while a running container uses it. Remove the containers first.

```bash
docker rm -f dlearn-web
docker network rm dlearn-lab
```

## Common mistakes

- `localhost` as the database host inside a container. Use the other container's name.
- The published port (15432) between containers. Use 5432.
- `--network` on only one of the two containers.
- Expecting names to work on the default `bridge` network.

Press `n` and do the exercise.
