# Exercise: Make rebuilds fast
#
# This Dockerfile works, but every small edit to report.py installs the
# packages again.
#
# 1. Build it twice:  docker build -t dlearn-cache .
#    The second build says CACHED on every step after FROM.
# 2. Add a comment to the end of report.py and build again. Watch the pip step run.
# 3. Change the order (and split a line) so that editing report.py rebuilds only
#    the last layer. Keep the same files in the image.
# 4. Press v. The check edits a copy of report.py, so yours stays as it is.

FROM python:3.13.18-slim-bookworm
WORKDIR /app
COPY requirements.txt report.py bookings.csv ./
RUN pip install --no-cache-dir -r requirements.txt
CMD ["python", "report.py"]
