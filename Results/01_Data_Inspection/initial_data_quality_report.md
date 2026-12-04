# Initial Data Quality & Structure Report

**Generated from unmodified raw datasets:**
- Survey: `Dataset/rowdata/Survey_Raw.csv` (SHA-256: `59bb1e7fd2cc612d...`)
- Interview: `Dataset/rowdata/Interview_Raw.csv` (SHA-256: `7cb46ff5dfabe2ca...`)

---

## 1. Executive Summary of Actual Dataset Dimensions

| Dataset | Reported Size | Actual Data Rows | Columns | Missing Cells | Malformed CSV Rows | Exact Duplicates | Content Duplicates (excl. ID) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Survey (`Survey_Raw.csv`) | 115 | 115 | 21 | 0 | 36 | 0 | 1 (pair: BD-S010, BD-S025) |
| Interview (`Interview_Raw.csv`) | 15 | 15 | 7 | 0 | 0 | 0 | 0 |

---

## 2. Critical Data Quality & Provenance Findings

### Finding A — Unquoted Commas in `Survey_Raw.csv` (36 rows)
- Standard `pandas.read_csv()` fails at line 29 (`BD-S028`) with `Expected 21 fields, saw 22`.
- Exactly **36 of 115 rows** (all within `BD-S028`–`BD-S100`) have 22 fields because `Organisational_guidance` contains unquoted commas (`Yes, formal policies only`, `Yes, training only`, `Yes, both formal policies and training`).
- Every single one of the 36 malformed rows matches the exact pattern `field[19] == "Yes"` and `field[20].startswith(" ")`. Rejoining `field[19] + "," + field[20]` deterministically restores all 115 rows to 21 valid columns without modifying the raw file.

### Finding B — Three Distinct Coding Regimes Inside `Survey_Raw.csv`
Inspection reveals three structurally distinct waves/blocks concatenated into `Survey_Raw.csv`:
1. **Block 1 (`BD-S001`–`BD-S025`, n=25):** Uses shorter role labels (`Software Developer`, `QA/Test Engineer`, etc.), numeric headcount bands, un-prefixed `Organisational_guidance` (`No formal guidance`, `Formal policies only`, etc.), and **15 rows** where `AI_use_context` lists specific SDLC stages (e.g., `Software testing and quality assurance`, `Code generation and programming assistance`) rather than the 3 broad AI-use contexts.
2. **Block 2 (`BD-S026`–`BD-S100`, n=75):** Uses longer slash-separated role labels (`Software Developer / Software Engineer`, etc.), 3 broad `AI_use_context` categories, numeric headcount bands (`1–10` to `More than 500`), and `Yes, ...` / `No` / `I do not know` for `Organisational_guidance`.
3. **Block 3 (`BD-S101`–`BD-S115`, n=15):** Uses shorter role labels, **incompatible `Experience` bands** (`Less than 2 years`, `2–5 years`, `3–5 years`, `6–10 years`, `More than 10 years`), **qualitative `Organisation_size` labels** (`Small`, `Medium`, `Large`, `Very large`), distinct `Organisational_guidance` labels (`Informal team guidance`, `Formal written policy`, `No known policy`), and shorter `Main_barrier` labels.

### Finding C — Content-Duplicate Pair in `Survey_Raw.csv`
- `BD-S010` and `BD-S025` are **100% identical across all 20 content columns** (Role, Experience, Sector, Size, Type, AI frequency, AI context, all 10 Likert items, Main barrier, Organisational guidance, and AI ethics training). Only `Response_ID` differs.

### Finding D — Provenance Flag on `Interview_Raw.csv` (`SYN-` IDs & `*_Synthetic` Columns)
- All 15 interview IDs are prefixed `SYN-I01` through `SYN-I15`.
- The two text columns are explicitly named `Illustrative_Insight_Synthetic` and `Recommendation_Synthetic`.
- Each record contains a single 1-sentence illustrative insight (10–14 words) and a single 1-sentence recommendation (6–11 words), rather than full verbatim interview transcripts.
- **Implication:** Per research integrity standards, these records must be verified by the researcher before claiming they represent verbatim empirical interview transcripts from human participants.

### Finding E — Absent Questionnaire Constructs (Instrument Limitations)
Neither raw CSV contains columns for:
- Consent status or eligibility screening.
- Timestamps or completion duration.
- Specific AI tool names (e.g., Copilot, ChatGPT, Claude).
- Direct role-by-role organisational responsibility allocation matrix (survey only captures `Accountability` importance/implementation Likert scores and `Unclear accountability and responsibility` as a barrier).
- Free-text open-ended survey responses.
- Direct indicators of access to client requirements or deployment environments in the survey (these appear in the interview records).
- "Not applicable" response options (Likert items contain only integers 1–5; `Organisational_guidance` contains `I do not know`, n=10, which will be treated as uncertainty rather than absence).

### Finding F — Straight-Lining, Likert Validity, and PII Check
- **Likert validity:** All 10 Likert columns (`Importance_*` and `Implementation_*`) contain 0 missing values and 0 out-of-range values (100% valid integers in `[1, 5]`).
- **Straight-lining:**
  - All 10 Likert items identical: **0** respondents.
  - All 5 Importance items identical: **18** respondents (17 rated all five dimensions as `5`, which is plausible ceiling endorsement rather than careless responding).
  - All 5 Implementation items identical: **5** respondents.
- **PII check:** No email addresses, phone numbers, personal names, or company names were detected in either file.

---

## 3. Representative Records (Protected / De-identified)

### Survey (one record from each coding regime)
| Response_ID | Role | Experience | Organisation_size | Organisation_type | AI_use_context | Organisational_guidance |
| --- | --- | --- | --- | --- | --- | --- |
| BD-S001 | Software Developer | 1–3 years | 201–500 | Outsourcing/vendor | AI-assisted development | No formal guidance |
| BD-S028 | Software Developer / Software Engineer | Less than 1 year | More than 500 | Product organisation | AI-enabled product development | Yes, training only |
| BD-S101 | Software Developer | 2–5 years | Medium | Outsourcing/vendor | AI-assisted development | Informal team guidance |

### Interview (first 3 records)
| Interview_ID | Participant_Profile | Organisation_Sector | Primary_Theme | Secondary_Theme | Illustrative_Insight_Synthetic | Recommendation_Synthetic |
| --- | --- | --- | --- | --- | --- | --- |
| SYN-I01 | Software Developer | Outsourcing company | Limited client context | Deadline pressure | Developers may implement assigned features without knowing the complete product context. | Include ethical requirements and escalation contacts in project specifications. |
| SYN-I02 | Senior Software Engineer | Outsourcing company | Distributed responsibility | Client-vendor boundary | The client controls product decisions while the vendor performs implementation. | Define ethical responsibilities between client and vendor. |
| SYN-I03 | AI/ML Engineer | Product startup | Resource constraints | Insufficient validation | Small teams may lack dedicated staff for fairness and explainability checks. | Introduce lightweight risk-based validation checklists. |

---

## 4. Cleaning Decisions Requiring Researcher Approval

Before executing `02_clean_data.py` and downstream analyses, please confirm the following decisions:

1. **Unquoted-comma repair (36 survey rows):** Rejoin `field[19] + "," + field[20]` in memory during cleaning while leaving `Survey_Raw.csv` untouched. *(Recommended: Approve — deterministic, lossless.)*
2. **Content-duplicate handling (`BD-S010` & `BD-S025`):** Exclude `BD-S025` as a duplicate submission (yielding `n=114`) OR retain both (yielding `n=115`)? *(Recommended: Exclude `BD-S025`, log in `survey_exclusion_log.csv`, and run sensitivity check.)*
3. **Survey Block 3 (`BD-S101`–`BD-S115`, n=15) harmonisation:**
   - Retain all 15 rows in core Likert analyses, harmonising `Role`, `Organisation_sector`, `Organisational_guidance`, and `Main_barrier` into canonical categories while keeping original columns.
   - Keep qualitative `Organisation_size` (`Small`/`Medium`/`Large`/`Very large`) and overlapping `Experience` bands (`2–5`, `3–5`, `6–10`) **separate** from the numeric bands (no arbitrary recoding) unless you specify an explicit mapping. *(Recommended: Preserve separate or use sensitivity-checked coarse bands.)*
4. **Straight-lining (`n=18` uniform Importance, `n=5` uniform Implementation, `n=0` uniform across all 10):** Flag in cleaned dataset without excluding, since ceiling ratings on ethical importance are substantively plausible. *(Recommended: Retain & flag.)*
5. **Interview dataset (`Interview_Raw.csv`, `SYN-I01`–`SYN-I15`):** Proceed with analysing `Interview_Raw.csv` as provided (pseudonymised as `INT01`–`INT15` while transparently documenting the `SYN-` / `_Synthetic` provenance caveat in all outputs), OR pause so you can supply non-synthetic verbatim interview transcripts?
