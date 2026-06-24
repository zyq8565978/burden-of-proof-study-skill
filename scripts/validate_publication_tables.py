#!/usr/bin/env python
"""Basic publication-table QA for CSV tables."""
import csv
import sys

INTERNAL_FIELDS = {
    "file_path",
    "checksum",
    "storage_key",
    "raw_source_fields",
    "debug_notes",
    "internal_id",
}

INTERNAL_PATH_MARKERS = (
    "c:\\users\\",
    "c:\\\\users\\\\",
    "/users/",
    "resources/raw",
    "\\raw_",
    "/raw_",
    "raw_fulltexts",
    "raw_supplements",
)


def main(argv):
    if len(argv) != 2:
        print("usage: validate_publication_tables.py <csv>")
        return 2
    failures = []
    with open(argv[1], newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        header = next(reader, [])
        rows = list(reader)
    bad = [h for h in header if h.strip().lower() in INTERNAL_FIELDS]
    if bad:
        failures.append("publication table contains internal fields: " + ", ".join(bad))
    if len(header) > 18:
        failures.append(f"publication table has {len(header)} columns; consider audit/publication split")
    for row_idx, row in enumerate(rows, start=2):
        for col_idx, value in enumerate(row, start=1):
            value_l = value.strip().lower()
            if any(marker in value_l for marker in INTERNAL_PATH_MARKERS):
                failures.append(f"publication table contains internal path-like value at row {row_idx}, column {col_idx}")
                break
        if failures and failures[-1].startswith("publication table contains internal path-like value"):
            break
    if failures:
        print("FAIL")
        print("\n".join(failures))
        return 1
    print("PASS publication table QA")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
