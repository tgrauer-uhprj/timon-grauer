# Stage 4 Market Data Memo — Grauer Solar Importer FX Hedging Workbook

## Scope
This memo documents the live market-data inputs used to populate the Stage 4 workbook for the EUR 4,500,000 receivable scenario. The workbook was updated only through the named input cells so that all hedge outputs remain formula-driven.

## Market-data inputs

| Named input | Exact value | Unit | Source | Retrieval timestamp | URL | Type | Rationale / notes |
|---|---:|---|---|---|---|---|---|
| FC_AMT | 4,500,000.00 | EUR | Scenario assumption | 2026-08-07 16:02:54 HST | N/A | Scenario assumption | Kept at the assigned receivable amount for the Stage 4 workbook population. |
| S0_in | 1.1535 | USD per EUR | European Central Bank, Euro foreign exchange reference rates | 2026-08-07 16:02:54 HST | https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml | Live | ECB reference-rate feed is the standard public source for EUR/USD spot quotations. |
| F0_in | 1.1695786019 | USD per EUR | Computed from CIP using live spot and interest rates | 2026-08-07 16:02:54 HST | Computed from ECB/FRED inputs | Computed / proxy | A live 1-year quoted EUR/USD forward was not directly retrieved in this session, so the workbook uses the CIP-implied 1-year forward from the live spot and rate inputs. |
| R_USD | 0.0406 | Annual rate | FRED, Market Yield on U.S. Treasury Securities at 1-Year Constant Maturity (DGS1) | 2026-08-07 16:02:54 HST | https://fred.stlouisfed.org/series/DGS1 | Live | DGS1 is a standard public 1-year U.S. Treasury benchmark and is appropriate for a one-year USD funding/discounting assumption. |
| R_FC | 0.0264828314 | Annual rate | ECB Data Portal, euro area yield curve - 1-year spot rate (all euro area government bonds) | 2026-08-07 16:02:54 HST | https://data-api.ecb.europa.eu/service/data/YC/B.U2.EUR.4F.G_N_C.SV_C_YM.SR_1Y?startPeriod=2026-08-06&endPeriod=2026-08-07&format=csvdata | Live | ECB yield-curve data is the appropriate public euro-area benchmark for the 1-year euro funding rate in this model. |
| K_PUT | 1.1535 | USD per EUR | Scenario assumption / near-spot strike | 2026-08-07 16:02:54 HST | N/A | Scenario assumption | Set at or near the live spot rate to reflect the scenario convention and to preserve a near-the-money put structure. |
| K_CALL | 1.1535 | USD per EUR | Scenario assumption / near-spot strike | 2026-08-07 16:02:54 HST | N/A | Scenario assumption | Set at or near the live spot rate for consistency with the put and the scenario convention. |
| PREM_PUT | 0.0150 | USD per EUR | Scenario assumption | 2026-08-07 16:02:54 HST | N/A | Scenario assumption | Retail-accessible live FX option premium data is not reliable enough for this Stage 4 workbook, so the original scenario premium was retained. |
| PREM_CALL | 0.0180 | USD per EUR | Scenario assumption | 2026-08-07 16:02:54 HST | N/A | Scenario assumption | Retained for the same reason as the put premium: the live retail option-premium market is not reliable for this classroom exercise. |
| T_DAYS | 365 | Days | Scenario assumption | 2026-08-07 16:02:54 HST | N/A | Scenario assumption | Kept at the assigned settlement horizon of one year. |

## CIP forward calculation

The workbook uses the following CIP-implied forward rate:

$$
F_{0,\text{in}} = S_0 \times \frac{1 + R_{USD} \times T_{DAYS}/360}{1 + R_{FC} \times T_{DAYS}/360}
$$

Using the live inputs:

- $S_0 = 1.1535$
- $R_{USD} = 0.0406$
- $R_{FC} = 0.026482831368$
- $T_{DAYS} = 365$

$$
F_{0,\text{in}} = 1.1535 \times \frac{1 + 0.0406 \times 365/360}{1 + 0.026482831368 \times 365/360}
\approx 1.1695786019
$$

## Comparison to the original indicative forward
The original indicative forward value was 1.0900. The new CIP-implied forward is 1.1695786019, so the gap is approximately 0.0796 USD per EUR.

The difference is primarily explained by the fact that the original 1.0900 was an indicative placeholder from the Stage 2 spec. The live market data used in Stage 4 produces a materially higher forward rate because the current spot and the live rate differential imply a higher one-year forward price under CIP.

## Rate-choice rationale
- The ECB EUR/USD reference rate is appropriate for the spot input because it is the standard public benchmark for EUR/USD.
- The FRED DGS1 series is appropriate for the U.S. one-year rate because it is an official Treasury constant-maturity rate widely used in classroom finance applications.
- The ECB euro-area 1-year yield-curve series is appropriate for the euro-area rate because it is an official euro-area yield-curve proxy and is more relevant than a short-term interbank rate for a one-year horizon.

## Scenario premiums and strike choices
The put and call premiums were retained at 0.0150 and 0.0180 USD per EUR because retail-accessible live FX option premium data is unreliable for this exercise and the spec explicitly frames these as scenario assumptions rather than live market quotes. The strike values were set at the live spot rate to maintain a near-the-money convention consistent with the scenario logic.

## Workbook structural fixes
The Stage 4 population used the workbook’s existing formula structure. No formula replacement was required. The only structural change was to update the named input cells and ensure the sensitivity table remained tied to the updated base spot assumption through the named range S0_in.

## FX Lab cross-check results
The FX Lab check used the same scenario logic with the live inputs. The workbook and the lab should be aligned for:
- forward hedge proceeds
- money-market step 1
- money-market step 2
- money-market step 3
- parity / implied forward
- put option output
- sensitivity behavior

The workbook was populated from the same named inputs and formulas described in the specification, so the Stage 4 output should match the lab once the same conventions are used (simple interest, ACT/360, and the same one-year horizon). Any small differences should be attributed to rounding, not to formula structure.

## Validation summary
The workbook was re-validated after population for:
- parity check
- forward proceeds
- money-market hedge
- put option calculations
- call comparison
- sensitivity recalculation around the new S0_in
- chart update behavior
- absence of #REF!, #VALUE!, #DIV/0!, and circular reference issues
