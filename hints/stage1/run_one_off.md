## Hint 1

The order is always: `docker run`, flags, image, command. The flag you need is short for "remove".

## Hint 2

Use `--rm` and `--name dlearn-once` before the image. Put `python --version` after the image.

## Hint 3

`docker run --rm --name dlearn-once IMAGE python --version`, with the image name from step 1.
