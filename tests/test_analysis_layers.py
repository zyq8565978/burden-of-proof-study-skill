#!/usr/bin/env python
"""Tests for analysis-layer validation."""
import csv
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "validate_analysis_layers.py"


def write_rows(rows):
    tmp = tempfile.NamedTemporaryFile("w", newline="", suffix=".csv", delete=False, encoding="utf-8-sig")
    with tmp:
        writer = csv.DictWriter(tmp, fieldnames=["study_id", "outcome_type", "analysis_layer"])
        writer.writeheader()
        writer.writerows(rows)
    return Path(tmp.name)


def run(path):
    return subprocess.run([sys.executable, str(SCRIPT), str(path)], capture_output=True, text=True)


def main():
    bad = write_rows([{"study_id": "S1", "outcome_type": "COPD hospitalization", "analysis_layer": "prespecified_sensitivity"}])
    assert run(bad).returncode != 0, "secondary outcome as sensitivity should fail"

    good = write_rows([{"study_id": "S1", "outcome_type": "COPD hospitalization", "analysis_layer": "secondary"}])
    assert run(good).returncode == 0, "secondary outcome layer should pass"

    print("PASS test_analysis_layers")


if __name__ == "__main__":
    main()
