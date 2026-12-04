# Data Cleaning Summary

## Survey Dataset (`Survey_Raw.csv`)
- **Raw SHA-256 (verified untouched):** `59bb1e7fd2cc612d042b786c5d5852d7306f69f51e6d2881655cc64d9df40222`
- **Raw rows ingested:** 115
- **Malformed CSV rows repaired deterministically:** 36 (unquoted commas in `Organisational_guidance`)
- **Records excluded:** 1 (`BD-S025`, exact content duplicate of `BD-S010`)
- **Final valid survey sample:** **114** (sensitivity dataset retained at `n = 115`)
- **Missing values in valid sample (original 21 columns):** 0 (0.0%)
- **QC flags (retained):**
  - Uniform Importance across all 5 dimensions: 18
  - Uniform Implementation across all 5 dimensions: 5
  - Any dimension with Implementation > Importance (negative gap): 10

## Interview Dataset (`Interview_Raw.csv`)
- **Raw SHA-256 (verified untouched):** `7cb46ff5dfabe2ca7da8a3335fb0c15b908fe31097da6d37977ebedde034bb06`
- **Raw rows ingested:** 15
- **Records excluded:** 0
- **Final valid interview records:** **15** (pseudonymised `INT01`–`INT15`)
- **Outsourcing/Vendor participants:** 6 of 15
- **Provenance note:** Original IDs (`SYN-I01`–`SYN-I15`) and column headers (`*_Synthetic`) are documented in `cleaning_decisions.md` and carried into all downstream reports.
