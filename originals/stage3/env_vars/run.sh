# Exercise: Configure Postgres with environment variables
#
# The postgres image reads its first user, password and database from
# environment variables when it starts for the first time.
#
# 1. Finish the docker run command. Set:
#      POSTGRES_USER       homestay
#      POSTGRES_PASSWORD   learn-docker
#      POSTGRES_DB         bookings
# 2. Run this file:  bash run.sh
# 3. Ask the database who you are:
#      docker exec dlearn-db psql -U homestay -d bookings -c 'select current_user'
# 4. Press v.
#
# Run it again? First:  docker rm -f -v dlearn-db

docker run -d --name dlearn-db \
  ____ \
  postgres:17.12-alpine
