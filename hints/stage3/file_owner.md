## Hint 1

The flag is `--user`. It takes two numbers with a colon between them.

## Hint 2

`$(id -u)` puts the output of `id -u` into the command. Do the same with `id -g`.

## Hint 3

`--user "$(id -u):..."`, and the second half uses `id -g` in the same way.
