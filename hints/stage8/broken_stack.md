## Hint 1

Fix one mistake, start again, read the next error. The four are in: an image name, a healthcheck, a password and a port.

## Hint 2

Which tag did the other exercises use? On which port does Postgres listen inside its container? Compare the password in `load` with the one in `db`. What port does `docker compose logs api` print?

## Hint 3

Use `postgres:17.12-alpine`. Remove `"-p", "15432"` from the healthcheck. Write `learn-docker` with a dash, not an underscore. The right side of the port line for `api` is 8000.
