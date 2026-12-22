## Hint 1

Both lines start with `docker exec dlearn-web`. The second needs a shell inside the container, because of the `>`.

## Hint 2

Without `sh -c`, your own shell makes the file on your computer. Put the whole command between single quotes after `sh -c`.

## Hint 3

`docker exec dlearn-web nginx -v` and `docker exec dlearn-web sh -c 'echo ok > PATH'`, where `PATH` is the path from step 3b.
