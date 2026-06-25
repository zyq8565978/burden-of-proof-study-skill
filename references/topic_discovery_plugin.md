# Topic discovery plugin

Use this optional plugin only before Phase 0A when the user provides a broad disease, exposure, risk-factor or outcome area and wants candidate review directions.

## Purpose

The plugin may:

- generate candidate risk-outcome pairs from a broad disease and exposure direction;
- estimate literature volume, direct review availability, recent competition, topic saturation and innovation space;
- produce a candidate topic matrix;
- recommend 1-3 directions that look promising for review;
- send recommended directions to BoP Phase 0A for formal feasibility and duplicate checks.

## Allowed output labels

Use only these labels:

- `candidate`
- `promising for review`
- `requires BoP feasibility check`
- `not suitable due to saturation`
- `not suitable due to sparse evidence`

Never write `suitable for BoP`, `BoP-ready`, `ready for MR-BRT`, or equivalent language from this plugin alone.

## Candidate topic matrix fields

Recommended fields:

- `candidate_id`
- `risk_or_exposure`
- `outcome`
- `population_scope`
- `likely_study_designs`
- `approximate_literature_volume`
- `direct_systematic_reviews_found`
- `recent_competition`
- `saturation_level`
- `innovation_space`
- `expected_longitudinal_evidence`
- `expected_effect_estimate_availability`
- `expected_exposure_harmonization`
- `expected_outcome_combinability`
- `topic_discovery_label`
- `rationale`
- `next_step`
- `notes`

## BoP feasibility remains Phase 0A

Every candidate that looks promising must still enter Phase 0A. Phase 0A must check at least:

- exact existing BoP or GBD risk-outcome pair overlap;
- enough longitudinal or otherwise BoP-eligible studies;
- extractable HR, RR, OR, IRR or other model-compatible effect estimates with uncertainty;
- exposure standardization or harmonization;
- outcome definition and whether outcomes can be combined;
- reference exposure or TMREL definition;
- MR-BRT suitability;
- whether human or ChatGPT deep research confirmation is still needed.

## Boundaries

Do not apply ordinary narrative-review topic selection standards directly to BoP. High publication volume or novelty is not enough. BoP requires evidence-to-model readiness.

Do not use informal search results as formal database evidence. AnySearch, web search or hand search may support topic discovery but cannot replace PubMed, Embase or Web of Science formal search in Phase 1.

Do not recommend modeling, BPRF, ROS or star-rating work from this plugin. Its endpoint is a candidate topic matrix and a handoff to Phase 0A.
