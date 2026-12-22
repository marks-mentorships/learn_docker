# learn_docker: authoring guide

An interactive, rustlings-style CLI course for Docker (`docker-learn`), for people who work with data. It runs on **Mac** (zsh) and on **Windows through WSL** (Ubuntu, bash). Learners know the terminal, git, basic SQL and basic Python. Do not teach those again. Link to [learn_terminal](https://github.com/marks-mentorships/learn_terminal) or [learn_git_github](https://github.com/marks-mentorships/learn_git_github) when needed.

The course runs on the shared engine, [learn_engine](https://github.com/marks-mentorships/learn_engine). This repo holds the content, `verifier/docker.py` and a short `cli/main.py`. The clone lives at `~/learn_docker`. Learners type commands in a second terminal tab, inside `exercises/stageN/<id>/`.

**`SPEC.md` is the design of every item.** Read sections 1 to 7 and your stage before you write. It holds the tested scaffolds, solutions and course code, and a script that writes them to disk. Do not retype them.

## Files for one item

| What | Path |
|---|---|
| Lesson page | `lessons/stageN/<id>.md` and its built `.html`, only for items of type lesson |
| Exercise | `exercises/stageN/<id>/`: one file the learner edits, plus given files |
| Original | `originals/stageN/<id>/<file>`: the same as the untouched exercise file. `x` restores it |
| Solution | `solutions/stageN/<id>/<file>` |
| Hints | `hints/stageN/<id>.md`: exactly 3 `## Hint N` sections, from SPEC.md |
| Check rules | `docker_checks.steps` on the item in `curriculum.yaml` |
| Quiz | `quiz/stageN.yaml`, on the stage's last item only |
| Drawings | `images/stageN/<lesson id>/NN_name.png` |

An exercise has no page of its own. Its `lesson:` names the page that teaches it, and that page must cover everything the exercise needs. Never change an `id`: `progress.txt` stores it.

After you write Markdown, build the HTML: `uv run python build_lessons.py lessons/stageN/<id>.md`. Never edit `.html` by hand. The `.md` file is the source. The build turns `--` into a dash outside code, so always write flags in backticks.

`build_lessons.py` and `drawings/` are not in the repo until the build starts. SPEC.md, section 7, says where to copy them from.

In `curriculum.yaml`, `given:` lists the files next to the exercise file. The engine's lint uses it to know that they belong to the item. Keep it up to date.

## The name rule

Every container, network, volume, image and compose project starts with **`dlearn-`**, in exercises and in lesson examples. The verifier deletes by that prefix. Learners have other projects in the same Docker.

- Never write an exercise, example or test that can touch an object with another name.
- Never run, or tell a learner to run, a `prune` without a filter. Explain it in words. The same goes for `docker rm $(docker ps -aq)`.
- When you test by hand, clean up by name.
- Every `compose.yaml` has a `name: dlearn-...` line. `down_or_down_v` uses `-p` in its place.

## Writing style

- Short, plain sentences. Active voice. One idea per sentence. Bold a term the first time you define it.
- Show the command, then say what each part does in a short list.
- Show real output. Run the command on the pinned images and paste what you see. Ids, IP addresses and times differ on every computer: say so when you show one.
- Where Mac and WSL differ, write both, as `**Mac:** ...` and `**WSL:** ...` lines.
- No filler words, no hype, no em dashes, no emojis.
- The people are the ones from the hub's comic: **An** (analyst, the learner's role), **Tuan** (engineer), **Linh** (founder). The company is a small homestay booking app.

Use one word for one thing: **image**, **container**, **main process** (not PID 1, except once to explain it), **your computer** (not host, except when you explain `host.docker.internal`), **named volume** and **bind mount** (never just "mount" when the difference matters), **publish** a port (not expose), **service** (one entry in compose.yaml), **stack** (all of them).

Write `docker compose`, never `docker-compose`. Name the file `compose.yaml`.

**Lesson page:** `# Title`, short `##` sections in the order of the outline, one drawing next to the text it explains, `## Common mistakes`, and a last line: `Press \`n\` and do the exercise.` or `Press \`n\` to move on.`

**Exercise file:** `# Exercise: <title>`, one or two sentences of context, numbered steps, and how to start over. Gaps are `____`. Debugging exercises have no gaps: the file is wrong on purpose, and the text says how many mistakes there are when there is more than one.

**Hints:** Hint 1 says where to look. Hint 2 names the tool. Hint 3 is nearly the answer.

**Do not give the answer away.** The worked example in a lesson is a different case from the exercise.

## Versions

| Image or package | Version |
|---|---|
| python | `3.13.18-slim-bookworm` |
| postgres | `17.12-alpine` |
| nginx | `1.30.9-alpine` |
| alpine | `3.25.1` |
| psycopg[binary] | `3.3.10` |
| tabulate | `0.10.0` |

- Use these images and no others. Docker Hub limits downloads without an account.
- Always write the full tag. `latest` appears only for `hello-world`, and where a lesson explains it.
- Postgres stays on 17. Version 18 keeps its data in another folder, which breaks every volume in the course.
- No `# syntax=` lines: they download one more image.
- To move a version, change it in every scaffold, solution, `curriculum.yaml`, the lessons, SPEC.md and this table. Then run all tests.

Ports on the learner's computer: **15432** for Postgres, **18088** and **18089** for web pages. Always bind to `127.0.0.1`. Do not use 5432, 8080 or 18080: other courses and common tools use them.

## Check rules

SPEC.md, section 5, lists the step types. `verifier/docker.py` has the code.

- Check the end state, not the text of the file, so that every correct answer passes. Use `file_matches` only when the result cannot show it.
- Read results from `docker inspect --format`, a query, a page or a program's output. Never from `docker ps` tables, image sizes, ids or IP addresses.
- Give a step `within: <seconds>` when something needs time to start. Never add a fixed sleep.
- Every step has a `message` that says the fix, or where to look, in one or two sentences.
- An exercise must fail on its untouched scaffold, also when the solution ran just before.
- Exercises do not depend on each other. Learners can skip.
- Files that an exercise makes go in `clean_files` and in `.gitignore`.
- `setup.sh` must run on macOS bash 3.2 and on Ubuntu, and must work when it runs a second time. Do not use `sed -i`, `date -d`, `mapfile` or `readlink -f`.
- Put paths in quotes: `"$PWD/data"`. A learner's path may have spaces.
- A container that writes into a bind mount gets `--user "$(id -u):$(id -g)"`. Without it, Linux and WSL learners get files that belong to root.
- A Postgres healthcheck uses `pg_isready -h 127.0.0.1`. SPEC.md, section 6, says why.

## The data

`data/make_bookings.py` writes `data/bookings.csv` (240 rows, seed 42). Exercises that build an image have a copy, because a build can only read its own folder. Never edit a copy. If the data changes, change the numbers in `curriculum.yaml`, the lessons and SPEC.md too.

## Quizzes

7 or 8 questions per stage: `multiple_choice` with options `a` to `d`, or True/False, with an `explanation` and a `related_item` from the same stage. SPEC.md lists the topics.

- The correct option must not be the longest one. Spread the correct answers over a, b, c and d.
- The engine shuffles options. In an explanation write "option b", never "the first option" or "all of the above".
- Ask what happens in a situation, not for a definition.

## Drawings

Ink on white, handwriting, one violet highlight on the point, at most one blue accent. SPEC.md describes one drawing per lesson. Draw real names, ports and commands from the course. Render with `uv run python drawings/render.py drawings/src/stageN/<id>/NN_name.js`. Open every picture and check for cut-off text, overlaps and wrong data. The alt text says what the picture shows.

## Tests

```bash
uv sync
uv run pytest -q                          # every scaffold fails, every solution passes; about 6 minutes
uv run pytest -q -k "bind_mount or wait_for_db"
uv run docker-learn lint                  # curriculum and files agree
```

The tests work on a copy of the course, but they use the real Docker on this computer and remove everything named `dlearn-`. Never run them twice at the same time, and not while somebody uses the course on the same computer.

## Rules for agents working in parallel

- Touch only your own stage's files: `lessons/stageN/`, `hints/stageN/`, `quiz/stageN.yaml`, `images/stageN/`.
- `exercises/`, `originals/`, `solutions/`, `verifier/`, `cli/`, `tests/`, `data/` and `curriculum.yaml` come from SPEC.md and are tested. If something there is wrong, say so in your report.
- All agents share one Docker, and the verifier removes every `dlearn-` object. Only one agent at a time may run a check or the tests. To try a lesson command while others work, use another prefix, clean up by name, and write `dlearn-` in the page.
- Never stop, remove or prune anything that you did not start.
- Do not commit or push unless your task says so.
- Link only to public repos of the organisation, never to a private course.
