mkdir -p out
docker run --name dlearn-writer --user "$(id -u):$(id -g)" -v "$PWD/out:/out" alpine:3.25.1 \
  sh -c 'echo "written by user $(id -u)" > /out/report.txt'
