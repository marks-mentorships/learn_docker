"""Write bookings.csv: 240 homestay bookings. Same seed, same file."""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

rng = random.Random(42)
CITIES = {"Hanoi": 450_000, "Da Nang": 600_000, "Hoi An": 550_000, "Da Lat": 400_000}
rows = []
for n in range(1, 241):
    city = list(CITIES)[int(rng.random() * 4)]
    rows.append({
        "booking_id": f"B{n:04d}",
        "city": city,
        "booked_on": (date(2026, 1, 1) + timedelta(days=int(rng.random() * 90))).isoformat(),
        "nights": 1 + int(rng.random() * 6),
        "price_vnd": CITIES[city] + 50_000 * int(rng.random() * 5),
        "status": "cancelled" if rng.random() < 0.15 else "confirmed",
    })
with open(Path(__file__).with_name("bookings.csv"), "w", newline="") as f:
    out = csv.DictWriter(f, rows[0], lineterminator="\n")
    out.writeheader()
    out.writerows(rows)
