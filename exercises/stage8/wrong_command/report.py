"""Print confirmed bookings, nights and revenue per city."""
import csv
from collections import defaultdict

totals = defaultdict(lambda: [0, 0, 0])
with open("bookings.csv") as f:
    for row in csv.DictReader(f):
        if row["status"] == "confirmed":
            city = totals[row["city"]]
            city[0] += 1
            city[1] += int(row["nights"])
            city[2] += int(row["nights"]) * int(row["price_vnd"])

print("city,bookings,nights,revenue_vnd")
for name in sorted(totals):
    print(name, *totals[name], sep=",")
