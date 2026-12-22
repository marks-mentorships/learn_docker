"""Pretends to load 60 bookings. One row is broken on purpose."""
import sys

for n in range(1, 61):
    booking_id = f"B{n:04d}"
    nights = "three" if n == 38 else str(1 + n % 5)
    if not nights.isdigit():
        print(f"ERROR {booking_id}: nights is '{nights}', expected a number", file=sys.stderr)
        print(f"stopped after {n - 1} rows", file=sys.stderr)
        sys.exit(1)
    print(f"loaded {booking_id} nights={nights}")
