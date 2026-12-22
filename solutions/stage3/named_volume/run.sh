set -e  # stop at the first command that fails

wait_for() {  # waits up to 60 seconds until Postgres in container $1 answers
  for _ in $(seq 60); do
    docker exec "$1" pg_isready -q -h 127.0.0.1 -U postgres && return 0
    sleep 1
  done
  return 1
}

docker run -d --name dlearn-db-1 -e POSTGRES_PASSWORD=learn-docker -v dlearn-pgdata:/var/lib/postgresql/data postgres:17.12-alpine
wait_for dlearn-db-1
docker exec dlearn-db-1 psql -U postgres -c "create table city as select unnest(array['Hanoi','Hoi An','Da Lat']) as name"

docker stop dlearn-db-1
docker rm -v dlearn-db-1

docker run -d --name dlearn-db-2 -e POSTGRES_PASSWORD=learn-docker -v dlearn-pgdata:/var/lib/postgresql/data postgres:17.12-alpine
wait_for dlearn-db-2
docker exec dlearn-db-2 psql -U postgres -At -c "select count(*) from city"
