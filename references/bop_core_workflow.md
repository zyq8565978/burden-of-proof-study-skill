# BoP core workflow

Use this workflow for every Burden of Proof project.

This workflow is BoP-only. It retains MR-BRT as the meta-regression engine and does not include Mendelian randomization, genetic instruments or STROBE-MR reporting.

Optional pre-phase: when the user gives only a broad disease or exposure area, use `topic_discovery_plugin.md` to generate candidate risk-outcome pairs and a candidate topic matrix. Do not treat this as BoP feasibility approval.

1. Check existing BoP/GBD work before starting.
2. Confirm BoP feasibility: longitudinal evidence, extractable effect estimates, exposure harmonization, outcome combinability, reference/TMREL definition and MR-BRT suitability.
3. Extract the reference BoP paper schema before extracting new studies.
4. Lock PECO and outcome hierarchy.
5. Import formal database exports and assign `source_channel`.
6. Screen, full-text review and record exclusions.
7. Lock duplicate hierarchy.
8. Extract BoP-specific effect, exposure and bias-covariate fields.
9. Apply user manual corrections and verify downstream sync.
10. Lock clean model-ready dataset.
11. Run model preflight.
12. Run primary BoP and register official results.
13. Run sensitivity, heterogeneity and publication-bias checks.
14. Build publication package.
15. Finish with retrospective learning.

Do not skip gates because files exist. File existence is not scientific validation.
