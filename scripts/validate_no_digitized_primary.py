#!/usr/bin/env python
"""Fail when digitized/deprecated points are used in a primary dataset."""
import csv
import sys

BAD_ORIGINS = {"digitized_author_curve", "deprecated"}


def norm(value):
    return (value or "").strip().lower()


def main(argv):
    if len(argv) != 2:
        print("usage: validate_no_digitized_primary.py <csv>")
        return 2
    failures = []
    with open(argv[1], newline="", encoding="utf-8-sig") as f:
        for i, row in enumerate(csv.DictReader(f), start=2):
            origin = norm(row.get("data_origin"))
            layer = norm(row.get("analysis_layer"))
            include = norm(row.get("include_in_primary") or row.get("use_for_primary_dataset"))
            if origin in BAD_ORIGINS and (layer == "primary" or include == "yes"):
                failures.append(f"line {i}: {origin} cannot be primary")
    if failures:
        print("FAIL")
        print("\n".join(failures))
        return 1
    print("PASS no digitized/deprecated primary points")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

