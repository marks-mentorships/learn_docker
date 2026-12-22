# Disk space and safe cleanup

An's laptop says the disk is almost full. Docker keeps a lot, and some of it belongs to other projects. This page shows how to remove what is yours and nothing else.

## See what Docker keeps

```
$ docker system df
TYPE            TOTAL     ACTIVE    SIZE      RECLAIMABLE
Images          6         3         1.9GB     820MB (43%)
Containers      5         1         48MB      48MB (100%)
Local Volumes   3         1         210MB     140MB (66%)
Build Cache     24        0         1.1GB     1.1GB
```

These are example totals. Yours differ.

- `TOTAL` counts the objects. `ACTIVE` counts those in use.
- `RECLAIMABLE` is the space you could get back. For volumes, getting it back means deleting data.
- The totals cover every project on your computer.

## What piles up

- **Stopped containers.** Each keeps its layer and its logs until you remove it.
- **Old images with no name.** You build the same tag again, and the old image loses its name. An image with no name is called **dangling** and shows as `<none>`. `docker images --filter dangling=true` lists them. Some setups, like the one used to test this page, remove the old image at once.
- **Build cache.** Saved build steps that make the next build fast.
- **Volumes nobody uses.** They stay after their containers are gone.

![A disk with four shelves: images, containers, volumes and build cache. The volumes shelf has a lock and the words your data. Each shelf shows a command that removes one thing and a prune command that removes all unused things.](../../images/stage9/disk_and_prune/01_four_shelves.png)

## Remove by name first

| You want to remove | Command |
|---|---|
| a container | `docker rm NAME` |
| an image | `docker rmi NAME:TAG` |
| a volume, with its data | `docker volume rm NAME` |
| a whole stack | `docker compose down` |

A name removes exactly one thing that you chose.

## Prune takes from every project

A `prune` command removes everything of one kind that is not in use, **in every project on this computer**. It does not know which project you are working on.

- `docker container prune` takes all stopped containers.
- `docker system prune -a` takes stopped containers, unused networks, build cache and every image without a container.
- `docker volume prune` takes unused volumes that have no name of their own. With `-a` it also takes named volumes, and that is data.

Do not run these on a shared computer to fix your own mess.

## Look first, with the same filter

A **label** is a `key=value` note on an object. You add it with `--label key=value`, or with `LABEL` in a Dockerfile. A filter can select by label.

Here two containers belong to the finance team and one to the ops team. List before you delete:

```
$ docker ps -a --filter label=dlearn.team=finance --format '{{.Names}}'
dlearn-report-2
dlearn-report-1
```

The list is what you expect, so use the same filter inside `docker rm`. The `-q` flag prints only ids:

```
$ docker rm $(docker ps -aq --filter label=dlearn.team=finance)
```

It prints the id of each removed container. A filter with only the key, `label=dlearn.team`, matches every value:

```
$ docker ps -a --filter label=dlearn.team --format '{{.Names}}'
dlearn-ops-1
dlearn-report-2
dlearn-report-1
```

## A whole stack

`docker compose ls` lists the running projects. Add `-a` to see stopped ones too. The flag `-p PROJECT` picks one, so you can run it from any folder.

```
$ docker compose -p dlearn-demo down
 Container dlearn-demo-db-1 Stopping
 Container dlearn-demo-db-1 Stopped
 Container dlearn-demo-db-1 Removing
 Container dlearn-demo-db-1 Removed
 Network dlearn-demo_default Removing
 Network dlearn-demo_default Removed
$ docker volume ls --filter name=dlearn-demo
DRIVER    VOLUME NAME
local     dlearn-demo_pgdata
```

`down` removed the container and the network. The named volume stayed. An also removes an image she no longer needs:

```
$ docker rmi dlearn-report:1
Untagged: dlearn-report:1
Deleted: sha256:91785c617ed386771a77b6722bb52c51bb63454113cedae0660bb2c06208f7c3
$ docker system df
TYPE            TOTAL     ACTIVE    SIZE      RECLAIMABLE
Images          5         3         1.9GB     815MB (42%)
Containers      2         0         19MB      19MB (100%)
Local Volumes   3         0         210MB     210MB (100%)
Build Cache     24        0         1.1GB     1.1GB
```

Again these are example totals, and your image id differs. Compare with the first table. There is one image fewer. Three containers are gone: the two finance ones, and the one from the stack. The volume count is still 3, because `down` keeps data. The small image shares its base with others, so it frees little.

`down -v` removes the volumes too:

```
$ docker compose -p dlearn-demo down -v
 Volume dlearn-demo_pgdata Removing
 Volume dlearn-demo_pgdata Removed
```

## Build cache and this course

`docker builder prune` clears the build cache. You lose no data. The next build is slower, in this project and in the others.

To remove everything this course made, and keep your progress:

```
docker-learn cleanup
```

It removes the containers, networks, volumes and images whose names start with `dlearn-`. The downloaded base images stay.

## Common mistakes

- Running a `prune` to free space, and losing another project's stopped containers or data.
- Adding `-v` to `down` out of habit. The database is gone.
- Filtering on the label key when you meant one value.
- Running `docker rm $(...)` before you looked at what the inner command lists.

Press `n` and do the exercise.
