## Hint 1

`healthcheck:` stands at the same level as `image:`. The command goes in the key `test`.

## Hint 2

Write the command as a list that starts with "CMD". Then the keys `interval: 2s`, `timeout: 3s`, `retries: 15`.

## Hint 3

`test: ["CMD", "pg_isready", "-h", "127.0.0.1", "-U", "homestay", "-d", "bookings"]`, plus the three keys from hint 2.
