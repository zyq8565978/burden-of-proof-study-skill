#!/usr/bin/env python
"""Validate official_result_registry.csv."""
import csv
import sys

REQUIRED_FIELDS = {
    "result_id",
    "project_id",
    "risk",
    "outcome",
    "analysis_layer",
    "official_status",
    "model_input_file",
    "model_setting",
    "reference_exposure",
    "bprf",
    "ros",
    "star_rating",
    "mean_rr_selected_level",
    "ui_lower",
    "ui_upper",
    "used_in_abstract",
    "used_in_main_text",
    "used_in_supplement",
    "reason_for_official_status",
    "superseded_by",
    "date_locked",
    "user_approved",
}

NON_ABSTRACT_STATUSES = {"exploratory", "exploratory_only", "diagnostic", "diagnostic_only", "deprecated"}


def norm(value):
    return (value or "").strip().lower()


def main(argv):
    if len(argv) != 2:
        print("usage: validate_official_result_registry.py <csv>")
        return 2
    failures = []
    with open(argv[1], newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        header = set(reader.fieldnames or [])
    missing = sorted(REQUIRED_FIELDS - header)
    if missing:
        failures.append("missing required fields: " + ", ".join(missing))
    active = []
    for i, row in enumerate(rows, start=2):
        status = norm(row.get("official_status"))
        if status == "active_primary":
            active.append((i, row))
            if norm(row.get("analysis_layer")) != "primary":
                failures.append(f"line {i}: active_primary must have analysis_layer=primary")
            if norm(row.get("user_approved")) != "yes":
                failures.append(f"line {i}: active_primary lacks user_approved=yes")
        if status != "active_primary" and norm(row.get("used_in_abstract")) == "yes":
            failures.append(f"line {i}: only active_primary can be used_in_abstract=yes")
        if status in NON_ABSTRACT_STATUSES and norm(row.get("used_in_abstract")) == "yes":
            failures.append(f"line {i}: {status} cannot be used_in_abstract=yes")
    if len(active) != 1:
        failures.append(f"registry must contain exactly one active_primary row, found {len(active)}")
    if failures:
        print("FAIL")
        print("blocking: yes")
        print("\n".join(failures))
        return 1
    print("PASS")
    print("blocking: no")
    print("reason: official result registry contains one approved active_primary result")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
