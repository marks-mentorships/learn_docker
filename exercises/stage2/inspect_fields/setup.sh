# Starts dlearn-api. Given: do not edit.
docker rm -f dlearn-api >/dev/null 2>&1
docker run -d --name dlearn-api --restart unless-stopped --memory 128m --workdir /srv/api alpine:3.25.1 sleep 3600 >/dev/null
echo "dlearn-api is running."
