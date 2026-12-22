FROM python:3.13.18-slim-bookworm
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY report.py bookings.csv ./
CMD ["python", "report.py"]
