# Exercise: Get Docker ready
#
# Download the four images this course uses, then run your first container.
#
# 1. Start Docker. Check it in a terminal:  docker version
#    You must see a Client section and a Server section.
# 2. Replace each ____ below.
#      - line 1 of the loop: the docker command that downloads an image
#      - last line: the docker command that starts a container from an image
# 3. Run this file:  bash run.sh      (about 200 MB to download, once)
# 4. Read what hello-world prints. Then press v in the course window.
#
# Run it again? Remove the old container first:  docker rm -f dlearn-hello

for image in python:3.13.18-slim-bookworm postgres:17.12-alpine nginx:1.30.9-alpine alpine:3.25.1; do
  docker ____ "$image"
done

docker ____ --name dlearn-hello hello-world
