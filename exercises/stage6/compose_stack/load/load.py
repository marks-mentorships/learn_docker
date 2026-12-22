"""Load bookings.csv into Postgres. Tries for 60 seconds until the database answers."""
import os
import time

import psycopg

settings = dict(host=os.environ["DB_HOST"], password=os.environ["DB_PASSWORD"],
                user="homestay", dbname="bookings", connect_timeout=5)

for attempt in range(1, 61):
    try:
        conn = psycopg.connect(**settings)
        break
    except psycopg.OperationalError as e:
        print(f"try {attempt}: {str(e).splitlines()[0]}", flush=True)
        time.sleep(1)
else:
    raise SystemExit("the database never answered")

with conn, open("bookings.csv") as f:
    conn.execute("drop table if exists bookings")
    conn.execute("create table bookings (booking_id text primary key, city text, booked_on date,"
                 " nights int, price_vnd int, status text)")
    with conn.cursor().copy("copy bookings from stdin with (format csv, header)") as copy:
        copy.write(f.read())
    count = conn.execute("select count(*) from bookings").fetchone()[0]
print(f"loaded {count} bookings")
