# Exercise: An image that takes arguments
#
# report.py takes a city:  python report.py --city "Da Nang"
# Today you must type all of that after the image name. Make the image behave
# like a command instead:
#
#   docker run --rm dlearn-city                       reports Hanoi (the default)
#   docker run --rm dlearn-city --city "Da Nang"      reports Da Nang
#
# 1. Replace the CMD line with two instructions, both with square brackets:
#      - the fixed part:           python report.py
#      - the default arguments:    --city Hanoi
# 2. Build it:  docker build -t dlearn-city .
# 3. Run it both ways. Then press v.

FROM python:3.13.18-slim-bookworm
WORKDIR /app
COPY report.py bookings.csv ./
CMD ["python", "report.py", "--city", "Hanoi"]
