## Hint 1

First make the network. Then both containers must join it. The host name is the other container's name.

## Hint 2

The first line is `docker network create` and a name. The flag to join is `--network` and the same name.

## Hint 3

`docker network create dlearn-net`, then `--network dlearn-net` in both `docker run` lines, and `-h dlearn-db` for the client.
