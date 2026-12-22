## Hint 1

Copy the load service and change four things: the name, the build folder, the ports, and what it waits for.

## Hint 2

The condition is `service_completed_successfully`, and it belongs under `load:`, not under `db:`.

## Hint 3

Ports: `- "127.0.0.1:18088:8000"`. Then `depends_on:`, `load:`, `condition: service_completed_successfully`, each one level deeper.
