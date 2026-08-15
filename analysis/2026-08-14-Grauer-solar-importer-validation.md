# Stage 5 — Validation: Grauer Solar Importer FX Hedging Workbook

Date: 2026-08-14

Files reviewed (authoritative order):
- Workbook (named-input population / formulas): models/builds/2026-08-07-Grauer-solar-importer-model.xlsx (workbook populated per Stage 4 memo)
- Stage 2 specification: docs/specs/2026-07-30-Grauer-solar-importer-spec.md
- Stage 4 market-data memo: data/2026-08-07-Grauer-market-data.md
- Independent LLM output (Stage 5 Part 1): analysis/raw-llm-output.md

---

**Part 2 — Comparison table (LLM vs workbook)**

| Item | LLM value | Workbook / Stage 4 value | Match? | Notes |
|---|---:|---:|---:|---|
| FC_AMT (EUR) | 4,500,000.00 | 4,500,000.00 | Yes | Scenario constant |
| S0_in (USD/EUR) | 1.1535 | 1.1535 | Yes | ECB reference rate per Stage 4 |
| F0_in (USD/EUR) | 1.1695786019 | 1.1695786019 | Yes | CIP-implied forward (Stage 4) |
| R_USD | 0.0406 | 0.0406 | Yes | FRED DGS1 used in Stage 4 |
| R_FC | 0.0264828314 | 0.026482831368 (Stage 4) | Yes (rounding) | ECB 1-yr yield proxy |
| K_PUT | 1.1535 | 1.1535 | Yes | Near-spot strike retained |
| PREM_PUT | 0.0150 | 0.0150 | Yes | Scenario premium retained |
| T_DAYS | 365 | 365 | Yes | Scenario assumption |
| Forward proceeds (USD) | 5,263,103.71 | 5,263,103.71 | Yes | `FC_AMT * F0_in` |
| Money-market proceeds (USD) | 5,263,103.71 | 5,263,103.71 | Yes | CIP parity — numeric match |
| Put net-floor (USD) | 5,123,250.00 | 5,123,250.00 | Yes | `FC_AMT*(K_PUT) - FC_AMT*PREM_PUT` |

Summary: The independent LLM output matches the Stage 4 workbook values and the Stage 2 specification formulas after Stage 4 market-data population. The primary historical discrepancy — the Stage 2 placeholder forward `1.0900` — was replaced by the Stage 4 CIP-implied forward `1.1695786019`; the LLM used the Stage 4 values and therefore aligns with the workbook.

---

**Discrepancies and diagnosis**

- Discrepancy (spec -> Stage 4): Stage 2 placeholder forward `1.0900` vs Stage 4 CIP-implied `1.1695786019`. Diagnosis: Stage 2 used an illustrative placeholder; Stage 4 replaced placeholders with live-market inputs (spot and rates) and computed the forward via covered-interest parity (CIP). This is expected and documented in the Stage 4 memo.
- No discrepancy (workbook vs LLM numeric outputs): LLM used the Stage 4 inputs and reproduced the workbook calculations accurately.

---

**Hand verification — Forward hedge (locked proceeds)**

Inputs (Stage 4):
- `FC_AMT = 4,500,000 EUR`
- `F0_in = 1.1695786019 USD/EUR`

Calculation:
- USD_Forward = FC_AMT × F0_in
- USD_Forward = 4,500,000 × 1.1695786019 = 5,263,103.70855

Rounded reporting (workbook / LLM): $5,263,103.71 — confirmed.

---

**Hand verification — Money-market hedge (stepwise)**

Formulas (spec / workbook):
1. Borrow_FC = FC_AMT / (1 + R_FC × T_DAYS/360)
2. USD_Now = Borrow_FC × S0_in
3. USD_MM = USD_Now × (1 + R_USD × T_DAYS/360)

Inputs (Stage 4):
- `FC_AMT = 4,500,000`
- `S0_in = 1.1535`
- `R_FC = 0.026482831368` (Stage 4 memo)
- `R_USD = 0.0406`
- `T_DAYS/360 = 365/360 ≈ 1.0138888889`

Intermediate (hand arithmetic to show parity):
- Borrow_FC = 4,500,000 / (1 + 0.026482831368 × 1.0138888889)
- USD_Now = Borrow_FC × 1.1535
- USD_MM = USD_Now × (1 + 0.0406 × 1.0138888889)

Algebraic collapse (parity):
- USD_MM = FC_AMT × S0_in × (1 + R_USD × T/360) / (1 + R_FC × T/360)
- Substitute CIP-implied forward F0_in = S0_in × (1+R_USD*T/360)/(1+R_FC*T/360)
- Therefore USD_MM = FC_AMT × F0_in = 5,263,103.70855

Result (rounded): $5,263,103.71 — matches forward proceeds. Hand verification complete.

---

**Hand verification — One option outcome (long put)**

Inputs:
- `K_PUT = 1.1535`
- `PREM_PUT = 0.0150`
- `FC_AMT = 4,500,000`

Definition (workbook / spec):
- Net_Proceeds_Put = FC_AMT × max(S_T, K_PUT) − FC_AMT × PREM_PUT

Example scenario (EUR depreciates 5%):
- S_T = 0.95 × S0 = 0.95 × 1.1535 = 1.095825
- Since S_T < K_PUT, proceeds use strike: Gross = 4,500,000 × 1.1535 = 5,190,750.00
- Premium total = 4,500,000 × 0.0150 = 67,500.00
- Net_Proceeds_Put = 5,190,750.00 − 67,500.00 = 5,123,250.00

This matches the LLM numeric result and the workbook reported value (hand-checked).

---

**Retrospective — What the LLM got wrong or assumed, and spec improvements**

- Overall correctness: The independent LLM reproduced the workbook calculations accurately using the Stage 4 inputs and Stage 2 formulas. There are no material numeric errors in the LLM's Stage 5 Part 1 output.
- Potential LLM assumptions to flag:
  - The LLM treated `PREM_PUT` and `PREM_CALL` as per-unit USD costs applied to the full notional; this is correct per the spec but should be explicit in the spec language ("premium per EUR converted and paid upfront").
  - The LLM computed the call payoff for completeness but correctly noted a plain long call is not an appropriate hedge for a receivable; the spec should explicitly state which option legs are relevant (long put only for protecting a receivable) to avoid extraneous analyses.
  - The spec formula for `Net_Proceeds_Put = FC_AMT × max(S_T, K_PUT) − FC_AMT × PREM_PUT` is concise but could be misread; recommend adding the equivalent piecewise definition to clarify exercised vs expired outcomes:
    - If S_T < K_PUT: Net = FC_AMT × K_PUT − FC_AMT × PREM_PUT
    - If S_T ≥ K_PUT: Net = FC_AMT × S_T − FC_AMT × PREM_PUT

- Spec improvements recommended:
  1. Make explicit that premiums are quoted "USD per EUR" and are paid upfront on the full notional (or specify alternative premium settlement conventions).
  2. Clarify the directionality of option strikes and which option (put vs call) is relevant to a receivable to reduce misinterpretation from third parties or AI agents.
  3. Add a small numeric example in the specification illustrating put exercise and expiration arithmetic so that implementers and auditors have a canonical check-case.

---

**Conclusion / next steps**

- The LLM's Stage 5 Part 1 output aligns with the workbook (Stage 4 population) and the Stage 2 formulas after accounting for Stage 4 live inputs. Numbers checked: forward, money-market, and put outcomes — all confirmed.
- The LLM's Stage 5 Part 1 output aligns with the workbook (Stage 4 population) and the Stage 2 formulas after accounting for Stage 4 live inputs. Numbers checked: forward, money-market, and put outcomes — all confirmed.
- Prepared the CFO memo recommendation ([docs/decisions/2026-08-14-Grauer-solar-importer-hedge-recommendation.md](docs/decisions/2026-08-14-Grauer-solar-importer-hedge-recommendation.md)) and appended this Stage 5 action to `prompt-log.md`.
