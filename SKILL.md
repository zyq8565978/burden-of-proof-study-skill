---
name: burden-of-proof-study
description: Use when a project involves Burden of Proof, MR-BRT, BPRF, ROS, star rating, GBD-style risk-outcome evidence grading, conservative evidence strength, systematic review plus risk-function modeling, or optional candidate risk-outcome topic discovery before BoP feasibility checks.
---

# Burden of Proof Study

## Skill Scope

Use this Skill for Burden of Proof studies, MR-BRT/BoP meta-regression, BPRF, ROS, star rating, GBD-style risk-outcome evidence grading, conservative evidence strength assessment, and systematic review plus risk-function modeling.

This Skill does not perform Mendelian randomization analysis, GWAS instrument selection, IVW, MR-Egger, MR-PRESSO, STROBE-MR reporting, genetic causal inference, or individual-level genetic analysis. If the user wants Mendelian randomization, use a separate MR-specific workflow or skill.

## Core Rule

Start with evidence-to-model mapping, not modeling. Optional topic discovery may generate candidate risk-outcome pairs, but it cannot declare BoP feasibility. Do not run MR-BRT/BoP until the topic, reference schema, outcome hierarchy, duplicate hierarchy, source channels, manual corrections and clean model-ready dataset are locked.

## Optional Pre-Phase Module

Use `references/topic_discovery_plugin.md` only when the user asks to explore possible review topics from a broad disease, exposure or risk-factor area.

The topic discovery plugin may:

- generate candidate risk-outcome pairs;
- evaluate literature volume, direct reviews, recent competition, saturation and innovation space;
- output a candidate topic matrix;
- recommend 1-3 promising directions for review.

It must label recommendations only as `candidate`, `promising for review`, `requires BoP feasibility check`, `not suitable due to saturation` or `not suitable due to sparse evidence`. It must hand every promising direction to Phase 0A for formal BoP feasibility and duplicate checks.

## Required Phases

1. Phase 0A: existing BoP/GBD duplicate check.
2. Phase 0B: reference BoP schema extraction.
3. Phase 0C: outcome hierarchy lock.
4. Phase 1: formal search/import/screening with source channels.
5. Phase 1: duplicate hierarchy and clean model-ready dataset lock.
6. Phase 2: MR-BRT / BoP model preflight.
7. Phase 2: primary BoP with `official_result_registry.csv`.
8. Phase 2: prespecified BoP sensitivity analysis.
9. Phase 3: publication package.
10. Phase 4: retrospective learning.

## Hard Stops

Stop before continuing if any are missing:

- existing BoP/GBD duplicate check
- reference schema
- Embase/WoS formal export or limitation statement
- outcome hierarchy
- source-channel audit before PRISMA
- duplicate hierarchy
- clean dataset lock
- official result registry

No publication package without `official_result_registry.csv`. No PRISMA finalization without `source_channel_registry.csv`. No primary model lock if a primary row is missing `source_page_or_table`.

No topic discovery output may be treated as BoP feasibility approval. Phase 0A must still check exact BoP/GBD overlap, longitudinal evidence, extractable effect estimates, exposure standardization, outcome combinability, reference/TMREL definition and MR-BRT suitability.

Stop if the primary dataset contains digitized, author-curve-derived, deprecated or unapproved exploratory points.

AnySearch cannot be `formal_database`; it is only supplementary discovery. This Skill does not perform Mendelian randomization; MR-BRT is retained as the BoP meta-regression engine. Manual corrections must propagate downstream before clean dataset lock. File verification PASS does not equal scientific logic PASS.

Do not push GitHub or deploy the Skill before user approval.

## Exposure Plugins

Load only the relevant plugin:

- `references/exposure_plugins/air_pollution_continuous.md`
- `references/exposure_plugins/diet_continuous.md`
- `references/exposure_plugins/diet_percent_energy.md`
- `references/exposure_plugins/binary_behavioral_exposure.md`
- `references/exposure_plugins/ordinal_violence_exposure.md`
- `references/exposure_plugins/substance_use_exposure.md`

## Required References

Read as needed:

- `references/bop_core_workflow.md`
- `references/hard_rules.md`
- `references/result_layer_taxonomy.md`
- `references/official_result_registry.md`
- `references/manual_corrections_override_log.md`
- `references/source_channel_audit.md`
- `references/verification_levels.md`
- `references/human_chatgpt_codex_roles.md`
- `references/topic_discovery_plugin.md` when broad topic discovery is requested

## Validator Scripts

Before publication packaging, run relevant scripts in `scripts/`, especially `validate_formal_search_exports.py`, `validate_clean_dataset.py`, `validate_official_result_registry.py`, `validate_source_channel_prisma.py`, `validate_manual_corrections_sync.py`, `validate_analysis_layers.py` and `validate_publication_tables.py`.

## Reporting Checklists

Use PRISMA, GATHER where relevant, and the target journal checklist. STROBE-MR is outside this Skill because Mendelian randomization is not part of the active workflow.

## Human and Codex Roles

Human/ChatGPT handles topic feasibility, scientific judgment, outcome hierarchy approval, novelty positioning and official result approval. Codex handles execution: files, tables, scripts, model inputs, BoP runs, figures, checks and publication packaging.
