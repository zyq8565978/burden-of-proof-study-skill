#!/usr/bin/env python
"""Validate primary clean model-ready datasets for BoP modeling."""
import csv
import sys


BAD_PRIMARY_ORIGINS = {
    "digitized_author_curve",
    "deprecated",
    "exploratory",
    "author_curve_derived",
}

BAD_PRIMARY_LAYERS = {"exploratory", "diagnostic", "deprecated"}
SECONDARY_HINTS = {"hospitalization", "hospitalisation", "mortality", "exacerbation", "chronic bronchitis"}
MISSING = {"", "na", "n/a", "not reported", "unknown", "none", "null"}


def norm(value):
    return (value or "").strip().lower()


def val(row, *names):
    for name in names:
        if name in row and norm(row.get(name)) not in MISSING:
            return row.get(name)
    return ""


def has_value(row, *names):
    return norm(val(row, *names)) not in MISSING


def include_primary(row):
    if "include_primary" in row:
        return norm(row.get("include_primary")) == "yes"
    if "include_in_primary_linear_model" in row:
        return norm(row.get("include_in_primary_linear_model")) == "yes"
    return True


def main(argv):
    if len(argv) != 2:
        print("usage: validate_clean_dataset.py <model_ready.csv>")
        return 2
    with open(argv[1], newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    failures = []
    warnings = []
    for i, row in enumerate(rows, start=2):
        study = val(row, "study_id") or f"line {i}"
        outcome = norm(val(row, "outcome_type", "outcome", "outcome_pool"))
        layer = norm(val(row, "analysis_layer")) or ("primary" if include_primary(row) else "")
        origin = norm(val(row, "data_origin")) or "not_reported"
        measure = norm(val(row, "effect_measure", "effect_measure_type"))

        if any(h in outcome for h in SECONDARY_HINTS) and layer == "sensitivity":
            failures.append(f"{study}: secondary outcome is mislabeled as sensitivity")

        if not include_primary(row):
            continue

        for label, names in {
            "study_id": ("study_id",),
            "effect_estimate": ("effect_estimate",),
            "ci_lower": ("ci_lower",),
            "ci_upper": ("ci_upper",),
            "effect_increment": ("effect_increment",),
            "effect_increment_unit": ("effect_increment_unit", "unit_of_effect"),
            "source_page_or_table": ("source_page_or_table", "source_page/table"),
            "exposure_window": ("exposure_window",),
        }.items():
            if not has_value(row, *names):
                failures.append(f"{study}: include_primary=yes missing {label}")

        if not (has_value(row, "pmid_or_doi") or has_value(row, "pmid") or has_value(row, "doi")):
            failures.append(f"{study}: include_primary=yes lacks PMID or DOI")
        if origin in BAD_PRIMARY_ORIGINS:
            failures.append(f"{study}: primary row has prohibited data_origin={origin}")
        if layer in BAD_PRIMARY_LAYERS:
            failures.append(f"{study}: primary row has prohibited analysis_layer={layer}")
        if measure == "or":
            plan = norm(val(row, "sensitivity_plan", "notes"))
            if "exclude_or" not in plan and "exclude or" not in plan and "or-derived" not in plan:
                failures.append(f"{study}: OR-derived primary estimate requires exclude_OR_derived sensitivity plan")
        if origin == "not_reported":
            warnings.append(f"{study}: data_origin not reported; future clean locks should use controlled data_origin")

    if failures:
        print("FAIL")
        print("blocking: yes")
        print("reason: " + "; ".join(failures))
        if warnings:
            print("warnings: " + "; ".join(warnings))
        print("suggested_fix: complete source traceability, effect fields, identifiers and remove digitized/deprecated/exploratory primary rows")
        return 1
    if warnings:
        print("WARNING")
        print("blocking: no")
        print("reason: " + "; ".join(warnings))
        print("suggested_fix: add controlled data_origin before future clean model-ready locks")
        return 0
    print("PASS")
    print("blocking: no")
    print("reason: clean model-ready dataset satisfies required primary-row fields")
    print("suggested_fix: none")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
