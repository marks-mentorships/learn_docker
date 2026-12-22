# Exercise: Open a port to your browser
#
# nginx listens on port 80 inside its container. Your browser cannot reach it
# until you publish the port.
#
# 1. Write one docker run command below:
#      - detached, named dlearn-web, image nginx:1.30.9-alpine
#      - port 18088 on your computer goes to port 80 in the container
#      - only your own computer can connect: bind it to 127.0.0.1
# 2. Run this file:  bash run.sh
# 3. Open http://localhost:18088 in your browser. Then press v.
#
# Run it again? First:  docker rm -f dlearn-web
