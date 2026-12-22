"""Count the bookings in /data/bookings.csv."""
import csv

with open("/data/bookings.csv") as f:
    print(f"{len(list(csv.DictReader(f)))} bookings")
