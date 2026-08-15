# CFO Memo — FX Hedge Recommendation

Date: 2026-08-14
To: Chief Financial Officer
From: Treasury (analysis)
Subject: Hedge recommendation for EUR 4,500,000 receivable (one-year settlement)

**A. Exposure Summary**
- Exposure: EUR 4,500,000 receivable due in one year; firm reports in USD.
- Reporting risk: USD proceeds from the EUR receipt are uncertain and subject to FX movements between today and settlement.
- Stage 4 market inputs: `S0_in = 1.1535 USD/EUR`, `R_USD = 4.06%`, `R_FC = 2.648%` (ECB 1-yr proxy), `T_DAYS = 365`.

**B. Hedge Outcomes (numeric highlights)**
- Forward hedge (lock): USD proceeds = `FC_AMT × F0_in` = 4,500,000 × 1.1695786019 = **$5,263,103.71** (fixed)
- Money-market hedge (economic equivalent): **$5,263,103.71** (matches forward by CIP)
- Long put (protective floor; premium paid upfront):
  - Strike = 1.1535, Premium = 0.0150 USD/EUR
  - Guaranteed floor (after premium) = `FC_AMT × (K_PUT − PREM_PUT)` = 4,500,000 × 1.1385 = **$5,123,250.00**
  - Upside participation: If EUR strengthens above strike, net proceeds = `FC_AMT × (S_T − PREM_PUT)` (example at +5% S_T → $5,382,787.50)

**C. Sensitivity Interpretation**
- Under modest EUR depreciation (−5%):
  - Unhedged proceeds ≈ $4.93M; put provides floor ≈ $5.12M; forward locks ≈ $5.26M.
- Under modest EUR appreciation (+5%):
  - Unhedged proceeds ≈ $5.45M; put nets ≈ $5.38M (after premium); forward remains at $5.26M.
- Trade-offs:
  - Forward/money-market: eliminate FX risk and provide the highest guaranteed USD outcome here (given current market inputs).
  - Put option: provides downside protection while allowing upside participation but yields a lower guaranteed floor than the forward (premium reduces the floor).

**D. Recommendation**
- Execute a one-year forward hedge on the EUR 4,500,000 receivable to lock USD proceeds at **$5,263,103.71**. Rationale:
  1. The forward provides the highest guaranteed USD outcome compared to the protective put after accounting for the premium.
  2. The company’s primary objective (per the specification) is to manage transaction risk and provide certainty for cash planning and budgeting; the forward best meets that need.
  3. Operational simplicity: a forward contract is straightforward to execute and administratively simpler than the money-market hedge.

Alternative: If management values upside participation and is willing to accept a lower guaranteed USD floor, purchase the put (strike = spot, premium = 0.0150), which yields a floor of **$5,123,250** and preserves upside after paying the premium.

**E. Executive Justification**
- The Stage 4 population shows a CIP-implied forward of 1.1695786019; given the current spot and interest-rate environment, the forward represents the market-implied cost of hedging and results in a higher guaranteed USD cash conversion than buying a protective put at the stated premium.
- For a company prioritizing budget certainty and minimizing downside risk to USD cash flows, the forward hedge is the most defensible and cost-effective choice in this scenario.
- If strategic objectives shift to retain upside exposure (for instance to capture expected EUR appreciation), the put is a credible alternative but requires acceptance of a lower guaranteed outcome net of premium.

Please let me know if you want (a) the full sensitivity table (95%–105% of spot, 1% steps) exported as CSV, (b) a chart of hedge performance, or (c) an execution plan and counterparty list for the forward trade.
