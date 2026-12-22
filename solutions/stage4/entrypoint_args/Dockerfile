FROM python:3.13.18-slim-bookworm
WORKDIR /app
COPY report.py bookings.csv ./
ENTRYPOINT ["python", "report.py"]
CMD ["--city", "Hanoi"]
