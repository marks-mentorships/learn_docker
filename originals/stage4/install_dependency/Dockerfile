# Exercise: Install a Python package in the image
#
# report.py now prints a table with the tabulate package. The python image does
# not have it, so the container stops with ModuleNotFoundError.
#
# 1. See the error:  docker build -t dlearn-table . && docker run --rm dlearn-table
# 2. Add two instructions between WORKDIR and the last COPY:
#      a. copy requirements.txt into the image
#      b. run pip to install from it, with --no-cache-dir
# 3. Build and run again. Then press v.

FROM python:3.13.18-slim-bookworm
WORKDIR /app

COPY report.py bookings.csv ./
CMD ["python", "report.py"]
