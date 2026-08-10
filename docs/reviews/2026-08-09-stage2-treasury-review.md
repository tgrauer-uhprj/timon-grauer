# Stage 2 review — solar exporter · Treasury sign-off

Timon — I read your specification the way Treasury actually reads one: the spec is the contract the Stage 3 build has to honor, so I graded it on whether a second analyst could implement it without asking you a single question. On that test it holds up well. Here is where it landed:

| Criterion | Score |
|---|---|
| Named-range contract & tab architecture | 30 / 30 |
| Calculation flow | 30 / 30 |
| Validation & sensitivity plan | 20 / 20 |
| Reproducibility & prompt log | 15 / 20 |
| **Final** | **95 / 100** |

**What you did well — and why it matters**

- **You held the exposure direction correctly.** Scenario 1 is a U.S. solar-equipment **exporter** with a **$4,500,000 EUR receivable**, so EUR *depreciation* is the risk — and your put floor on proceeds defends exactly that side. (One housekeeping note: the scenario brief previously carried a "solar *importer*" label, which was inconsistent with a receivable and has been corrected to *exporter*. You modeled the right exposure regardless; when you get a chance, rename your file `…-solar-importer-spec.md` → `…-solar-exporter-spec.md` so the artifact matches.)
- **Your named-range contract is genuinely a contract.** Every input — `S0_in`, `F0_in`, `R_USD`, `R_FC`, the strikes and premiums — carries units, an indicative placeholder, and a named Stage-4 source (ECB, Fed H.15, broker quotes). That means the Stage 4 refresh is a *data swap*, not a rebuild, and an auditor can trace every number to where it came from. That discipline is exactly what lets Treasury sign off on a model it didn't build.
- **You wrote in the parity check that a desk actually uses.** `F_implied = S0_in × (1 + R_USD·t/360) / (1 + R_FC·t/360)`, with forward proceeds expected to tie to the money-market result. Covered interest parity is the arbitrage-free benchmark; when the forward and synthetic don't agree, that gap is a signal — an input error or a real market dislocation — and you've built the model to surface it rather than hide it.
- **Your sensitivity plan answers a management question, not a formula question.** Sweeping `S_T` across 95%–105% of spot and charting Forward / Money-Market / Option / Unhedged side by side shows the certainty-versus-upside trade-off in one picture. That is the exhibit a CFO looks at before choosing a policy.

**What cost the last points — and how to close it**

The gap is entirely in the prompt log. It's present and reasonably long, but it reads as a set of *final* prompts, not a record of *iteration* — I can't see the version that missed, what you corrected, and why. For reproducibility, the value is in the revision trail. Before the deadline, log at least one full cycle: the prompt that produced a wrong or thin result, your diagnosis, and the corrected prompt. That single addition closes the five points and is the difference between "I used AI" and "I can defend how I used AI."

**To push it further (real-desk nuance)**

- **Know the mirror image cold.** You're the *exporter* (receivable) side: hurt when EUR falls, hedged by selling forward or a put floor. Flip it and an *importer* paying a European supplier carries a EUR **payable** — hurt when EUR *rises*, hedged by buying forward and capping cost with a **call**. Being able to switch cleanly between the two directions is what makes the skill portable to whatever exposure lands on your desk.
- **When the forward breaks parity, exploit the gap — don't hide it.** At Stage 4 the broker's `F0` won't exactly equal your `F_implied`; a small residual is just basis and dealer spread. But a *large* gap means the forward and money-market hedges lock materially different USD — so flag the advantaged leg (or a genuine arbitrage from the bank's mispricing) and choose it, rather than forcing the two to tie.
- **Justify the strike, don't just name it.** Tie `K_PUT` to a floor Treasury would actually accept, so the premium buys a decision, not a number.

**Next — Stage 3**

Hand this spec to the AI and build from it: every calculated cell a formula referencing named ranges, all three families live, the sensitivity table and chart, and a build-audit note with at least three findings. (Both are already in and reviewed separately — this review reached you late because I only got collaborator access on 2026-08-09; thanks for adding me.)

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

---

### How to work this review — professional workflow

Treat this PR the way an analyst treats feedback from Treasury — a review is a proposal to engage with, not a checklist to rubber-stamp:

1. **Read it yourself first.** Understand each point and form your own view before changing anything. Disagreeing *with a documented reason* is a legitimate, senior response.
2. **Stress-test it with an LLM (pushback pass).** Paste this review and your spec into your AI assistant and ask it to (a) explain anything you're unsure of more deeply, and (b) argue the *other side* — where might the reviewer be wrong, and what would you give up by making each change. You're building judgment, not just executing edits.
3. **Decide, then draft the changes with the LLM.** For the points you accept, have the AI help implement them — you specify exactly what and why. Your spec is the prompt; precise in, correct out.
4. **Verify — non-negotiable.** Re-run your own checks (`scripts/recalc.py`, the parity tie-out, sensitivity continuity, no error cells) and confirm the numbers before you commit. An AI will hand you a confident wrong edit; verification is what makes the result *yours*.
5. **Close the loop on the PR.** Reply in the thread with what you changed, what you pushed back on and why, then commit and push. Writing down the reasoning is exactly how this works on a real team.

*This is the same human-in-the-loop discipline the whole project is built on: the LLM drafts, you edit and verify, and you own the result.*
