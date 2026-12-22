## Hint 1

The loader prints one line per good row and one line that starts with `ERROR`. Do not count on that line being last: error lines can show up before the normal ones. Look at the whole log.

## Hint 2

The `ERROR` line has the booking and, in quotes, the wrong value. The line after it has the number of rows. Search the log with `grep`, with `2>&1` before the pipe. The exit code is not in the log: ask `docker ps -a` or `docker inspect`.

## Hint 3

`docker logs dlearn-loader 2>&1 | grep -A1 ERROR` shows both lines you need. `docker inspect --format '{{.State.ExitCode}}' dlearn-loader` shows the exit code. Write the value without its quotes.
