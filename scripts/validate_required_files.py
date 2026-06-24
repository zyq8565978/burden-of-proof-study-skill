#!/usr/bin/env python
"""Validate that required files exist."""
from pathlib import Path
import sys


def main(argv):
    missing = [p for p in argv[1:] if not Path(p).exists()]
    if missing:
        print("FAIL missing files:")
        for p in missing:
            print(p)
        return 1
    print("PASS required files exist")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

