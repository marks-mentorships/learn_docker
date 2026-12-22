# Small images and multi-stage builds

Tuan's server downloads An's image at every release. A big image makes that slow.

## Why size matters

- Every laptop and every server downloads the image.
- More programs in an image mean more security updates.

## Choose a base

The same Python comes on different bases:

| Tag ends with | What it is | When to use it |
|---|---|---|
| nothing, such as `python:3.13.18` | Debian with compilers and many tools. Much bigger. | You need to compile and do not care about size. |
| `-slim-bookworm` | Debian 12 without the build tools. About 200 MB on disk here. | Start here. |
| `-alpine` | Alpine Linux. Small, with another C library (musl). | Only when you know your packages work on it. |

Some Python packages have no ready-made **wheel** (a prebuilt package) for Alpine. `pip` must then compile them, which is slow and can fail. For data work, start with slim. This course does not download the other two Python images.

## A deleted file can still ship

An makes a 20 MB file in three ways, on `alpine:3.25.1`. `dd` writes a file of zeros here.

Keep it:

```dockerfile
FROM alpine:3.25.1
RUN dd if=/dev/zero of=/big.bin bs=1M count=20
```

Delete it in a second `RUN`:

```dockerfile
FROM alpine:3.25.1
RUN dd if=/dev/zero of=/big.bin bs=1M count=20
RUN rm /big.bin
```

Make and delete it in one `RUN`:

```dockerfile
FROM alpine:3.25.1
RUN dd if=/dev/zero of=/big.bin bs=1M count=20 && rm /big.bin
```

`docker history` shows the layers on top of the base:

```text
keep it:         RUN /bin/sh -c dd if=/dev/zero of=/big.bin b…   21MB

two RUN lines:   RUN /bin/sh -c rm /big.bin # buildkit           0B
                 RUN /bin/sh -c dd if=/dev/zero of=/big.bin b…   21MB

one RUN line:    RUN /bin/sh -c dd if=/dev/zero of=/big.bin b…   0B
```

The second `rm` hides the file, but the layer below still holds all 21 MB. Only the one-line version does not ship it. Sizes can differ a little on your computer.

## Multi-stage builds

A **multi-stage build** has several `FROM` lines. Each one starts a new **stage** with an empty start: only the files of its base.

```dockerfile
FROM alpine:3.25.1 AS build
WORKDIR /work
RUN dd if=/dev/zero of=big.bin bs=1M count=20
RUN wc -c big.bin > size.txt

FROM alpine:3.25.1
WORKDIR /app
COPY --from=build /work/size.txt .
CMD ["cat", "size.txt"]
```

- `AS build` gives the first stage a name.
- `COPY --from=build /work/size.txt .` takes one file out of that stage. Use the full path.
- Only the last stage becomes your image. The other stages are not shipped.
- `WORKDIR` from the first stage does not carry over. Set it again.

```bash
docker build -t dlearn-size .
docker run --rm dlearn-size
docker run --rm dlearn-size ls -A /app
```

```text
20971520 big.bin
size.txt
```

The first line is the output of the container. The second shows that `/app` holds one file. `big.bin` is not in the image.

To run `ls` in an image that has an `ENTRYPOINT`, replace it: `docker run --rm --entrypoint ls IMAGE -lh /app`. This also works on an image without one. `-lh` shows file sizes.

![A greyed build stage holds raw.csv, two scripts and summary.csv. An arrow carries only summary.csv into the final stage, which is the image.](../../images/stage5/smaller_images/01_two_stages.png)

Data people use this to compile a package, to keep a small extract of a big download, or to build a dbt docs site and serve it with nginx.

## Common mistakes

- **Deleting a big file in a later `RUN`.** The image stays big.
- **Forgetting `--from=build`.** `COPY` then reads from your folder, not from the first stage.
- **Putting `CMD` in the build stage.** The final stage does not get it. Put it in the last stage.
- **Running a program in the final stage that only the build stage has.** Each stage has its own files.

Press `n` and do the exercise.
