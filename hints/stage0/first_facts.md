## Hint 1

Run the four commands one at a time. The first asks the server. The others print a file, or a version, from inside a container.

## Hint 2

In the `/etc/os-release` output, find the line that starts with `ID=`. Do not use `VERSION_ID=`. Write what is after the `=`.

## Hint 3

`docker run --rm alpine:3.25.1 grep ^ID= /etc/os-release` prints `ID=alpine`, so `alpine_image_distro=alpine`. Do the same with the python image. The server answer is one word, and it is not macOS or Windows.
