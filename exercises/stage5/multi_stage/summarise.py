"""Write summary.csv: page views per city."""
import csv
from collections import Counter

with open("raw.csv") as f:
    views = Counter(row["city"] for row in csv.DictReader(f))
with open("summary.csv", "w") as f:
    f.write("city,views\n")
    for city in sorted(views):
        f.write(f"{city},{views[city]}\n")
