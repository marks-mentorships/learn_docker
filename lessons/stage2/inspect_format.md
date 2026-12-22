# docker inspect and --format

Docker stores many facts about each container: its state, its settings, its network. `docker inspect` shows all of them. `--format` picks out one.

![A tree of the docker inspect output. The top splits into State, Config and HostConfig. A highlighted path goes from the top through HostConfig to Memory, and is written below as .HostConfig.Memory.](../../images/stage2/inspect_format/01_path_to_memory.png)

## Everything, as JSON

Start a web server with a memory limit:

```bash
docker run -d --name dlearn-web --memory 256m nginx:1.30.9-alpine
docker inspect dlearn-web
```

The answer is long **JSON**: names and values, grouped in blocks inside `{ }`. A few lines of it:

```text
"State": {
    "Status": "running",
    "Running": true,
```

The blocks you will use most:

| Block | What it holds |
|---|---|
| `Config` | what the image and you asked for: image name, command, variables |
| `HostConfig` | how your computer runs it: limits, published ports |
| `State` | what happened: running or not, exit code |
| `NetworkSettings` | ports and networks |
| `Mounts` | storage connected to the container |

To scroll and search the output, use `docker inspect dlearn-web | less`. Type `/`, then a word, then Enter. Press `q` to leave.

## One value with `--format`

Write the path to the value, with a dot before each name, inside `{{ }}`:

```bash
docker inspect --format '{{.State.Status}}' dlearn-web
docker inspect --format '{{.Config.Image}}' dlearn-web
docker inspect --format '{{.HostConfig.LogConfig.Type}}' dlearn-web
```

```text
running
nginx:1.30.9-alpine
json-file
```

- The first dot means "start at the top".
- A block inside a block adds one more name, as in the third line.
- Names are **case-sensitive**. `.State.status` fails with `map has no entry for key "status"`.
- Single quotes keep your shell away from the braces.

You can put your own text around the braces. `'state={{.State.Status}}'` prints `state=running`.

`json` prints a whole part as JSON. It is useful for lists:

```bash
docker inspect --format '{{json .Config.Env}}' dlearn-web
```

```text
["PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin","NGINX_VERSION=1.30.9","PKG_RELEASE=1","DYNPKG_RELEASE=1","NJS_VERSION=1.0.2","NJS_RELEASE=1","ACME_VERSION=0.4.2"]
```

Memory is shown in **bytes**:

```bash
docker inspect --format '{{.HostConfig.Memory}}' dlearn-web
```

```text
268435456
```

That is 256 times 1024 times 1024. A `0` means no limit.

## Copy files in and out

`docker cp` copies a file between your computer and a container. The container side is written `NAME:/path`. The source comes first, then the target.

```bash
docker cp dlearn-web:/etc/nginx/nginx.conf ./nginx.conf
echo 'hello from An' > hello.html
docker cp ./hello.html dlearn-web:/usr/share/nginx/html/hello.html
```

In a terminal, each copy prints a line that starts with `Successfully copied`.

`docker cp` works on stopped containers too. `docker exec` does not.

```bash
docker stop dlearn-web
docker cp dlearn-web:/usr/share/nginx/html/index.html .
head -4 index.html
```

```text
<!DOCTYPE html>
<html>
<head>
<title>Welcome to nginx!</title>
```

The files stay in a stopped container until you remove it with `docker rm`.

## Worked example

You want to know if the server is still running. In the full JSON you find `"Status"` under `"State"`. So the path is `.State.Status`:

```bash
docker inspect --format '{{.State.Status}}' dlearn-web
```

```text
exited
```

Clean up:

```bash
docker rm -f dlearn-web
rm nginx.conf hello.html index.html
```

## Common mistakes

- Leaving out the first dot: `{{State.Status}}`.
- Wrong capitals: `.state.status` instead of `.State.Status`.
- Double quotes inside double quotes. Put the template in single quotes.
- Removing a stopped container before you copy your file out.
- Swapping source and target in `docker cp`.

Press `n` and do the exercise.
