# Makes four stopped containers. Given: do not edit.
docker rm -f dlearn-night-1 dlearn-night-2 dlearn-night-3 dlearn-monthly >/dev/null 2>&1
for n in 1 2 3; do
  docker run --name "dlearn-night-$n" --label dlearn.job=nightly alpine:3.25.1 true
done
docker run --name dlearn-monthly --label dlearn.job=monthly alpine:3.25.1 true
echo "Four stopped containers are ready. Look: docker ps -a --filter name=dlearn-"
