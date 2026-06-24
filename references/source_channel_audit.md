# Source-channel audit

Every bibliographic record must include `source_channel`.

Allowed values:

- `formal_database`
- `seed_review_core`
- `reference_checking`
- `outcome_expansion`
- `hand_search`
- `supplementary_discovery`

PRISMA rules:

- Do not mix `seed_review_core` with `outcome_expansion`.
- If a seed review is named, count its core inherited records separately from hand-search or outcome-expansion records.
- `supplementary_discovery` may identify candidates but cannot replace formal PubMed/Embase/Web of Science search.
- AnySearch cannot be labeled `formal_database`.
- Park-style seed review records must be separated from later outcome-expansion records such as hospitalization-only additions.
- Run `scripts/validate_source_channel_prisma.py` before final PRISMA figure generation.
