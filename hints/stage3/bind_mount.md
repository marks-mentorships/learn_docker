## Hint 1

The flag is `-v`. It has the same shape as a port: your side, the container's side, and one option at the end.

## Hint 2

Your side is `"$PWD/data"`, the container's side is `/data`, and the option for read-only is `ro`.

## Hint 3

Fill the pattern `-v "YOUR_SIDE:CONTAINER_SIDE:ro"` with the two paths from hint 2, inside one pair of quotes.
