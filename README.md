# Burden of Proof Study Skill

This repository contains a Codex Skill for Burden of Proof (BoP) studies using MR-BRT meta-regression, BPRF, ROS and star-rating evidence grading.

## Scope

This is a BoP-only workflow. It supports systematic review, risk-outcome evidence mapping, clean model-ready dataset locking, MR-BRT / BoP modeling preparation, result registry control, validation, sensitivity-analysis organization and publication-package checks.

This Skill does not perform Mendelian randomization, GWAS instrument selection, IVW, MR-Egger, MR-PRESSO, STROBE-MR reporting or genetic causal inference. MR-BRT in this repository means meta-regression-Bayesian, regularized, trimmed, and is retained as the BoP modeling engine.

## Core gates

- Optional pre-phase: topic discovery plugin for candidate risk-outcome pairs
- Phase 0A: existing BoP / GBD duplicate check
- Phase 0B: reference BoP schema extraction
- Phase 0C: PECO and outcome hierarchy lock
- Phase 1: formal search/import/screening and source-channel audit
- Phase 1: duplicate hierarchy and clean model-ready dataset lock
- Phase 2: MR-BRT / BoP model preflight, official result registry and sensitivity checks
- Phase 3: publication package
- Phase 4: retrospective learning

## Required hard-stop deliverables

- `official_result_registry.csv`
- `source_channel_registry.csv`
- outcome hierarchy lock
- duplicate hierarchy audit
- clean model-ready dataset
- manual corrections override log when user corrections occur

Only `official_status = active_primary` results can enter the abstract and primary main-text claim. Exploratory, diagnostic and deprecated results cannot enter the abstract.

## Search-source rules

PubMed can often be handled directly. Embase and Web of Science usually require formal user exports or a documented limitation statement. AnySearch, web search and supplementary discovery cannot replace formal database search exports.

## Topic discovery boundary

The optional `topic_discovery_plugin` can generate candidate risk-outcome directions and a candidate topic matrix from broad disease or exposure areas. It cannot declare a topic suitable for BoP. Promising directions must still pass Phase 0A feasibility and duplicate checks before systematic review or modeling.

## Data-origin rules

Digitized author curves, author-curve-derived points, deprecated points and unapproved exploratory points cannot enter primary BPRF/ROS/star-rating calculations. Publication-ready tables must be separated from audit tables.

## Active validators

Validator scripts live in `scripts/`, with minimal tests in `tests/`. Active validators check formal search exports, clean datasets, source-channel PRISMA logic, manual correction propagation, official result registry, analysis layers, publication tables and digitized-primary contamination.

## Exposure plugins

The `references/exposure_plugins/` directory contains concise guidance for continuous air pollution, continuous diet, percent-energy diet, binary behavioral, ordinal violence and substance-use exposures.

## License

No open-source license has been selected yet. See `LICENSE_NOTICE.md`.
