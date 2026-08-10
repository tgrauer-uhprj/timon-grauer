# Stage 3 review — solar exporter build & audit · Treasury sign-off

Timon — Finding 3 is the one that earns this grade. You caught that your sensitivity table used a *static row reference*, meaning every scenario row would have recalculated off the same spot cell instead of its own. That is a defect that produces a table which looks completely normal — eleven rows, plausible numbers, no error cells — and is silently wrong. Finding it required you to think about what the formula *should* reference rather than whether it returned a number.

| Criterion | Score |
|---|---|
| Contract compliance | 50 / 50 |
| Structure & presentation | 25 / 25 |
| Audit note | 25 / 25 |
| **Total** | **100 / 100** |

**What you did well — and why it matters**

- **You listed each named range with its actual target cell.** `FC_AMT -> Inputs!$B$4`, `S0_in -> Inputs!$B$5`, and so on through all ten. Most audit notes assert "all ten present"; you showed the resolution. That is the difference between a claim and evidence — a reader can verify your work without opening the file.
- **You quoted representative formulas rather than describing them.** `=FC_AMT*F0_in`, `=USD_Now*(1+R_USD*T_DAYS/360)`, `=MAX(Net_Proceeds_Put,Net_Proceeds_Call)`. Three lines that let a reviewer confirm the day-count convention, the named-range discipline, and the option-selection logic at a glance.
- **You explained why the sensitivity fix mattered, not just that you made it.** "The sensitivity analysis is meant to show how each hedge outcome changes across a range of rates rather than simply repeating the same output structure." That sentence is you reasoning about the *purpose* of the control, which is what separates an auditor from a checklist-runner.

**To push it further (real-desk nuance)**

- **Findings 1, 2, 4, and 5 are presence checks; Finding 3 is a real audit.** Four of your five confirm that something exists — the names resolve, the cells hold formulas, a chart is linked, no error values appear. Those are necessary and you did them properly, but a workbook can pass all four and still be wrong. Finding 3 is the model: you predicted a failure mode, looked for it, and found it. Aim for more of that shape at Stage 5.
- **`=MAX(Net_Proceeds_Put,Net_Proceeds_Call)` deserves a second look.** As a formula it works. As *analysis* it quietly assumes you would hold whichever option turned out better — but you buy the option before you know `S_T`, and you pay both premiums only if you bought both. On a EUR receivable the call is a comparison overlay, not a hedge: a EUR call does nothing for the downside you actually face. Make sure the workbook presents it that way so nobody reads the `MAX` as a recommendation.
- **Say how you screened for errors.** You report no `#REF!`, `#VALUE!`, `#DIV/0!`, or circular references. Was that a visual scan, Excel's error-checking, or a script over every formula? The method determines how much the clean result is worth — a manual scan of a 9-tab workbook misses things, and saying which one you used lets a reader calibrate.

**Next — Stage 4**

Already in and reviewed separately. One thing to carry: your parity check becomes genuinely informative at Stage 4 for the first time, because your inputs finally come from the same market on the same day rather than from placeholders you chose. When that check passes on live data, it means something.

— Treasury

---

### How to work this review — professional workflow

Treat this PR the way an analyst treats feedback from Treasury — a review is a proposal to engage with, not a checklist to rubber-stamp:

1. **Read it yourself first.** Understand each point and form your own view before changing anything. Disagreeing *with a documented reason* is a legitimate, senior response.
2. **Stress-test it with an LLM (pushback pass).** Paste this review and your spec into your AI assistant and ask it to (a) explain anything you're unsure of more deeply, and (b) argue the *other side* — where might the reviewer be wrong, and what would you give up by making each change. You're building judgment, not just executing edits.
3. **Decide, then draft the changes with the LLM.** For the points you accept, have the AI help implement them — you specify exactly what and why. Your spec is the prompt; precise in, correct out.
4. **Verify — non-negotiable.** Re-run your own checks (`scripts/recalc.py`, the parity tie-out, sensitivity continuity, no error cells) and confirm the numbers before you commit. An AI will hand you a confident wrong edit; verification is what makes the result *yours*.
5. **Close the loop on the PR.** Reply in the thread with what you changed, what you pushed back on and why, then commit and push. Writing down the reasoning is exactly how this works on a real team.

*This is the same human-in-the-loop discipline the whole project is built on: the LLM drafts, you edit and verify, and you own the result.*
