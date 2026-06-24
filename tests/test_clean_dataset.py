#!/usr/bin/env python
"""Tests for clean model-ready dataset validation."""
import csv
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "validate_clean_dataset.py"


FIELDS = [
    "study_id",
    "outcome_type",
    "analysis_layer",
    "data_origin",
    "effect_measure",
    "effect_estimate",
    "ci_lower",
    "ci_upper",
    "effect_increment",
    "effect_increment_unit",
    "source_page_or_table",
    "include_primary",
    "pmid_or_doi",
    "exposure_window",
    "sensitivity_plan",
    "notes",
]


def write_row(**updates):
    row = {
        "study_id": "S1",
        "outcome_type": "incident COPD",
        "analysis_layer": "primary",
        "data_origin": "tabulated_original",
        "effect_measure": "HR",
        "effect_estimate": "1.2",
        "ci_lower": "1.1",
        "ci_upper": "1.3",
        "effect_increment": "10",
        "effect_increment_unit": "ug/m3",
        "source_page_or_table": "Table 2",
        "include_primary": "yes",
        "pmid_or_doi": "12345678",
        "exposure_window": "annual mean",
        "sensitivity_plan": "",
        "notes": "",
    }
    row.update(updates)
    tmp = tempfile.NamedTemporaryFile("w", newline="", suffix=".csv", delete=False, encoding="utf-8-sig")
    with tmp:
        writer = csv.DictWriter(tmp, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerow(row)
    return Path(tmp.name)


def run(path):
    return subprocess.run([sys.executable, str(SCRIPT), str(path)], capture_output=True, text=True)


def main():
    assert run(write_row(source_page_or_table="")).returncode != 0, "missing source_page_or_table should fail"
    assert run(write_row(effect_increment="")).returncode != 0, "missing effect increment should fail"
    assert run(write_row(data_origin="digitized_author_curve")).returncode != 0, "digitized primary should fail"
    assert run(write_row(outcome_type="COPD hospitalization", analysis_layer="sensitivity", include_primary="no")).returncode != 0, "secondary as sensitivity should fail"
    assert run(write_row(effect_measure="OR", sensitivity_plan="exclude_OR_derived")).returncode == 0, "clean OR row with sensitivity plan should pass"
    print("PASS test_clean_dataset")


if __name__ == "__main__":
    main()
