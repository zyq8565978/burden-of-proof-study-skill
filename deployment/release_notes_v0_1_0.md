# Release notes v0.1.0

Deployment date: 2026-06-24

## Scope

This is the initial BoP-only local deployment candidate for the `burden-of-proof-study` Codex Skill.

## Included modules

- BoP workflow gates from existing BoP/GBD duplicate check through retrospective learning
- official result registry rules
- manual corrections override log rules
- source-channel audit rules
- three-level verification rules
- publication-ready versus audit-table separation
- PM2.5-COPD pressure-test case lessons

## Exposure plugins

- air pollution continuous exposure
- continuous diet exposure
- percent-energy diet exposure
- binary behavioral exposure
- ordinal violence exposure
- substance-use exposure

## Active validators

- `validate_no_digitized_primary.py`
- `validate_official_result_registry.py`
- `validate_source_channel_prisma.py`
- `validate_manual_corrections_sync.py`
- `validate_formal_search_exports.py`
- `validate_clean_dataset.py`
- `validate_publication_tables.py`
- `validate_analysis_layers.py`
- `validate_data_origin.py`
- `validate_required_files.py`

## Hard-stop gates

- no publication package without `official_result_registry.csv`
- no PRISMA finalization without `source_channel_registry.csv`
- no primary model lock if source pages/tables are missing
- no primary BPRF/ROS/star rating from digitized, deprecated or unapproved exploratory points
- no GitHub deployment without user approval

## Not included

- Mendelian randomization
- GWAS instrument selection
- IVW, MR-Egger or MR-PRESSO workflows
- STROBE-MR reporting
- formal Embase or Web of Science retrieval without user export or limitation statement
- copyrighted PDF redistribution
- automatic scientific topic approval

## Tested on

The PM2.5-COPD pressure-test case was used during local Skill validation. Legacy-project failures under stricter registry and clean-dataset gates are expected and are not Skill code failures.

## Commit hash

To be filled after Git commit.
