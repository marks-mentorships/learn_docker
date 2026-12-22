"""Load bookings.csv into Postgres. Connects once: the database must be ready."""
import os

import psycopg

with psycopg.connect(host=os.environ["DB_HOST"], password=os.environ["DB_PASSWORD"],
                     user="homestay", dbname="bookings", connect_timeout=5) as conn, open("bookings.csv") as f:
    conn.execute("drop table if exists bookings")
    conn.execute("create table bookings (booking_id text primary key, city text, booked_on date,"
                 " nights int, price_vnd int, status text)")
    with conn.cursor().copy("copy bookings from stdin with (format csv, header)") as copy:
        copy.write(f.read())
    count = conn.execute("select count(*) from bookings").fetchone()[0]
print(f"loaded {count} bookings")
