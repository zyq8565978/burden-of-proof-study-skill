#!/usr/bin/env python
"""Tests for publication-table validation."""
import csv
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "validate_publication_tables.py"


def write_csv(header, rows):
    tmp = tempfile.NamedTemporaryFile("w", newline="", suffix=".csv", delete=False, encoding="utf-8-sig")
    with tmp:
        writer = csv.writer(tmp)
        writer.writerow(header)
        writer.writerows(rows)
    return Path(tmp.name)


def run(path):
    return subprocess.run([sys.executable, str(SCRIPT), str(path)], capture_output=True, text=True)


def main():
    internal_field = write_csv(["Study", "file_path"], [["A", "internal-source-reference"]])
    assert run(internal_field).returncode != 0, "internal path fields should fail"

    clean = write_csv(["Study", "Effect", "CI"], [["A", "1.20", "1.10-1.30"]])
    assert run(clean).returncode == 0, "clean publication table should pass"

    print("PASS test_publication_tables")


if __name__ == "__main__":
    main()
