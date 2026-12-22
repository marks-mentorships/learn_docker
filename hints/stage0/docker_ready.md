## Hint 1

Two different docker commands are missing. One downloads an image and starts nothing. The other makes a container from an image and starts it.

## Hint 2

The download command is `docker pull IMAGE`. Then look at the last line: you have a name for the container and an image. Which command takes both?

## Hint 3

The loop line is `docker pull "$image"`. The last line is `docker run --name dlearn-hello hello-world`.
