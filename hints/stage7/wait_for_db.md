## Hint 1

`depends_on` has a longer form. In place of a list, it takes the service name as a key with settings under it.

## Hint 2

Under `depends_on:` write `db:` without a dash. Under that, the key `condition`.

## Hint 3

The condition you need is `service_healthy`.
