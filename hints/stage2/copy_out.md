## Hint 1

`docker exec` needs a running container. Another command copies files and does not care about the state.

## Hint 2

`docker cp SOURCE TARGET`. The container side is written `NAME:/path`.

## Hint 3

`docker cp dlearn-report:/out/summary.csv` and then the target `summary.csv`.
