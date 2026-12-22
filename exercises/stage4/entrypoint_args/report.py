"""Print the confirmed bookings of one city."""
import argparse
import csv

parser = argparse.ArgumentParser()
parser.add_argument("--city", required=True)
city = parser.parse_args().city

with open("bookings.csv") as f:
    count = sum(row["city"] == city and row["status"] == "confirmed" for row in csv.DictReader(f))
print(f"{city}: {count} confirmed bookings")
