# Result layer taxonomy

Every result row must include `analysis_layer` and `official_status`.

Allowed `analysis_layer`:

- `primary`
- `prespecified_sensitivity`
- `secondary`
- `subgroup`
- `diagnostic`
- `exploratory`
- `deprecated`
- `background`

Allowed `official_status`:

- `active_primary`
- `active_secondary`
- `active_supplement`
- `superseded`
- `exploratory_only`
- `diagnostic_only`
- `deprecated`

Only `active_primary` can enter the abstract and primary main-text claim. Exploratory, diagnostic and deprecated results cannot enter the abstract.

BoP evidence grading must be based on the locked BoP primary model and prespecified sensitivity analyses. Mendelian randomization results are outside this Skill and cannot be registered as BoP official results by this taxonomy.
