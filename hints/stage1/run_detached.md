## Hint 1

Without an extra flag, nginx keeps your terminal. One short flag, for "detached", gives it back.

## Hint 2

You need `-d` and `--name`, both before the image. nginx needs no command after the image: the image already has one.

## Hint 3

`docker run -d --name dlearn-web` followed by the image `nginx:1.30.9-alpine`.
