#!/usr/bin/env python
"""Validate BoP data_origin values."""
import csv
import sys

ALLOWED = {
    "reported_continuous_effect",
    "tabulated_original",
    "tabulated_imputed",
    "author_curve_source_data",
    "digitized_author_curve",
    "reconstructed_exposure_contrast",
    "background_only",
    "deprecated",
}


def main(argv):
    if len(argv) != 2:
        print("usage: validate_data_origin.py <csv>")
        return 2
    failures = []
    with open(argv[1], newline="", encoding="utf-8-sig") as f:
        for i, row in enumerate(csv.DictReader(f), start=2):
            value = (row.get("data_origin") or "").strip()
            if not value:
                failures.append(f"line {i}: missing data_origin")
            elif value not in ALLOWED:
                failures.append(f"line {i}: invalid data_origin={value}")
    if failures:
        print("FAIL")
        print("\n".join(failures))
        return 1
    print("PASS data_origin")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

