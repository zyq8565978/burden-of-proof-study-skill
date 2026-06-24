# Manual corrections override log

Every user correction must be recorded in `manual_corrections_override_log.csv`.

Required fields:

`correction_id, study_id, field_name, old_value, corrected_value, correction_source, source_page_or_table, corrected_by, correction_date, downstream_files_updated, downstream_files_list, verified_after_update, notes`

Rules:

- User correction has higher priority than machine extraction.
- `downstream_files_updated` must be `yes` before clean model-ready lock.
- `downstream_files_list` must identify updated downstream files.
- `verified_after_update` must be `yes` after synchronization.
- Corrections to sample size, PMID/DOI, effect estimates, CI, effect increment or source page/table are blocking until synchronized.
- If a correction affects a model result, update `official_result_registry.csv`.
- Keep old value for audit rather than overwriting history silently.
- Run `scripts/validate_manual_corrections_sync.py` before any clean dataset lock.
