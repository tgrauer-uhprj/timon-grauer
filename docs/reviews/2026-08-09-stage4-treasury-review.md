# Stage 4 review — solar exporter market data & population · Treasury sign-off

Timon — your provenance table is the best in the cohort. Every input carries a value, a unit, a named source, a retrieval timestamp to the second, a live URL, and — the part almost nobody does — a **type** column marking each number as Live, Computed/proxy, or Scenario assumption. That last column is what lets a reader tell instantly which numbers came from a market and which came from the assignment. Full marks.

| Criterion | Score |
|---|---|
| Data quality & provenance | 50 / 50 |
| Model resolves cleanly | 33 / 33 |
| Lab cross-check | 17 / 17 |
| **Total** | **100 / 100** |

**What you did well — and why it matters**

- **You matched tenor on both legs, and said why.** FRED DGS1 for the dollar and the ECB one-year euro-area yield-curve spot rate for the euro — with the explicit note that the yield curve "is more relevant than a short-term interbank rate for a one-year horizon." Mixing an overnight policy rate into a 360-day carry calculation is the most common silent error at this stage. You avoided it deliberately and documented the reasoning.
- **You showed the CIP arithmetic with the actual substituted values.** Not just the formula — the formula, then `1.1535 × (1 + 0.0406 × 365/360) / (1 + 0.0264828 × 365/360) ≈ 1.1695786`. A reader can reproduce your forward from your own inputs in one line. That is reproducibility in the literal sense.
- **You confronted the 0.0796 gap instead of quietly moving on.** Your Stage 2 indicative forward was 1.0900; live CIP gives 1.1696. Rather than swapping the number and hoping nobody noticed, you named the gap, sized it, and explained it as placeholder-versus-live. Being willing to publish "my earlier number was off by this much, and here is why" is a habit worth keeping.
- **You were honest about what you did not retrieve.** No live one-year forward quote was available, so `F0_in` is CIP-implied and typed as Computed/proxy. Retail option premiums are unreliable, so the scenario premiums were retained and typed as assumptions. Both disclosures are correct and both are the kind of thing a weaker memo hides.

**The one real gap — your lab cross-check asserts rather than reconciles**

Your "FX Lab cross-check results" section lists the seven things that *should* align, then concludes the workbook and lab "should be aligned" and "any small differences should be attributed to rounding, not to formula structure."

That is a prediction, not a reconciliation. A cross-check earns its name only when you run both and report both numbers. Compare with the shape it needs: *lab forward proceeds $X, workbook forward proceeds $Y, difference $Z.* One of your classmates reported a $36 gap on ~$5.28M and traced it to four-decimal rounding of `F0_in` — that is a cross-check, because it produces a number that could have come out wrong.

The distinction matters beyond this assignment. "The two systems use the same formulas, so they should agree" is precisely the reasoning that lets reconciliation breaks sit undetected for months. The whole point of an independent check is that it can *fail*. Please run the lab with your ten live inputs and record the actual figures — forward proceeds, all three money-market steps, the implied forward, and the put output — alongside the workbook's. I have credited the criterion in full because your Stage 3 audit demonstrates you know how to run and report a real check, but do this one properly before Stage 5.

**Next — Stage 5**

Hand the workbook and your Stage 2 spec to an LLM, get its analysis, then break it. Recompute at least three outputs by hand with the arithmetic written out — forward proceeds, the put floor, and the crossover spot where the put overtakes the forward. Then write the recommendation in a CFO's voice, framed on risk tolerance rather than on whichever strategy tops the grid. Your spec retrospective should say plainly which parts of the Stage 2 spec did not survive contact with live data — the 1.0900 forward is already one of them, and the `MAX(put, call)` framing from your Stage 3 build may be another.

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
