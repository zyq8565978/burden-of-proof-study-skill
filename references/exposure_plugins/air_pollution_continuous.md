# Air pollution continuous exposure plugin

Use for long-term ambient pollutants such as PM2.5, NO2 or O3.

Required extraction fields:

- total ambient versus source-specific/indoor/household/occupational exposure
- effect estimate, CI, effect measure, increment and unit
- exposure window and time-varying/baseline status
- exposure model and spatial resolution
- mean, median, min, max, SD, IQR, Q1 and Q3 where available
- outcome ascertainment and ICD/registry/clinical definition
- smoking adjustment and co-pollutant adjustment
- source page/table

Rules:

- Do not judge nonlinear readiness only by category-specific HR/CI.
- Separate exposure support metrics from category dose-response points.
- Source-specific PM2.5 cannot enter total ambient PM2.5 primary model unless explicitly designed.
- Mendelian randomization is outside this BoP-only Skill; use a separate MR workflow if needed.
