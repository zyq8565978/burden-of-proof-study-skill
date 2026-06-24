# Verification levels

Fresh verification has three layers.

1. `file_existence_verification`: required files exist and are readable.
2. `data_consistency_verification`: row counts, IDs, source pages, manual corrections and downstream tables agree.
3. `scientific_logic_verification`: outcome hierarchy, duplicate hierarchy, exposure definition, model eligibility and interpretation are coherent.

File existence PASS does not imply scientific logic PASS.

If scientific logic has WARNING or FAIL, stop before publication package unless the user explicitly approves continuation.

Scientific logic verification for this Skill covers BoP study design, MR-BRT/BoP modeling, result-layer status and publication packaging. Mendelian randomization logic is outside this Skill.
