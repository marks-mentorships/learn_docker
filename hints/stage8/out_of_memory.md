## Hint 1

The logs stop in the middle of the work. The `State` block has a field about OOM, which means out of memory.

## Hint 2

137 is 128 + 9: the process was killed from outside. Look at `OOMKilled` to see why.

## Hint 3

The limit is 67108864 bytes. Divide by 1024 twice. For the log line, copy the only line you see.
