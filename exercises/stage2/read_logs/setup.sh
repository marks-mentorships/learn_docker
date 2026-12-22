# Runs the overnight load. Given: do not edit.
docker rm -f dlearn-loader >/dev/null 2>&1
docker create --name dlearn-loader python:3.13.18-slim-bookworm python /load.py >/dev/null
docker cp load.py dlearn-loader:/load.py >/dev/null 2>&1
docker start dlearn-loader >/dev/null
docker wait dlearn-loader >/dev/null
echo "The load has run. Read it: docker logs dlearn-loader"
