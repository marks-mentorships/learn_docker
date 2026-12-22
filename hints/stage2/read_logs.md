## Hint 1

The interesting lines are the last ones. The loader prints one line per good row, then one line that starts with ERROR.

## Hint 2

The ERROR line has the booking and the wrong value in quotes. The line after it has the number of rows. The exit code is not in the logs: ask `docker ps -a` or `docker inspect`.

## Hint 3

`docker logs --tail 2 dlearn-loader` shows both lines you need. `docker inspect --format '{{.State.ExitCode}}' dlearn-loader` shows the code. Write the value without its quotes.
