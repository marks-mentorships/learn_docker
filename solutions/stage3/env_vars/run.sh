docker run -d --name dlearn-db \
  -e POSTGRES_USER=homestay -e POSTGRES_PASSWORD=learn-docker -e POSTGRES_DB=bookings \
  postgres:17.12-alpine
