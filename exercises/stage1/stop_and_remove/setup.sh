# Makes the three containers of this exercise. Given: do not edit.
docker rm -f dlearn-keep dlearn-old dlearn-paused >/dev/null 2>&1
docker run -d --name dlearn-keep nginx:1.30.9-alpine >/dev/null
docker run -d --name dlearn-old nginx:1.30.9-alpine >/dev/null
docker create --name dlearn-paused --label made-by=setup nginx:1.30.9-alpine >/dev/null
echo "Three containers are ready. Look: docker ps -a --filter name=dlearn-"
