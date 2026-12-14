# Using wimer

This repository holds wimer, a dependency-free Python helper that makes delim sniff on CSV files predictable.


```sh
python -m wimer input.csv
```

Or from code:

```python
from main import run

status = run(["--strict", "data.csv"])
print(status)
```

Exit status is 0 when every row passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--quiet` | print nothing, only set the exit code |
| `--max N` | stop after N rows |
| `--stdin` | read from standard input instead of a file |
