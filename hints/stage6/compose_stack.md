## Hint 1

`load` stands at the same level as `db`. Its host for the database is not an address, it is the name of the other service.

## Hint 2

`build: ./load` takes the place of `image`. For the volume you need two places: a list under `db`, and a `volumes:` block at the left edge of the file.

## Hint 3

In db: `volumes:` with the item `- pgdata:/var/lib/postgresql/data`. At the bottom: `volumes:` and under it `pgdata:` with nothing after it. In load: `DB_HOST: db`.
