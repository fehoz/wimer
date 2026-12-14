# wimer

This repository holds wimer, a dependency-free Python helper that makes delim sniff on CSV files predictable.

wimer: compact csv utility for delim sniff (python)

## Docs

- [Usage guide](./USAGE.md)
- [Design notes](./DESIGN.md)
- [Releases](https://github.com/fehoz/wimer/releases)
- [Wiki](https://github.com/fehoz/wimer/wiki)

## Install

```sh
pip install git+https://github.com/fehoz/wimer
```

No runtime dependencies. Tested with Python 3.10+.

## Usage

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

## Why

The tool exists because header names often differ only in case, spaces or punctuation. A related trap is that numeric-looking IDs lose leading zeros when opened in spreadsheets.

## Edge cases it handles

- Mixed line endings appear when files are concatenated.
- Empty trailing columns change the field count per row.
- RFC 4180 is followed loosely; quoted newlines inside fields are common.

## FAQ

**Does it change my CSV files?**
Only with `--fix`, and then it writes a new file; the input is never modified in place.

**What about very large inputs?**
It streams rows where the format allows, so memory stays roughly flat.

**Can it run in CI?**
Yes. The exit codes are the contract; `--report json` gives machine-readable details.

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.


## Contributing

Please include the exact input that misbehaves; edge cases are the whole point of this tool.

## Background

Header names often differ only in case, spaces or punctuation. Numeric-looking IDs lose leading zeros when opened in spreadsheets. Mixed line endings appear when files are concatenated. Empty trailing columns change the field count per row. RFC 4180 is followed loosely; quoted newlines inside fields are common. Excel adds a BOM and may use semicolons in some locales.

## Example report

```
wimer: row 1: fix - header names often differ only in case, spaces or punctuatio
wimer: row 2: fix - numeric-looking IDs lose leading zeros when opened in spread
wimer: row 3: ok - mixed line endings appear when files are concatenated
wimer: row 4: fix - empty trailing columns change the field count per row
wimer: row 5: fix - RFC 4180 is followed loosely; quoted newlines inside fields 
wimer: row 6: fix - Excel adds a BOM and may use semicolons in some locales
wimer: row 7: warn - header names often differ only in case, spaces or punctuatio
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

There is no configuration file, only flags. Findings are sorted so output is stable. Defaults are strict; flags relax them.

## Changelog

- 0.1.0: first release.
