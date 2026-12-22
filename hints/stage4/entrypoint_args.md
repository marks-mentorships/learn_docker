## Hint 1

Words after the image name replace CMD. They do not replace the other instruction. So the program goes there.

## Hint 2

Split the list in two. `python` and `report.py` must always run. `--city` and `Hanoi` are only the default.

## Hint 3

`ENTRYPOINT ["python", "report.py"]`, and on the next line a CMD with a list of the other two words.
