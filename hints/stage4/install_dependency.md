## Hint 1

Two steps are missing: get requirements.txt into the image, then run pip there. Which instruction copies, and which one runs a command while building?

## Hint 2

Add a `COPY requirements.txt .` line. Under it, add a line with `RUN pip install` and the two options from step 2b.

## Hint 3

`RUN pip install --no-cache-dir -r requirements.txt`, directly after the COPY of requirements.txt.
