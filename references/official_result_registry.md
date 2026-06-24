# Official result registry

Every project must maintain `official_result_registry.csv`.

Required fields:

`result_id, project_id, risk, outcome, analysis_layer, official_status, model_input_file, model_setting, reference_exposure, bprf, ros, star_rating, mean_rr_selected_level, ui_lower, ui_upper, used_in_abstract, used_in_main_text, used_in_supplement, reason_for_official_status, superseded_by, date_locked, user_approved`

Rules:

- Exactly one `active_primary` row is expected for each primary risk-outcome pair unless the user explicitly approves otherwise.
- `active_primary` must have `analysis_layer=primary`.
- Only `active_primary` can enter abstract and main primary results.
- `active_primary` is the only status allowed to have `used_in_abstract=yes`.
- If a result is replaced, set it to `superseded` and fill `superseded_by`.
- Exploratory, diagnostic and deprecated results cannot enter the abstract.
- Run `scripts/validate_official_result_registry.py` before manuscript or publication package assembly.
