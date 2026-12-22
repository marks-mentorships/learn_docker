## Hint 1

Compose reads `${NAME}`. Two extra signs after the name give a default or an error message.

## Hint 2

`:-` means "or use this value". `:?` means "or stop with this message". The password must stop, the port has a default.

## Hint 3

`POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:?set it in .env}`. The port line is the old one with `15432` on the left replaced by `${DB_PORT:-15432}`.
