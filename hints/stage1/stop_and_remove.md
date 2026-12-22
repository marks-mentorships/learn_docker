## Hint 1

Three commands, one per container. Two of them have the words from the title. The third starts the container that is not running.

## Hint 2

`docker run` would make a new container. To run an existing one again, use `docker start`. A running container cannot be removed without `-f`.

## Hint 3

`docker stop dlearn-keep`, then `docker rm -f dlearn-old`, then `docker start` with the third name.
