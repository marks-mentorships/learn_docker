# Read a big compose file

Tuan sends An the compose file of a new tool. It has many services and strange symbols. You do not need to start it to understand it.

## Start with the services

Read the names under `services:` first. Then ask four questions about each one:

- Which `image`?
- Which `command`?
- Which `ports`?
- What does it wait for, under `depends_on`?

## One file to read

This is `reports.yaml`, a small file in the style of the big ones:

```yaml
name: dlearn-reports

x-job: &job
  image: ${REPORT_IMAGE:-alpine:3.25.1}
  environment: &job-env
    REPORT_CITY: Hanoi
    REPORT_FORMAT: csv
  volumes:
    - ./queries:/queries:ro

services:
  prepare:
    <<: *job
    command: ["echo", "prepare"]

  report:
    <<: *job
    image: python:3.13.18-slim-bookworm
    command: ["python", "-m", "http.server", "8000"]
    environment:
      <<: *job-env
      REPORT_CITY: Da Lat
    ports:
      - "127.0.0.1:${REPORT_PORT:-18089}:8000"
    depends_on:
      prepare:
        condition: service_completed_successfully

  shell:
    <<: *job
    command: ["echo", "shell"]
    profiles: ["tools"]
```

## Shared settings

`x-job: &job` is a block of settings with the name `job`. Compose does not run keys that start with `x-`. `<<: *job` pastes the block into a service.

- A key written in the service wins over a pasted one. `report` uses the Python image.
- A list or a nested block is replaced as a whole, not merged. That is why the file names the inner block `&job-env` and pastes it again under `environment`.

## Variables with defaults

`${REPORT_PORT:-18089}` means: use `REPORT_PORT` if it is set and not empty, else 18089. These are the settings you may change. Search a new file for `${` to find them.

## Jobs that run once

`prepare` does its work and ends. `report` waits for it with `service_completed_successfully`, so it starts only after exit code 0. Big tools use this for an `init` job that creates database tables. `service_healthy` is different: it waits for a service that keeps running.

`command:` replaces the image's `CMD`. `entrypoint:` replaces its `ENTRYPOINT`.

## Profiles

`shell` has `profiles: ["tools"]`, so a plain `docker compose up` does not start it. `docker compose --profile tools up` does. Naming the service, as in `docker compose up shell`, also starts it.

## Let Compose do the work

`docker compose config` prints the file with variables filled in and shared settings pasted. It starts nothing. `-f` picks the file. This is the `report` service in its output:

```
$ docker compose -f reports.yaml config
...
  report:
    command:
      - python
      - -m
      - http.server
      - "8000"
    depends_on:
      prepare:
        condition: service_completed_successfully
        required: true
    environment:
      REPORT_CITY: Da Lat
      REPORT_FORMAT: csv
    image: python:3.13.18-slim-bookworm
    networks:
      default: null
    ports:
      - mode: ingress
        host_ip: 127.0.0.1
        target: 8000
        published: "18089"
        protocol: tcp
    volumes:
      - type: bind
        source: /Users/an/learn_docker/queries
        target: /queries
        read_only: true
        bind: {}
...
```

- `published` is the port on your computer. `target` is the port in the container.
- `:ro` became `read_only: true`.
- `shell` is not in the output, because its profile is off.

Without the line `<<: *job-env`, the block of `report` shrinks to this. `REPORT_FORMAT` is lost:

```
    environment:
      REPORT_CITY: Da Lat
```

Two shorter questions have their own flags:

```
$ docker compose -f reports.yaml config --services
prepare
report
$ docker compose -f reports.yaml config --images
alpine:3.25.1
python:3.13.18-slim-bookworm
```

The order of the lines can differ.

![The stack from the exercise as boxes. The metadata database is at the bottom. init waits until it is healthy. scheduler waits until init has completed. worker and web wait until the database is healthy. monitor is dashed because of its profile.](../../images/stage9/read_a_big_compose/01_who_waits.png)

## What to take to the tool courses

Tools such as Airflow and Spark come with files like this.

- Check which ports are in use before you start.
- Give Docker enough memory. On Mac, Docker runs in a small virtual machine with its own limit.
- When something fails, run `docker compose ps -a` and `docker compose logs` first.
- Know whether you want `down` or `down -v`.

## What to learn next

After the last exercise, you have finished this course. Go on with a tool course:

- [Snowflake](https://github.com/marks-mentorships/learn_snowflake): load and query data in a cloud warehouse.
- [AI agents](https://github.com/marks-mentorships/learn_ai_agents): build programs that use a language model.
- The Airflow and Spark courses: schedule jobs, and process large data. Both use Docker.

After the tool courses comes the capstone, a project that puts the pieces together.

## Common mistakes

- Reading the file top to bottom before you know the service names.
- Expecting an override of `environment` to add to the shared block. It replaces it.
- Thinking `${NAME:-default}` is a fixed value. A variable in your shell or `.env` changes it.
- Looking for a service in `config` while its profile is off.

Press `n` and do the exercise.
