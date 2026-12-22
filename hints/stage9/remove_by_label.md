## Hint 1

Look at the `docker run` lines in `setup.sh`. A filter has the form `key=value`. Here the key is the word `label`, and the value is the label itself.

## Hint 2

The label itself also has an `=` in it. If you give only `label=dlearn.job`, you match the monthly container too.

## Hint 3

The filter is `label=KEY=VALUE`. The key is `dlearn.job`, and the value is the one the three old runs have.
