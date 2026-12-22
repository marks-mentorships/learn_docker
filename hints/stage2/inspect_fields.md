## Hint 1

Search the output of `docker inspect dlearn-api` for `unless-stopped`, `134217728` and `/srv/api`. Then read upwards to see which block each one is in.

## Hint 2

The first two are under `HostConfig`. The third is under `Config`. A path starts with a dot: `.HostConfig.Something`.

## Hint 3

The restart policy is an object with a name: `.HostConfig.RestartPolicy.Name`. Memory is directly under `.HostConfig`. The folder is called `WorkingDir`.
