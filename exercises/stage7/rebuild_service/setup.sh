# Starts version 1, then changes the source to version 2. Given: do not edit.
set -e
docker compose down
echo '<h1>homestay version 1</h1>' > site/index.html
docker compose up -d --build
echo '<h1>homestay version 2</h1>' > site/index.html
echo "The site runs version 1. site/index.html now says version 2."
