## Hint 1

Compare three things: the file name in `CMD`, the file name on disk, and the folder the files were copied to.

## Hint 2

Python looks in the `WORKDIR`, `/app`. `COPY` puts the files in `/src/`. The name in `CMD` has one letter too many.

## Hint 3

`COPY report.py bookings.csv ./` puts them in the `WORKDIR`. `CMD` must say `report.py`.
