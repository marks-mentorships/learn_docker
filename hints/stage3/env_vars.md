## Hint 1

One flag sets one variable. Use it three times, before the image name.

## Hint 2

The flag is `-e NAME=value`, with no spaces around the `=`. If you started Postgres before with other values, remove that container and its volume first: `docker rm -f -v dlearn-db`.

## Hint 3

`-e POSTGRES_USER=homestay -e POSTGRES_PASSWORD=learn-docker` and one more for `POSTGRES_DB`. Keep the backslash at the end of the line.
