## Hint 1

Two containers may both use port 80 inside, because each has its own network. Your computer has only one port 18088.

## Hint 2

In `127.0.0.1:18088:80`, the number in the middle is the port on your computer. Change it for `docs`.

## Hint 3

The line for `docs` becomes `- "127.0.0.1:18089:80"`.
