# Exercise: Two containers that talk by name
#
# A client container must reach a Postgres container by its name, dlearn-db.
# Names work only on a network that you create.
#
# 1. Replace each ____:
#      a. the command that creates the network dlearn-net
#      b. the flag that starts dlearn-db on that network
#      c. the same flag for the client
#      d. the host name the client connects to
# 2. Run this file:  bash run.sh
#    The last line must end with: accepting connections
# 3. Press v.
#
# Run it again? First:  docker rm -f -v dlearn-db; docker network rm dlearn-net

docker ____

docker run -d --name dlearn-db ____ -e POSTGRES_PASSWORD=learn-docker postgres:17.12-alpine

# Tries for up to 60 seconds, because Postgres needs a moment to start.
docker run --rm --name dlearn-client ____ postgres:17.12-alpine \
  sh -c 'for i in $(seq 60); do pg_isready -h ____ && exit 0; sleep 1; done; exit 1'
