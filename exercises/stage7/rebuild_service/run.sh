# Exercise: Why does my change not show up?
#
# setup.sh writes a small page, builds the site and starts it: version 1. Then it
# changes site/index.html to version 2. The page still says version 1, because the file
# was copied into the image when it was built.
#
# 1. Run:  bash setup.sh
# 2. See it:  curl http://localhost:18088
# 3. Try a restart:  docker compose restart      It still says version 1.
# 4. Below, write the one docker compose command that builds the image again
#    and starts the service from it, in the background.
# 5. Run this file:  bash run.sh      Then press v.
