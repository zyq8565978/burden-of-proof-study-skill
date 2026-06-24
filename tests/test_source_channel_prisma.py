import csv
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "validate_source_channel_prisma.py"


def test_seed_and_outcome_expansion_mixed_fails():
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "source.csv"
        with open(p, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["record_id", "source_channel", "prisma_box"])
            writer.writeheader()
            writer.writerow({"record_id": "A", "source_channel": "seed_review_core", "prisma_box": "reference_review"})
            writer.writerow({"record_id": "B", "source_channel": "outcome_expansion", "prisma_box": "reference_review"})
        result = subprocess.run([sys.executable, str(SCRIPT), str(p)], text=True, capture_output=True)
        assert result.returncode != 0
        assert "mixes seed_review_core" in result.stdout


if __name__ == "__main__":
    test_seed_and_outcome_expansion_mixed_fails()
    print("PASS test_source_channel_prisma")

