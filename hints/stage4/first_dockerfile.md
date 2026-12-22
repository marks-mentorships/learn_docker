## Hint 1

Write one instruction for each letter in step 1, in that order: FROM, WORKDIR, COPY, CMD.

## Hint 2

`COPY a b ./` copies two files into the current folder of the image. CMD wants a list: `["program", "argument"]`, with double quotes.

## Hint 3

The middle two lines are `WORKDIR /app` and `COPY report.py bookings.csv ./`. The last line is CMD with the list `["python", "report.py"]`.
