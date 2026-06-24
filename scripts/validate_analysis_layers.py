#!/usr/bin/env python
"""Validate analysis layers and prevent secondary outcomes being called sensitivity."""
import csv
import sys

ALLOWED = {
    "primary",
    "prespecified_sensitivity",
    "secondary",
    "subgroup",
    "diagnostic",
    "exploratory",
    "deprecated",
    "background",
}

SECONDARY_HINTS = ("hospital", "mortality", "exacerbation", "bronchitis")


def norm(value):
    return (value or "").strip().lower()


def main(argv):
    if len(argv) != 2:
        print("usage: validate_analysis_layers.py <csv>")
        return 2
    failures = []
    with open(argv[1], newline="", encoding="utf-8-sig") as f:
        for i, row in enumerate(csv.DictReader(f), start=2):
            layer = norm(row.get("analysis_layer"))
            outcome_type = norm(row.get("outcome_type") or row.get("outcome") or row.get("outcome_pool"))
            if layer and layer not in ALLOWED:
                failures.append(f"line {i}: invalid analysis_layer={layer}")
            if layer in {"sensitivity", "prespecified_sensitivity"} and any(x in outcome_type for x in SECONDARY_HINTS):
                failures.append(f"line {i}: secondary outcome is mislabeled as sensitivity")
    if failures:
        print("FAIL")
        print("\n".join(failures))
        return 1
    print("PASS analysis layers")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

