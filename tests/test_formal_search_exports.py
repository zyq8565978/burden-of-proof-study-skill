#!/usr/bin/env python
"""Tests for formal database search export validation."""
import csv
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "validate_formal_search_exports.py"


def write_csv(rows):
    tmp = tempfile.NamedTemporaryFile("w", newline="", suffix=".csv", delete=False, encoding="utf-8-sig")
    fieldnames = [
        "database",
        "search_type",
        "source_channel",
        "export_file",
        "export_format",
        "search_date",
        "records_count",
        "is_formal_database_export",
        "limitation_statement",
    ]
    with tmp:
        writer = csv.DictWriter(tmp, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    return Path(tmp.name)


def run(path):
    return subprocess.run([sys.executable, str(SCRIPT), str(path)], capture_output=True, text=True)


def main():
    anysearch_only = write_csv([
        {"database": "AnySearch", "search_type": "web", "source_channel": "supplementary_discovery", "records_count": "10", "is_formal_database_export": "no"}
    ])
    assert run(anysearch_only).returncode != 0, "AnySearch-only formal search should fail"

    pubmed_only = write_csv([
        {"database": "PubMed", "search_type": "formal", "source_channel": "formal_database", "export_file": "pubmed.nbib", "export_format": "nbib", "records_count": "100", "is_formal_database_export": "yes"}
    ])
    assert run(pubmed_only).returncode != 0, "PubMed-only without Embase/WoS limitations should fail"

    formal_ok = write_csv([
        {"database": "PubMed", "search_type": "formal", "source_channel": "formal_database", "export_file": "pubmed.nbib", "export_format": "nbib", "records_count": "100", "is_formal_database_export": "yes"},
        {"database": "Embase", "search_type": "formal", "source_channel": "formal_database", "export_file": "embase.csv", "export_format": "csv", "records_count": "200", "is_formal_database_export": "yes"},
        {"database": "Web of Science", "search_type": "formal", "source_channel": "formal_database", "export_file": "wos.xls", "export_format": "xls", "records_count": "300", "is_formal_database_export": "yes"},
    ])
    assert run(formal_ok).returncode == 0, "formal exports should pass"

    with_limitation = write_csv([
        {"database": "PubMed", "search_type": "formal", "source_channel": "formal_database", "export_file": "pubmed.nbib", "export_format": "nbib", "records_count": "100", "is_formal_database_export": "yes"},
        {"database": "Embase", "search_type": "unavailable", "source_channel": "formal_database", "is_formal_database_export": "no", "limitation_statement": "database unavailable"},
        {"database": "Web of Science", "search_type": "unavailable", "source_channel": "formal_database", "is_formal_database_export": "no", "limitation_statement": "not accessible"},
    ])
    result = run(with_limitation)
    assert result.returncode == 0 and "WARNING" in result.stdout, "missing Embase/WoS with limitation should warn"
    print("PASS test_formal_search_exports")


if __name__ == "__main__":
    main()
