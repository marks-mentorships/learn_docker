docker network create dlearn-net

docker run -d --name dlearn-db --network dlearn-net -e POSTGRES_PASSWORD=learn-docker postgres:17.12-alpine

# Tries for up to 60 seconds, because Postgres needs a moment to start.
docker run --rm --name dlearn-client --network dlearn-net postgres:17.12-alpine \
  sh -c 'for i in $(seq 60); do pg_isready -h dlearn-db && exit 0; sleep 1; done; exit 1'
