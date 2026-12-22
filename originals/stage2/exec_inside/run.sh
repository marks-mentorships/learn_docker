# Exercise: Run commands inside a running container
#
# setup.sh starts the web server dlearn-web. Do not start a new container.
#
# 1. Run:  bash setup.sh
# 2. Look around inside it first:
#      docker exec -it dlearn-web sh      (type exit to leave)
# 3. Write two docker exec commands below:
#      a. print the nginx version:  nginx -v
#      b. write the word ok into /usr/share/nginx/html/health.txt
#         The > must run inside the container, so give the whole line to sh -c.
# 4. Run this file:  bash run.sh      Then press v.
