# BoP core workflow

Use this workflow for every Burden of Proof project.

This workflow is BoP-only. It retains MR-BRT as the meta-regression engine and does not include Mendelian randomization, genetic instruments or STROBE-MR reporting.

1. Check existing BoP/GBD work before starting.
2. Extract the reference BoP paper schema before extracting new studies.
3. Lock PECO and outcome hierarchy.
4. Import formal database exports and assign `source_channel`.
5. Screen, full-text review and record exclusions.
6. Lock duplicate hierarchy.
7. Extract BoP-specific effect, exposure and bias-covariate fields.
8. Apply user manual corrections and verify downstream sync.
9. Lock clean model-ready dataset.
10. Run model preflight.
11. Run primary BoP and register official results.
12. Run sensitivity, heterogeneity and publication-bias checks.
13. Build publication package.
14. Finish with retrospective learning.

Do not skip gates because files exist. File existence is not scientific validation.
