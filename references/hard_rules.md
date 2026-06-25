# Hard rules

Stop if any required gate is missing:

- existing BoP/GBD duplicate check
- reference schema extraction
- outcome hierarchy lock
- Embase/WoS formal export or limitation statement
- source-channel audit before PRISMA
- duplicate hierarchy
- manual correction sync
- clean model-ready lock
- official result registry

Topic discovery is optional and cannot approve a BoP study. It can only produce candidate directions and must route promising topics to Phase 0A.

Do not apply ordinary narrative-review topic criteria directly as BoP feasibility criteria. BoP feasibility must check exact BoP/GBD overlap, enough longitudinal studies, extractable effect estimates, exposure standardization, outcome combinability, reference/TMREL definition and MR-BRT suitability.

No publication package without `official_result_registry.csv`.

No PRISMA finalization without `source_channel_registry.csv`.

No primary model lock if `source_page_or_table` is missing for a primary row.

AnySearch cannot be `formal_database`; it can only be supplementary discovery.

This Skill does not perform Mendelian randomization. Route any MR request to a separate MR workflow or skill.

MR-BRT is retained as the BoP meta-regression engine.

Manual corrections must propagate downstream before clean dataset lock.

Never treat a secondary outcome as a sensitivity analysis.

Never put digitized, author-curve-derived, deprecated or unapproved exploratory points into primary BPRF/ROS/star calculations.

BoP evidence grading must be based only on the locked BoP primary model and prespecified sensitivity analyses.

Never let `file_existence_verification` stand in for `scientific_logic_verification`.

Never push GitHub or deploy before user approval.
