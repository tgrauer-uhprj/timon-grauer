# Stage 5 review — solar importer LLM analysis & validation · Treasury sign-off

Timon — the strongest part of this submission is the retrospective, and it nearly cost you nine points because of how it is formatted. Your section is labelled `**Retrospective — What the LLM got wrong or assumed, and spec improvements**` in bold rather than as a markdown heading, so the automated pass measured it as zero words and scored the criterion half credit. I read it by hand and restored full marks. Flagging the mechanics so you know: `**bold text**` and `### Heading` look nearly identical when rendered and are completely different to anything parsing the document. Use real headings.

The content deserved the rescue. You did not settle for "the LLM got it right":

> *"The LLM treated `PREM_PUT` and `PREM_CALL` as per-unit USD costs applied to the full notional; this is correct per the spec but should be explicit in the spec language ('premium per EUR converted and paid upfront')."*

That is a model getting the right answer for an under-determined reason, and you caught it. Same with the piecewise put definition — you noticed that `MAX(S_T, K_PUT)` is concise but *"could be misread"*, and wrote out the exercised/expired branches as the v2 fix. Both are the mark of someone reading their own spec as an adversary would.

| Criterion | Score |
|---|---|
| LLM execution & comparison | 25 / 25 |
| Hand verification | 25 / 25 |
| Recommendation & executive voice | 25 / 25 |
| Spec retrospective | 17 / 17 *(restored — see above)* |
| Repo polish | 6.4 / 8 |
| **Total** | **99 / 100** |

**What you did well — and why it matters**

- **You proved parity algebraically instead of just observing it.** Most students report that the money-market and forward proceeds match and call it a check. You collapsed it: substitute `F0_in = S0_in × (1+R_USD·T/360)/(1+R_FC·T/360)` into the three-step chain and *"therefore USD_MM = FC_AMT × F0_in."* That is the actual demonstration that the two are the same trade, and it explains why the match is guaranteed rather than reassuring.
- **Your arithmetic is clean.** I recomputed the forward from the underlying rates: `DF_USD = 1.04116389`, `DF_FC = 1.02685067`, `F0 = 1.1535 × 1.01393943 = 1.1695791` — matching your 1.1695786 to six decimals ✓, and `4,500,000 × F0 = $5,263,103.71` ✓. The put floor `4,500,000 × 1.1385 = $5,123,250` ✓ and the +5% net `4,500,000 × 1.196175 = $5,382,787.50` ✓ both tie.
- **You correctly identified the call as irrelevant, and said why.** *"a plain long call is not an appropriate hedge for a receivable"* — and then turned it into a spec requirement (state which option legs are in scope) rather than leaving it as an observation.
- **You tracked the placeholder-to-live transition explicitly.** Naming the Stage 2 forward of 1.0900 as an illustrative placeholder superseded by the Stage 4 CIP value is exactly the discipline that tripped up several people in this cohort, whose LLM runs silently reused stale spec numbers.

**The one substantive correction — "highest guaranteed outcome" is a criterion that can only ever pick the forward**

§D's first rationale, repeated in §E:

> *"The forward provides the highest guaranteed USD outcome compared to the protective put after accounting for the premium."*

This is true, and it will be true in every scenario you will ever run. A forward's locked rate is above an at-the-money put's strike-minus-premium **by construction** — the put is struck at spot, the forward sits at spot plus carry, and then the premium comes off. There is no market state in which an ATM put's floor beats a forward lock. So the test always returns "forward," which means it is not doing any work in your decision.

What makes it a real comparison is the number your memo never states: the **breakeven**. Under your own premium convention:

```
S_T* = F0_in + PREM_PUT = 1.1695786 + 0.0150 = 1.1845786
     → 2.695% above spot
```

Above 1.18458 the put beats the forward; below it, the forward wins. *That* is the decision — the CFO is buying participation above a 2.7% EUR rally for $67,500, and giving up $139,853.71 of guaranteed floor (5,263,103.71 − 5,123,250 ✓) to get it. Whether that trade is worth making depends on the mandate, and your §C is one sentence away from saying so.

Your §C already contains the raw material (floor $5.12M vs. lock $5.26M vs. unhedged $5.45M at +5%). It just stops at listing the outcomes instead of naming the crossing point that separates them.

**One professional-communication point — 1.1695786019 is not a rate anyone can trade**

You carry the CIP forward to ten decimal places, in the comparison table, the hand verification, §B, §D, and §E, and then present *"$5,263,103.71"* to the CFO as the amount that will be locked.

Two problems. First, precision: `S0_in` is quoted to four decimals, so nothing derived from it is meaningful past the fifth or sixth. Ten decimals asserts a resolution the inputs cannot support, and to an experienced reader it signals a number copied out of a cell rather than understood.

Second, and more important: that forward is **CIP-implied, not a dealer quote**. It is what the rate should be if parity holds and there are no spreads, no credit charge, and no basis. The number a bank actually shows you will differ. Two of your classmates made this the condition of their recommendation — *"subject to confirming an executable dealer rate"* — and it is the difference between a model output and an executable trade. Round to 1.16958, present proceeds as "approximately $5.263 million," and state that the rate requires confirmation before execution.

**Repo polish — 1.6 points, one item**

`LICENSE` is the only gap; description, per-directory READMEs, public repo and commit history are all in place. Add an MIT license at the root for a 100.

One last note on form rather than content: the memo runs 522 words and reads as a bulleted outline — nested dashes, formula fragments, no connected prose. It contains the right analysis, but a CFO memo is a piece of *writing*, and the A–E structure is meant to carry an argument, not headline a list. Compare your own §C bullets against the paragraph you wrote in the retrospective about premium conventions: the retrospective prose is markedly better than the memo prose. You can write it; the memo just was not given that effort.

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
