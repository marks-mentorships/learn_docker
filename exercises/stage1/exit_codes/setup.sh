# Starts the four containers of this exercise. Given: do not edit.
docker rm -f dlearn-exit-ok dlearn-exit-error dlearn-exit-killed dlearn-exit-notfound >/dev/null 2>&1
docker run -d --name dlearn-exit-ok alpine:3.25.1 echo done >/dev/null
docker run -d --name dlearn-exit-error python:3.13.18-slim-bookworm python missing.py >/dev/null
docker run -d --name dlearn-exit-killed alpine:3.25.1 sleep 600 >/dev/null
docker kill dlearn-exit-killed >/dev/null
docker run -d --name dlearn-exit-notfound alpine:3.25.1 lodad >/dev/null 2>&1
docker wait dlearn-exit-ok dlearn-exit-error dlearn-exit-killed >/dev/null
echo "Four containers are ready. Look: docker ps -a --filter name=dlearn-exit"
