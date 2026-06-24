#!/usr/bin/env python
"""Validate source_channel values and flag PRISMA channel mixing."""
import csv
import sys
from collections import defaultdict

ALLOWED = {
    "formal_database",
    "seed_review_core",
    "reference_checking",
    "outcome_expansion",
    "hand_search",
    "supplementary_discovery",
}


def main(argv):
    if len(argv) != 2:
        print("usage: validate_source_channel_prisma.py <csv>")
        return 2
    failures = []
    boxes = defaultdict(set)
    with open(argv[1], newline="", encoding="utf-8-sig") as f:
        for i, row in enumerate(csv.DictReader(f), start=2):
            ch = (row.get("source_channel") or "").strip()
            db = (row.get("database") or "").strip().lower()
            box = (row.get("included_in_prisma_box") or row.get("prisma_box") or row.get("count_group") or "").strip() or f"line_{i}"
            seed_core = (row.get("seed_review_core_yes_no") or "").strip().lower()
            outcome_expansion = (row.get("outcome_expansion_yes_no") or "").strip().lower()
            if ch not in ALLOWED:
                failures.append(f"line {i}: invalid source_channel={ch}")
            if "anysearch" in db and ch == "formal_database":
                failures.append(f"line {i}: AnySearch cannot be source_channel=formal_database")
            if seed_core == "yes" and ch != "seed_review_core":
                failures.append(f"line {i}: seed_review_core_yes_no=yes requires source_channel=seed_review_core")
            if outcome_expansion == "yes" and ch == "seed_review_core":
                failures.append(f"line {i}: outcome_expansion records cannot be counted as seed_review_core")
            boxes[box].add(ch)
    for box, channels in boxes.items():
        if "seed_review_core" in channels and "outcome_expansion" in channels:
            failures.append(f"PRISMA box '{box}' mixes seed_review_core and outcome_expansion")
    if failures:
        print("FAIL")
        print("blocking: yes")
        print("\n".join(failures))
        return 1
    print("PASS")
    print("blocking: no")
    print("reason: source-channel registry does not conflate seed review and outcome expansion")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
