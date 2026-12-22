## Hint 1

Inside `load`, `localhost` is the `load` container itself. The database is in another container.

## Hint 2

On a compose network, the host name of a container is its service name. Look at the names under `services:`.

## Hint 3

Change `DB_HOST: localhost` so that the value is the name of the database service.
