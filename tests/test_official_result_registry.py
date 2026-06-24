import csv
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "validate_official_result_registry.py"
FIELDS = ["result_id", "official_status", "used_in_abstract", "user_approved"]


def run_rows(rows):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "registry.csv"
        with open(p, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(rows)
        return subprocess.run([sys.executable, str(SCRIPT), str(p)], text=True, capture_output=True)


def test_no_active_primary_fails():
    result = run_rows([{"result_id": "R1", "official_status": "exploratory_only", "used_in_abstract": "no", "user_approved": "no"}])
    assert result.returncode != 0


def test_multiple_active_primary_fails():
    result = run_rows([
        {"result_id": "R1", "official_status": "active_primary", "used_in_abstract": "yes", "user_approved": "yes"},
        {"result_id": "R2", "official_status": "active_primary", "used_in_abstract": "yes", "user_approved": "yes"},
    ])
    assert result.returncode != 0


if __name__ == "__main__":
    test_no_active_primary_fails()
    test_multiple_active_primary_fails()
    print("PASS test_official_result_registry")

