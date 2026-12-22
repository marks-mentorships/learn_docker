## Hint 1

Look at what the pip step reads. Which of the three files does pip need? Only that file has to be there before the pip step.

## Hint 2

Split the `COPY` line in two. The first part goes above `RUN pip install`, the second part goes below it.

## Hint 3

The order after `WORKDIR /app` is: `COPY requirements.txt .`, then the `RUN` line, then a `COPY` with `report.py bookings.csv ./`, then `CMD`.
