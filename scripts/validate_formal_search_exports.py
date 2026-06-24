#!/usr/bin/env python
"""Validate formal database search exports for a BoP review."""
import csv
import sys


REQUIRED_DATABASES = {
    "pubmed": "PubMed",
    "embase": "Embase",
    "web of science": "Web of Science",
}


def norm(value):
    return (value or "").strip().lower()


def database_key(value):
    v = norm(value).replace("-", " ")
    if "pubmed" in v:
        return "pubmed"
    if "embase" in v:
        return "embase"
    if "web of science" in v or v == "wos" or "webofscience" in v:
        return "web of science"
    if "anysearch" in v:
        return "anysearch"
    if "google scholar" in v:
        return "google scholar"
    return v


def is_yes(value):
    return norm(value) in {"yes", "true", "1", "y"}


def has_value(value):
    return norm(value) not in {"", "na", "n/a", "not reported", "unknown", "none"}


def main(argv):
    if len(argv) != 2:
        print("usage: validate_formal_search_exports.py <search_log.csv>")
        return 2
    with open(argv[1], newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    failures = []
    warnings = []
    seen = {k: {"formal": False, "limitation": False} for k in REQUIRED_DATABASES}

    for i, row in enumerate(rows, start=2):
        db = database_key(row.get("database"))
        channel = norm(row.get("source_channel"))
        export_file = row.get("export_file")
        formal = is_yes(row.get("is_formal_database_export")) or (
            channel == "formal_database" and has_value(export_file)
        )
        limitation = has_value(row.get("limitation_statement"))

        if db in {"anysearch", "google scholar"}:
            if channel == "formal_database" or formal:
                failures.append(f"line {i}: {row.get('database')} cannot be treated as a formal database export")
            continue
        if db in seen:
            if formal:
                seen[db]["formal"] = True
            if limitation:
                seen[db]["limitation"] = True

    for key, label in REQUIRED_DATABASES.items():
        if seen[key]["formal"]:
            continue
        if key in {"embase", "web of science"} and seen[key]["limitation"]:
            warnings.append(f"{label}: no formal export, but limitation_statement is recorded")
            continue
        failures.append(f"{label}: missing formal export and missing limitation_statement")

    if failures:
        print("FAIL")
        print("blocking: yes")
        print("reason: " + "; ".join(failures))
        print("suggested_fix: provide formal PubMed/Embase/Web of Science exports or explicit Embase/WoS limitation statements; AnySearch can only be supplementary_discovery")
        return 1
    if warnings:
        print("WARNING")
        print("blocking: no")
        print("reason: " + "; ".join(warnings))
        print("suggested_fix: report database-access limitations transparently")
        return 0
    print("PASS")
    print("blocking: no")
    print("reason: formal PubMed, Embase and Web of Science exports are recorded")
    print("suggested_fix: none")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
