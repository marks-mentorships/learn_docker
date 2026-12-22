# Starts the web server. Given: do not edit.
docker rm -f dlearn-web >/dev/null 2>&1
docker run -d --name dlearn-web --label made-by=setup nginx:1.30.9-alpine >/dev/null
echo "dlearn-web is running."
