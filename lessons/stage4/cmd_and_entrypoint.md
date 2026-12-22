# CMD and ENTRYPOINT

Linh wants to ask An's report about one city at a time, without typing the whole Python command. Two instructions decide what a container runs.

## CMD is the default command

`CMD` is what a container runs when you give no words after the image name. If you give words, they **replace all of** `CMD`.

```dockerfile
FROM alpine:3.25.1
CMD ["echo", "city:", "Hanoi"]
```

`docker run --rm IMAGE` prints `city: Hanoi`. `docker run --rm IMAGE Hue` does not print `city: Hue`. Docker tries to run a program named `Hue`:

```
... exec: "Hue": executable file not found in $PATH
```

## ENTRYPOINT is the fixed part

`ENTRYPOINT` is the part that always runs. Words after the image name are **added** to it.

With both, `ENTRYPOINT` holds the program and `CMD` holds the default arguments. Words after the image name replace `CMD`, so they replace only the defaults.

![A table. Only CMD: no words runs echo city: Hanoi, the word Hue replaces the command and fails. Only ENTRYPOINT: echo city:, or echo city: Hue. Both: echo city: Hanoi by default, echo city: Hue with the word Hue.](../../images/stage4/cmd_and_entrypoint/01_three_cases.png)

## A worked example

In an empty folder, write this `Dockerfile`:

```dockerfile
FROM alpine:3.25.1
ENTRYPOINT ["echo", "city:"]
CMD ["Hanoi"]
```

```bash
docker build -t dlearn-word .
docker run --rm dlearn-word
docker run --rm dlearn-word Hue
```

```
city: Hanoi
city: Hue
```

- The first run adds `CMD` to `ENTRYPOINT`: `echo city: Hanoi`.
- In the second run, `Hue` takes the place of `CMD`: `echo city: Hue`.

Your words can be options too. Everything after the image name goes to the program. Quote a value that has a space, such as `"Hoi An"`, so that it stays one word.

## List form and plain form

You can write both instructions in two ways:

| Form | Example | How it runs |
|---|---|---|
| list form | `ENTRYPOINT ["echo", "city:"]` | runs `echo` directly |
| plain form | `ENTRYPOINT echo city:` | runs it through `/bin/sh -c` |

With a plain-form `ENTRYPOINT`, words after the image name are lost. The same image built that way prints only `city:`, with or without `Hue`. The build warns you:

```
- JSONArgsRecommended: JSON arguments recommended for ENTRYPOINT to prevent unintended behavior related to OS signals (line 2)
```

Use the list form, with double quotes.

## Open a shell inside the image

To look inside an image that has only a `CMD`, give `sh` as the command:

```bash
docker run --rm -it IMAGE sh
```

With an `ENTRYPOINT`, `sh` would only be added to it. `dlearn-word` shows this:

```bash
docker run --rm dlearn-word sh
```

```
city: sh
```

Replace the entrypoint for this one run with `--entrypoint`. It goes before the image name:

```bash
docker run --rm -it --entrypoint sh dlearn-word
```

```
/ # exit
```

- `-it` gives you an interactive terminal.
- `--entrypoint sh` runs `sh` in place of the image's `ENTRYPOINT`.
- `exit` leaves the shell.

## In real images

The postgres image uses both. You can read them without starting it:

```bash
docker image inspect postgres:17.12-alpine --format '{{json .Config.Entrypoint}} {{json .Config.Cmd}}'
```

```
["docker-entrypoint.sh"] ["postgres"]
```

The `ENTRYPOINT` script prepares the database. Then it runs what `CMD` says: `postgres`, the database server.

## Common mistakes

- Expecting words after the image name to be added to `CMD`. They replace it.
- Writing the plain form of `ENTRYPOINT`, then wondering why arguments do nothing.
- Putting the default arguments in `ENTRYPOINT`. Your words are then added after them, not in their place.
- Writing `--entrypoint sh` after the image name. There it is just more words for the program.
- Changing the Dockerfile and not building again.

Press `n` and do the exercise.
