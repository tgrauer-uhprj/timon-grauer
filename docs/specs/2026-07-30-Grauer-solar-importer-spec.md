# Problem Statement

The Treasury team must evaluate the foreign exchange exposure created by a EUR 4,500,000 receivable that will settle in one year. The receivable is denominated in euros, but the company operates and reports in U.S. dollars. The business consequence is that the dollar value of the receipt is uncertain at the time of settlement, creating transaction risk and affecting budgeting, cash planning, and profitability. The workbook must therefore frame the exposure clearly, quantify the economic effect of alternative hedging approaches, and support a defensible recommendation. Treasury needs a structured workbook that can model the forward hedge, money market hedge, and option hedge from a consistent set of assumptions and named inputs.

# Named-Range Contract

| Named Range | Placeholder Value | Units | Stage 4 Data Source | Description | Note |
|---|---:|---|---|---|---|
| FC_AMT | 4,500,000.00 | EUR | Treasury policy / scenario input | Euro receivable amount due in one year | Indicative placeholder — replaced with live market data during Stage 4. |
| S0_in | 1.0875 | EUR/USD | European Central Bank / market feed | Indicative spot rate | Indicative placeholder — replaced with live market data during Stage 4. |
| F0_in | 1.0900 | EUR/USD | Broker forward quotes | Indicative forward rate for one-year settlement | Indicative placeholder — replaced with live market data during Stage 4. |
| R_USD | 0.0500 | Annual rate | Federal Reserve H.15 | U.S. dollar annual interest rate | Indicative placeholder — replaced with live market data during Stage 4. |
| R_FC | 0.0400 | Annual rate | European Central Bank | Euro annual interest rate | Indicative placeholder — replaced with live market data during Stage 4. |
| K_PUT | 1.0800 | EUR/USD | Exchange option market | Put option strike rate | Indicative placeholder — replaced with live market data during Stage 4. |
| K_CALL | 1.0900 | EUR/USD | Exchange option market | Call option strike rate | Indicative placeholder — replaced with live market data during Stage 4. |
| PREM_PUT | 0.0150 | Premium per unit | Exchange option market | Put option premium | Indicative placeholder — replaced with live market data during Stage 4. |
| PREM_CALL | 0.0180 | Premium per unit | Exchange option market | Call option premium | Indicative placeholder — replaced with live market data during Stage 4. |
| T_DAYS | 365 | Days | Treasury convention | Settlement horizon in days | Indicative placeholder — replaced with live market data during Stage 4. |

# Workbook Architecture

The workbook should contain eight worksheets with a clear flow of information from assumptions to outputs.

- Cover: Introduces the assignment, the scenario, and the purpose of the workbook for Treasury review.
- Legend / Key: Explains the naming convention, worksheet roles, and the meaning of each output field.
- Inputs: Centralizes all named ranges, policy assumptions, market placeholders, and scenario parameters.
- Forward Hedge: Calculates the dollar proceeds under a forward contract and presents the resulting hedge outcome.
- Money Market Hedge: Calculates the euro borrowing need, the dollar conversion at spot, and the final dollar proceeds under the money market approach.
- Option Hedge: Calculates proceeds under both a put and a call structure, including premium cost and payoff logic.
- Sensitivity: Evaluates hedge outcomes across a range of ending spot rates and produces comparison results.
- Notes & Assumptions: Records methodology, conventions, and limitations so the workbook can be audited by another analyst.

Information should flow from Inputs into each hedge worksheet, then into Sensitivity, and finally into the summary outputs. No worksheet should depend on manual overrides once the formulas are built.

# Assumptions & Constraints

The model should use an ACT/360 convention for all time-period calculations. Annual interest rates should be applied on a proportional basis for the settlement horizon. Transaction costs should be assumed to be zero unless a policy assumption is explicitly added later. Covered interest parity should be treated as the benchmark relationship between spot, forward, and interest rates; the workbook should show that the forward hedge and money market hedge should be economically consistent under the stated assumptions. Option premiums should be treated as upfront costs that reduce net proceeds. All market inputs are placeholders at this stage and must be replaced with live Stage 4 data. The workbook should assume formulas only; no manual outputs should be embedded in the model.

# Calculation Flow

Forward hedge

USD_Forward = FC_AMT × F0_in

Money-market hedge

Step 1

Borrow_FC = FC_AMT / (1 + R_FC × T_DAYS / 360)

Step 2

USD_Now = Borrow_FC × S0_in

Step 3

USD_MM = USD_Now × (1 + R_USD × T_DAYS / 360)

Parity validation

F_implied = S0_in × (1 + R_USD × T_DAYS / 360) / (1 + R_FC × T_DAYS / 360)

The forward proceeds and money market proceeds should be approximately equal under covered interest rate parity because the two methods are economically equivalent when the market is arbitrage-free. Any meaningful difference should be interpreted as a modeling or input issue.

Option hedge

Put Option

Net_Proceeds_Put = FC_AMT × max(S_T, K_PUT) − FC_AMT × PREM_PUT

If S_T is below K_PUT, the option is exercised and establishes a minimum exchange rate. If S_T exceeds K_PUT, the option expires worthless and euros are converted at market, less the premium.

Call Option

If a call option strategy is modeled, the workbook should calculate the premium, exercise decision, payoff, and net proceeds using named-range notation only. The model should automatically determine whether exercising the option or transacting at the prevailing market rate produces the appropriate outcome.

# Sensitivity Analysis

The sensitivity analysis should evaluate an ending spot rate, S_T, ranging from 95% to 105% of S0_in in 1% increments. The workbook should compare the dollar proceeds for Forward, Money Market, Option, and Unhedged outcomes at each scenario. The sensitivity section should produce a comparison chart that shows how each hedge performs across the rate path and highlight the trade-off between certainty and upside participation. This analysis should provide management insight into which hedge structure is most resilient under adverse exchange-rate moves and where the option strategy offers flexibility.

# Validation Rules

The workbook should pass the following audit checklist:

- Forward proceeds ≈ Money Market proceeds
- Covered Interest Rate Parity is respected by the formulas
- No #VALUE!
- No #DIV/0!
- No #REF!
- No circular references
- Every output uses formulas
- No hard-coded outputs
- All named-range formulas must reference named ranges only and contain no direct cell references.
- Sensitivity updates automatically
- Named ranges resolve correctly
- Model produces consistent results

# Outputs

The workbook should generate the following outputs for Treasury review:

- Executive Summary: a concise explanation of the exposure and the recommended direction of analysis
- Forward proceeds: the dollar value under the forward hedge
- Money Market proceeds: the dollar value under the money market hedge
- Option proceeds: the dollar value under the option hedge structure
- Unhedged proceeds: the dollar value without any hedge
- Preliminary hedge recommendation based on the modeled comparison of Forward, Money Market, Option, and Unhedged outcomes
- Sensitivity table: a scenario-based comparison across the rate range
- Comparison chart: a visual summary of hedge performance
- Validation summary: confirmation that the workbook passes the audit checklist

This specification is intentionally platform-independent so the workbook can be implemented consistently by either a human analyst or an AI during Stage 3.
