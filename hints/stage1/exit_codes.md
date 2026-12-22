## Hint 1

One `docker inspect` command per container. Only the name at the end changes. `docker ps -a` also shows the codes, except for one container.

## Hint 2

`dlearn-exit-notfound` never started, so its status is Created and `docker ps -a` shows no code. `docker inspect` still has it.

## Hint 3

Run `for c in ok error killed notfound; do docker inspect --format "$c={{.State.ExitCode}}" dlearn-exit-$c; done` and copy the four lines.
