#!/usr/bin/env python
"""Fail when manual corrections have not been propagated downstream."""
import csv
import sys

CRITICAL_FIELDS = {
    "sample_size",
    "sample_size_n",
    "effect_estimate",
    "ci_lower",
    "ci_upper",
    "effect_increment",
    "pmid",
    "doi",
    "pmid/doi",
    "source_page_or_table",
    "source_page/table",
}


def main(argv):
    if len(argv) != 2:
        print("usage: validate_manual_corrections_sync.py <csv>")
        return 2
    failures = []
    with open(argv[1], newline="", encoding="utf-8-sig") as f:
        for i, row in enumerate(csv.DictReader(f), start=2):
            updated = (row.get("downstream_files_updated") or "").strip().lower()
            verified = (row.get("verified_after_update") or "").strip().lower()
            file_list = (row.get("downstream_files_list") or "").strip()
            include_primary = (row.get("include_primary") or row.get("include_in_primary_linear_model") or "yes").strip().lower()
            study = row.get("study_id") or f"line {i}"
            field = (row.get("field_name") or "unknown field").strip()
            field_l = field.lower()
            if updated not in {"yes", "no"}:
                failures.append(f"{study}: {field} downstream_files_updated must be yes/no, found {updated or 'blank'}")
            if include_primary == "yes" and updated != "yes":
                failures.append(f"{study}: {field} primary manual correction not propagated downstream; downstream_files_updated={updated or 'blank'}")
            if field_l in CRITICAL_FIELDS and updated != "yes":
                failures.append(f"{study}: critical correction field {field} must be synchronized")
            if updated == "yes" and not file_list:
                failures.append(f"{study}: downstream_files_list is required when downstream_files_updated=yes")
            if updated == "yes" and verified != "yes":
                failures.append(f"{study}: verified_after_update must be yes after downstream sync")
    if failures:
        print("FAIL")
        print("blocking: yes")
        print("\n".join(failures))
        return 1
    print("PASS")
    print("blocking: no")
    print("reason: manual corrections are synchronized and verified")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
