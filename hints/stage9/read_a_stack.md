## Hint 1

`docker compose -f stack.yaml config --services` lists the services that start. The other answers are in `config` or in the file itself.

## Hint 2

The page is served by `web`. Look for `published`. For the job that runs once, look at what `scheduler` waits for, and with which condition.

## Hint 3

The database host is between `@` and `/` in `APP__DATABASE`. `:ro` after the dags folder means read-only. The profile name is in `profiles` under `monitor`.
