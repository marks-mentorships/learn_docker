"""Write raw.csv: 400,000 fake page views. Same seed, same file."""
import random

rng = random.Random(7)
cities = ["Hanoi", "Da Nang", "Hoi An", "Da Lat"]
with open("raw.csv", "w") as f:
    f.write("view_id,city,seconds\n")
    for n in range(400_000):
        f.write(f"{n:08d},{cities[int(rng.random() * 4)]},{int(rng.random() * 300)}\n")
