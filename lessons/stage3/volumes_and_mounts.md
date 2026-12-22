# Volumes and bind mounts

An loads bookings into a database, removes the container, and the bookings are gone. This page shows where to keep files so that they stay.

## What disappears

A container writes its changes into a thin layer of its own. `docker rm` removes that layer. Write a file in one container, then look for it in a new one:

```
$ docker run --rm alpine:3.25.1 sh -c 'echo hi > /x; ls /x'
/x
$ docker run --rm alpine:3.25.1 ls /x
ls: /x: No such file or directory
```

`--rm` removes each container when it ends, and the file goes with it.

![A container with three storage places. Its own layer is crossed out: removed by docker rm. A bind mount points to a folder on your computer. A named volume sits in a box that Docker manages.](../../images/stage3/volumes_and_mounts/01_three_places.png)

## Bind mount: your folder in the container

A **bind mount** makes a folder of yours appear inside the container. Use it for code and input files. The flag is `-v YOUR_FOLDER:CONTAINER_FOLDER`. A third part, `ro`, makes it read-only. Here `scripts/` holds one file, `hello.py`:

```
$ docker run --rm -v "$PWD/scripts:/work:ro" python:3.13.18-slim-bookworm python /work/hello.py
hello from your folder
$ docker run --rm -v "$PWD/scripts:/work:ro" alpine:3.25.1 touch /work/new.txt
touch: /work/new.txt: Read-only file system
```

- `$PWD` is the folder you are in. The quotes keep a path with spaces in one piece.
- `/work` is where the folder appears in the container.
- `ro` means the container can read but not change.

## Named volume: storage that Docker manages

A **named volume** is storage that Docker keeps for you, under a name you choose. Use it for database files. It stays when the container goes.

```
$ docker volume create dlearn-notes
dlearn-notes
$ docker run --rm -v dlearn-notes:/notes alpine:3.25.1 sh -c 'echo call Linh > /notes/a.txt'
$ docker run --rm -v dlearn-notes:/notes alpine:3.25.1 cat /notes/a.txt
call Linh
$ docker volume rm dlearn-notes
dlearn-notes
```

Two containers, one volume. The second reads what the first wrote. `docker volume rm` deletes the volume and its data.

You can skip `docker volume create`: `docker run` makes a missing volume by itself. Some images also make an **unnamed volume**, with a long random name, when you give none. `docker rm -v` removes a container and its unnamed volumes. A named volume stays.

## The left side decides

- A path, such as `/Users/an/data` or `./data`, is a bind mount.
- A plain name, such as `data`, is a named volume. It does not show your folder `data`.

A typo in a path is easy to miss. With `-v`, Docker creates the missing folder, empty, and carries on. The longer flag `--mount` stops with an error instead:

```
$ docker run --rm --mount type=bind,source="$PWD/scrpts",target=/work alpine:3.25.1 ls /work
docker: Error response from daemon: invalid mount config for type "bind": bind source path does not exist: /Users/an/scrpts
```

On WSL the path starts with `/home/an`.

## Postgres and its folder

Postgres 17, the version in this course, keeps its data in `/var/lib/postgresql/data`. Images from version 18 on expect the volume at `/var/lib/postgresql`. When you change the major version, read the image's page first.

If you give no volume, the postgres image makes an unnamed one. A new container gets a new one, so it does not see the old data. To keep the data, give the volume a name.

## Who owns the files

Many images run as **root**, the administrator user:

```
$ docker run --rm alpine:3.25.1 id
uid=0(root) gid=0(root) groups=0(root),0(root),1(bin),2(daemon),3(sys),4(adm),6(disk),10(wheel),11(floppy),20(dialout),26(tape),27(video)
```

**WSL:** a file that root writes into a bind mount belongs to root. You cannot edit it without `sudo`. Linux does the same.

**Mac:** Docker Desktop and OrbStack give the file to you, so you do not see the problem. A script you share must still work on Linux.

The fix is `--user`, with your user number and your group number:

```
$ docker run --rm --user "$(id -u):$(id -g)" alpine:3.25.1 id
uid=501 gid=20(dialout) groups=20(dialout)
```

`id -u` and `id -g` print your numbers. Yours may differ. The name after `gid` comes from the image, so ignore it. Airflow's `AIRFLOW_UID` setting solves the same problem.

## Common mistakes

- Writing `-v data:/data` and expecting your folder `data`. Write `"$PWD/data:/data"`.
- Forgetting the quotes around a path with `$PWD`.
- Starting Postgres without a named volume. The next container starts empty.
- Mounting a Postgres 17 volume at the wrong folder. The data then goes elsewhere.
- Typing your user number by hand. It differs on other computers.

Press `n` and do the exercise.
