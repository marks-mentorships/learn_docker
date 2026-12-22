FROM python:3.13.18-slim-bookworm AS build
WORKDIR /app
COPY make_raw.py summarise.py ./
RUN python make_raw.py
RUN python summarise.py

FROM python:3.13.18-slim-bookworm
WORKDIR /app
COPY --from=build /app/summary.csv .
CMD ["cat", "summary.csv"]
