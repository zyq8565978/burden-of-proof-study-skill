import csv
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "validate_analysis_layers.py"


def test_secondary_outcome_labeled_sensitivity_fails():
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "layers.csv"
        with open(p, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["study_id", "outcome_type", "analysis_layer"])
            writer.writeheader()
            writer.writerow({"study_id": "HOSP1", "outcome_type": "COPD hospitalization", "analysis_layer": "sensitivity"})
        result = subprocess.run([sys.executable, str(SCRIPT), str(p)], text=True, capture_output=True)
        assert result.returncode != 0
        assert "secondary outcome" in result.stdout


if __name__ == "__main__":
    test_secondary_outcome_labeled_sensitivity_fails()
    print("PASS test_secondary_not_sensitivity")

