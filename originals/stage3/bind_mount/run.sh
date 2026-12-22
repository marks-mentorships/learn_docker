# Exercise: Let a container read your files
#
# data/ holds bookings.csv and count.py. Run count.py in a container.
# Do not build an image and do not copy anything: mount the folder.
#
# 1. Replace ____ with a bind mount:
#      - the folder data, next to this file, appears as /data
#      - the container may read it but not change it
#    Use "$PWD/data" for the folder. Keep the quotes: your path may have spaces.
# 2. Run this file:  bash run.sh      It prints the number of bookings.
# 3. Press v.
#
# Run it again? First:  docker rm -f dlearn-count

docker run --name dlearn-count ____ python:3.13.18-slim-bookworm python /data/count.py
