Progress: Plan created and I'll now compute numeric hedge outcomes.

Assumptions (explicit)
- I use only values from the provided spec and market-data memo.
- Inputs used:
  - FC_AMT = 4,500,000 EUR
  - S0 = 1.1535 USD/EUR
  - F0 = 1.1695786019 USD/EUR
  - R_USD = 0.0406
  - R_FC = 0.0264828314
  - K_PUT = K_CALL = 1.1535 USD/EUR
  - PREM_PUT = 0.0150 USD/EUR
  - PREM_CALL = 0.0180 USD/EUR
  - T_DAYS = 365, ACT/360 convention (T/360 = 365/360)

Scenarios evaluated (representative)
- Euro depreciates: S_T = 0.95 × S0 = 1.095825 USD/EUR
- Base / spot: S_T = S0 = 1.1535 USD/EUR
- Euro appreciates: S_T = 1.05 × S0 = 1.211175 USD/EUR

1) Forward hedge
- Formula: $USD_{Forward} = FC\_AMT \times F0$
- Calculation: $4{,}500{,}000 \times 1.1695786019 = 5{,}263{,}103.70855$
- Result (rounded): $USD_{Forward} \approx \$5,263,103.71$ (locked, regardless of S_T)

2) Money-market hedge
- Using the workbook formulas (ACT/360):
  - $Borrow\_FC = \dfrac{FC\_AMT}{1 + R\_{FC}\times T/360}$
  - $USD\_Now = Borrow\_FC \times S_0$
  - $USD\_{MM} = USD\_Now \times (1 + R\_{USD}\times T/360)$
- Algebraic collapse gives parity: $USD\_{MM} = FC\_AMT \times S_0 \times \dfrac{1+R\_{USD}\,T/360}{1+R\_{FC}\,T/360}$
- The memo reports (and computes) the CIP-implied forward $F_{0,in}=1.1695786019$, so numerically:
  - $USD_{MM} = FC\_AMT \times F_{0,in} = 4{,}500{,}000 \times 1.1695786019 = 5{,}263{,}103.70855$
- Result (rounded): $USD_{MM} \approx \$5,263,103.71$ (matches forward under CIP)

3) Put option hedge (long put to protect a EUR receivable)
- Net proceeds formula in spec:
  - $Net\_Put = FC\_AMT \times \max(S_T, K\_{PUT}) - FC\_AMT \times PREM\_{PUT}$
  - Equivalently, per-euro net rate = $\max(S_T, K_{PUT}) - PREM_{PUT}$
- Premium total: $4{,}500{,}000 \times 0.0150 = \$67{,}500$
- Per-euro floor (if exercised) net rate = $K_{PUT} - PREM_{PUT} = 1.1535 - 0.015 = 1.1385$
- Compute for each scenario:
  - S_T = 1.095825 (below strike) → exercised:
    - Gross = $4{,}500{,}000\times 1.1535 = 5{,}190{,}750$
    - Net = $5{,}190{,}750 - 67{,}500 = \$5{,}123{,}250$
  - S_T = 1.1535 (at strike) → indifferent / effectively exercised:
    - Net = same as above = \$5{,}123{,}250
  - S_T = 1.211175 (above strike) → option expires; convert at S_T less premium:
    - Net per euro = $S_T - PREM_{PUT} = 1.211175 - 0.015 = 1.196175$
    - Net = $4{,}500{,}000 \times 1.196175 = \$5{,}382{,}787.50$

4) Call option (applicability note and numeric payoffs)
- Applicability: For a EUR receivable (we will receive euros and sell for USD), buying a call (right to buy EUR) is not an appropriate hedge — it protects a purchaser of EUR, not a holder of euros. Therefore a plain long call is not an appropriate hedge for the receivable. I still compute the buyer-of-call net payoff (profit/loss) per the standard payoff formula, for completeness:
  - Call buyer net payoff per euro = $\max(S_T - K_{CALL},0) - PREM_{CALL}$
  - Total payoff = $FC\_AMT \times (\max(S_T - K_{CALL},0) - PREM_{CALL})$
- Premium total (if buying call): $4{,}500{,}000 \times 0.0180 = \$81{,}000$
- Compute for each scenario:
  - S_T = 1.095825 (< K): intrinsic = 0 → net = $-PREM\_{CALL}$ per euro
    - Loss = $4{,}500{,}000 \times (-0.018) = -\$81{,}000$
  - S_T = 1.1535 (= K): intrinsic = 0 → net = $- \$81{,}000$
  - S_T = 1.211175 (> K): intrinsic per euro = $1.211175 - 1.1535 = 0.057675$
    - Net per euro = $0.057675 - 0.018 = 0.039675$
    - Profit = $4{,}500{,}000 \times 0.039675 = \$178,537.50$
- Summary: a long call yields a speculative profit only if EUR strengthens materially above strike; it is not a hedge of a receivable. (If the firm instead wrote/sold calls to finance a put, that is a different strategy — not specified here.)

5) Unhedged position
- Formula: $USD_{Unhedged} = FC\_AMT \times S_T$
- Compute:
  - S_T = 1.095825: $4{,}500{,}000 \times 1.095825 = \$4{,}931,212.50$
  - S_T = 1.1535: $4{,}500{,}000 \times 1.1535 = \$5{,}190,750.00$
  - S_T = 1.211175: $4{,}500{,}000 \times 1.211175 = \$5{,}450,287.50$

6) Compact numeric summary (rounded to cents)
- S_T = 1.095825 (EUR depreciates 5%)
  - Forward / Money Market: \$5,263,103.71 (locked)
  - Put option (net): \$5,123,250.00 (floor via strike)
  - Unhedged: \$4,931,212.50
  - Call (long) net P/L: -\$81,000.00 (option loss; not a hedge)
- S_T = 1.1535 (spot)
  - Forward / Money Market: \$5,263,103.71
  - Put option (net): \$5,123,250.00
  - Unhedged: \$5,190,750.00
  - Call (long) net P/L: -\$81,000.00
- S_T = 1.211175 (EUR appreciates 5%)
  - Forward / Money Market: \$5,263,103.71
  - Put option (net): \$5,382,787.50
  - Unhedged: \$5,450,287.50
  - Call (long) net P/L: +\$178,537.50 (option profit; not a hedge)

7) Comparison and interpretation
- Forward vs Money Market:
  - They are economically equivalent under covered interest parity; both lock in \$5,263,103.71 for the receivable.
  - Use either for certainty; forward is operationally simpler (no borrowing/reinvesting mechanics).
- Put option:
  - Provides a floor (per-euro guaranteed net = $K\_{PUT}-PREM\_{PUT}=1.1385$, total \$5,123,250) and allows upside participation above the strike (less the premium).
  - The put’s guaranteed floor is lower than the forward lock-in here (1.1385 < 1.1695786), because the forward price already reflects rate differentials and the option premium reduces guaranteed proceeds.
  - The put beats the forward only if S_T is sufficiently high so that $(S_T - PREM\_{PUT}) > F0$; numerically, that requires $S_T > F0 + PREM\_{PUT} = 1.1695786019 + 0.015 = 1.1845786019$ (≈ 2.8% above current spot), otherwise forward gives higher proceeds.
- Unhedged:
  - Highest upside if EUR appreciates (e.g., \$5,450,287.50 at +5%), but also largest downside if EUR weakens (e.g., \$4,931,212.50 at −5%).
- Call (long):
  - Not a hedge for a receivable. It produces speculative P/L independent of the receivable; combining it with the receivable does not create a simple protective floor. If used in other structures it must be combined intentionally (e.g., to create a synthetic hedge), which is beyond the provided spec.

8) How each hedge behaves if EUR appreciates / depreciates
- If EUR appreciates (S_T ↑):
  - Unhedged: benefits linearly (more USD proceeds).
  - Forward / Money Market: no benefit — proceeds fixed at \$5,263,103.71.
  - Put option: allows participation above strike (net = S_T − premium), so you get upside beyond strike (after covering premium). At high S_T the put yields near-unhedged upside minus premium (see 5% scenario).
  - Call (long): profitable if S_T > K_CALL but not a hedge of the receivable.
- If EUR depreciates (S_T ↓):
  - Unhedged: suffers losses (lower USD proceeds).
  - Forward / Money Market: protected — proceeds fixed at \$5,263,103.71.
  - Put option: exercised to guarantee floor of \$5,123,250 (protects downside, though floor < forward).
  - Call (long): expires worthless; loss is premium.

9) Recommendation (single best strategy and justification)
- Recommendation: Enter the forward hedge (or equivalently the money-market hedge) to lock in USD proceeds of approximately \$5,263,103.71.
- Rationale:
  - The primary risk from the receivable is downside (EUR weakening) that reduces USD cash; the client’s stated need (the workbook’s goal) is to quantify and support a defensible recommendation to manage transaction risk. The forward/money-market hedge removes the FX uncertainty entirely.
  - Numerically, the forward lock-in (\$5,263,103.71) is higher than the put's guaranteed net-floor (\$5,123,250), so the forward provides a higher guaranteed USD outcome than the put after premium cost.
  - The put preserves upside but only outperforms the forward if the EUR strengthens materially above about $1.1846$ (≈ +2.8% from spot); if management believes such appreciation is unlikely or prefers certainty for budgeting, the forward is superior.
  - The money-market hedge is economically equivalent but operationally more complex; the forward contract is simpler to execute for a pure transaction hedge.
- Caveat: If management values upside participation and is willing to accept a lower guaranteed floor, then buy-the-put is preferable (it sets a floor and preserves upside). That is a valid alternative if upside is strategically important.

10) Validation / consistency check
- Forward ≈ Money Market holds by CIP (memo computed F0 from CIP).
- No other external data were used.
- All calculations shown follow formulas in the provided specification and memo.

If you want, I can:
- Produce the full 95%–105% sensitivity table in 1% increments and a comparison chart, or
- Show the step-by-step money-market intermediate amounts (Borrow_FC and USD_Now) to three-decimal precision.
