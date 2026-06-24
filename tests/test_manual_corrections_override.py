import csv
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "validate_manual_corrections_sync.py"


def test_unsynced_manual_correction_fails():
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "manual.csv"
        with open(p, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["study_id", "field_name", "downstream_files_updated"])
            writer.writeheader()
            writer.writerow({"study_id": "Zhang2026", "field_name": "sample_size_n", "downstream_files_updated": "no"})
        result = subprocess.run([sys.executable, str(SCRIPT), str(p)], text=True, capture_output=True)
        assert result.returncode != 0
        assert "downstream_files_updated" in result.stdout


if __name__ == "__main__":
    test_unsynced_manual_correction_fails()
    print("PASS test_manual_corrections_override")

