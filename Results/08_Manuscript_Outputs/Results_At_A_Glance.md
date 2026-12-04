# Results At A Glance — Top 10 Verified Findings

**Project:** Ethical AI Use in Software Production Systems: An Empirical Investigation of Implementation Gaps, Organisational Responsibilities, and Outsourcing Constraints in the Bangladeshi Software Industry  
**Valid Samples:** Survey `n = 114` (from 115 raw; 1 exact duplicate `BD-S025` excluded; sensitivity-verified at `n = 115`) | Interviews `n = 15` (`INT01`–`INT15`; provenance caveat: raw `SYN-` / `*_Synthetic` 1-sentence summaries).

1. **Universal, Large Importance–Implementation Gaps Across All Five Ethical Dimensions:**  
   Reported implementation trails perceived importance on every ethical dimension (`n = 114`, all paired Wilcoxon `p_holm < 1e-15`, rank-biserial `r = 0.944–0.991`, overall mean gap `= 1.35` on a 1–5 scale).
2. **Accountability & Human Oversight Has the Widest Gap (`M = 1.59`, `r = 0.991`):**  
   Perceived importance is very high (`M = 4.56`), yet reported implementation averages only `2.97`. Qualitative records link this to client–vendor decision splits (`INT02`), multi-vendor ambiguity (`INT08`), and reliance on individual developer discretion (`INT06`).
3. **Fairness & Non-Discrimination Has the Lowest Implementation (`M = 2.62`) and Second-Widest Gap (`M = 1.52`, `r = 0.983`):**  
   Even regulated Bank/FinTech practitioners note that security and privacy controls outpace fairness evaluation (`INT13`), while startups lack dedicated staff (`INT03`).
4. **Reliability, Safety & Security Is Highest in Both Importance (`M = 4.75`) and Implementation (`M = 3.75`), Yet Still Shows a Full 1.00-Point Gap:**  
   Existing QA and security reviews partially transfer to AI (`INT05`), but still miss AI-specific data and model risks (`Gap M = 1.00, r = 0.969`).
5. **Formal Organisational Guidance Strongly Corresponds to Narrower Gaps (`|r| = 0.613`, `p_holm = 4.31e-07`):**  
   Respondents in organisations with formal policies and/or training report substantially higher implementation (`|r| = 0.703`) and smaller gaps across all five ethical dimensions compared to those without formal guidance (excluding `Don't know`, `n = 10`).
6. **Structured AI Ethics Training Is the Strongest Differentiator of Implementation (`eps^2 = 0.357`, `p_holm = 2.83e-08`):**  
   Training level significantly differentiates gaps across all five dimensions (`H = 26.21, p_holm = 6.03e-05, eps^2 = 0.211`), yet regular formal training exists **only** in Enterprise/internal IT (`29.6%`) and in **0.0%** of Outsourcing and Product organisations.
7. **Outsourcing/Vendor Firms Lag Enterprise IT Sharply — Yet Product Organisations Show Equally Wide Gaps:**  
   Enterprise/internal IT (`n = 54`, `Mean Gap = 1.07`, `84.8%` formal guidance) outperforms both Outsourcing/vendor (`n = 32`, `Mean Gap = 1.52`, `28.1%` formal guidance) and Product organisations (`n = 26`, `Mean Gap = 1.67`, `20.8%` formal guidance) (`K-W H = 19.01, p_holm = 0.00052`).
8. **Organisational Maturity Dominates Individual Role, Experience, and AI-Use Context:**  
   No statistically significant gap differences were observed across professional roles (`n = 114`), years of experience (`n = 99`), or broad AI-use contexts (`AI-assisted` vs `AI-enabled product` vs `Both`, `n = 99`; all `p_holm >= 0.05`).
9. **Delivery Pressure (`21.9%`) and AI Evaluation Difficulty (`13.2%`) Top Reported Barriers:**  
   Project deadlines/delivery pressure (`25/114`), difficulty evaluating AI outputs/testing (`15/114`), and data privacy/security concerns (`14/114`) account for nearly half (`47.4%`) of all primary barriers, reinforced by `INT01`, `INT04`, `INT10`, and `INT11`.
10. **Distinct Structural Mechanisms Require Proportionate, Contract-Aware Controls (`15/15` interviews):**  
    Outsourcing barriers centre on narrow contracts, missing context, and blocked production monitoring (`INT01`, `INT07`, `INT15`), whereas startups struggle with informal governance and staffing (`INT03`, `INT06`). Pragmatic remedies include contractual ethical clauses, lightweight risk checklists, reusable QA templates, and a designated responsible-AI owner.
