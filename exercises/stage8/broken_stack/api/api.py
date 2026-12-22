"""Answer GET /cities with confirmed bookings per city, as JSON. Listens on port 8000."""
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

import psycopg

QUERY = "select city, count(*) from bookings where status = 'confirmed' group by city order by city"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/cities":
            self.send_error(404)
            return
        with psycopg.connect(host=os.environ["DB_HOST"], password=os.environ["DB_PASSWORD"],
                             user="homestay", dbname="bookings", connect_timeout=5) as conn:
            body = json.dumps(dict(conn.execute(QUERY).fetchall())).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)


print("api listens on port 8000")
HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
