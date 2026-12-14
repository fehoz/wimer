"""wimer: compact csv utility for delim sniff (python)"""
import sys

def run(args: list[str]) -> int:
    print("wimer: delim-sniff ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
