# Exercise: Keep the data when the container is gone
#
# This script writes three cities with one Postgres container, removes that
# container, and reads the cities with a new one. Without a volume, the second
# container finds an empty database.
#
# 1. Replace both ____ with a volume mount:
#      - the volume is named dlearn-pgdata
#      - Postgres keeps its files in /var/lib/postgresql/data
# 2. Run this file:  bash run.sh      The last line must be 3.
# 3. Press v.
#
# Run it again? First:  docker rm -f dlearn-db-1 dlearn-db-2; docker volume rm dlearn-pgdata

set -e  # stop at the first command that fails

wait_for() {  # waits up to 60 seconds until Postgres in container $1 answers
  for _ in $(seq 60); do
    docker exec "$1" pg_isready -q -h 127.0.0.1 -U postgres && return 0
    sleep 1
  done
  return 1
}

docker run -d --name dlearn-db-1 -e POSTGRES_PASSWORD=learn-docker ____ postgres:17.12-alpine
wait_for dlearn-db-1
docker exec dlearn-db-1 psql -U postgres -c "create table city as select unnest(array['Hanoi','Hoi An','Da Lat']) as name"

docker stop dlearn-db-1
docker rm -v dlearn-db-1

docker run -d --name dlearn-db-2 -e POSTGRES_PASSWORD=learn-docker ____ postgres:17.12-alpine
wait_for dlearn-db-2
docker exec dlearn-db-2 psql -U postgres -At -c "select count(*) from city"
