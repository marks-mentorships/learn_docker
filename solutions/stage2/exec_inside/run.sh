docker exec dlearn-web nginx -v
docker exec dlearn-web sh -c 'echo ok > /usr/share/nginx/html/health.txt'
