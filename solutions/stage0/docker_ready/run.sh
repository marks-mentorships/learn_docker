for image in python:3.13.18-slim-bookworm postgres:17.12-alpine nginx:1.30.9-alpine alpine:3.25.1; do
  docker pull "$image"
done

docker run --name dlearn-hello hello-world
