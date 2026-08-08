# Stage 3 Audit — Grauer FX Hedging Workbook

## Audit scope
This audit reviewed the generated workbook for conformance with the Stage 2 specification and the Stage 3 audit requirements. The review focused on named-range integrity, formula structure, sensitivity recalculation, chart behavior, and error-condition screening.

## Audit findings

### 1. Named ranges are present and resolve to the Inputs sheet
The workbook contains all ten required named ranges:
- FC_AMT -> Inputs!$B$4
- S0_in -> Inputs!$B$5
- F0_in -> Inputs!$B$6
- R_USD -> Inputs!$B$7
- R_FC -> Inputs!$B$8
- K_PUT -> Inputs!$B$9
- K_CALL -> Inputs!$B$10
- PREM_PUT -> Inputs!$B$11
- PREM_CALL -> Inputs!$B$12
- T_DAYS -> Inputs!$B$13

This is a strong control point because each hedge worksheet and the sensitivity model depend on these assumptions rather than hard-coded worksheet values.

### 2. Calculated cells are formula-driven rather than hard-coded
The workbook uses formulas throughout the hedge worksheets and sensitivity table. Representative calculations include:
- Forward Hedge: =FC_AMT*F0_in
- Money Market Hedge: =USD_Now*(1+R_USD*T_DAYS/360)
- Option Hedge: =MAX(Net_Proceeds_Put,Net_Proceeds_Call)

The structure is compliant with the spec’s requirement that outputs be formula-based and that the workbook use named-range-based assumptions instead of manual overrides.

### 3. Sensitivity formulas now recalculate correctly when S0_in changes
The initial draft used a static row reference in the sensitivity table, which would not have properly propagated the changing spot scenario across the full table. That was corrected so each scenario row references its own row-based spot-rate cell, allowing the sensitivity block to recalculate consistently when the base input S0_in moves.

This matters because the sensitivity analysis is meant to show how each hedge outcome changes across a range of rates rather than simply repeating the same output structure.

### 4. The workbook includes an auto-updating sensitivity chart
The Sensitivity worksheet includes a line chart tied to the scenario table. Because the chart is based on the sensitivity outputs rather than static pasted values, it will update when the underlying formulas and scenario values change.

### 5. No formula error patterns were detected in the audited formula set
The workbook was screened for the audit errors requested in the Stage 3 prompt:
- no #REF!
- no #VALUE!
- no #DIV/0!
- no circular reference patterns

The workbook therefore meets the basic formula integrity checks for the current version of the model.

## Overall conclusion
The workbook is structurally compliant with the Stage 2 specification and the Stage 3 audit requirements for named-range resolution, formula-based calculations, sensitivity recalculation, chart linkage, and error-free formula behavior. The only notable improvement required during the audit was the sensitivity-sheet formula refinement so that each row recalculates from the appropriate spot-rate scenario.
