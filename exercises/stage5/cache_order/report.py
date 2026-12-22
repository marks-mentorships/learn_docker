"""Print confirmed bookings per city as a table."""
import csv
from collections import Counter

from tabulate import tabulate

with open("bookings.csv") as f:
    cities = Counter(row["city"] for row in csv.DictReader(f) if row["status"] == "confirmed")

print(tabulate(sorted(cities.items()), headers=["city", "bookings"], tablefmt="github"))
