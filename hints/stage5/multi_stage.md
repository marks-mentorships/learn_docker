## Hint 1

You need a second `FROM` line. Everything above it is the build stage and does not ship.

## Hint 2

Name the first stage: `FROM python:3.13.18-slim-bookworm AS build`. After the second `FROM`, set `WORKDIR` again, because a new stage starts without your files.

## Hint 3

The copy line in the last stage is `COPY --from=build /app/summary.csv .` and `CMD` goes after it.
