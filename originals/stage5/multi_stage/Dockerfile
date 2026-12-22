# Exercise: Leave the raw data behind
#
# This image makes a big raw file, sums it up, and then only needs the summary.
# The raw file still ships with the image. Deleting it in a later RUN does not
# help: the layer that made it is still there.
#
# 1. Build and look:
#      docker build -t dlearn-stages .
#      docker run --rm --entrypoint ls dlearn-stages -lh /app
# 2. Split the Dockerfile into two stages:
#      - the first stage, named build, does everything up to summarise.py
#      - the second stage starts again from the same python image, copies only
#        /app/summary.csv out of the build stage, and has the CMD line
# 3. Build and look again. Then press v.

FROM python:3.13.18-slim-bookworm
WORKDIR /app
COPY make_raw.py summarise.py ./
RUN python make_raw.py
RUN python summarise.py
CMD ["cat", "summary.csv"]
