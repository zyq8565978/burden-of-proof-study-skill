import csv
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "validate_no_digitized_primary.py"


def write_csv(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["study_id", "analysis_layer", "data_origin", "include_in_primary"])
        writer.writeheader()
        writer.writerows(rows)


def test_digitized_primary_fails():
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "input.csv"
        write_csv(p, [{"study_id": "S1", "analysis_layer": "primary", "data_origin": "digitized_author_curve", "include_in_primary": "yes"}])
        result = subprocess.run([sys.executable, str(SCRIPT), str(p)], text=True, capture_output=True)
        assert result.returncode != 0
        assert "cannot be primary" in result.stdout


if __name__ == "__main__":
    test_digitized_primary_fails()
    print("PASS test_no_digitized_primary")

