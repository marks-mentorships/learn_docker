# Exercise: The container that stops at once
#
# The build works. The container does not.
#
# 1. Build and run:
#      docker build -t dlearn-broken .
#      docker run --rm dlearn-broken
# 2. Read the error. Then look inside the image, with a shell in place of the
#    normal command:
#      docker run --rm -it dlearn-broken sh
#    Which folder are you in? Where is report.py?      (type exit to leave)
# 3. Fix the Dockerfile. There are two mistakes. Build and run again.
# 4. Press v.

FROM python:3.13.18-slim-bookworm
WORKDIR /app
COPY report.py bookings.csv /src/
CMD ["python", "reports.py"]
