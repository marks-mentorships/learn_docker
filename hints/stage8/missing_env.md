## Hint 1

Run `docker compose logs db`. The log says what is missing, and it shows how to set it.

## Hint 2

Add one line under `environment`, next to `POSTGRES_USER`. The message also offers `trust`. Do not use that one.

## Hint 3

The line starts with `POSTGRES_PASSWORD:`. Its value is the password from step 3 of the exercise.
