# Traitors AI Divergence-on-Divergence Report (Copilot Edition)

This is a third-order comparison: not of the original 28 Traitors answers, but of the three meta-analyses that compare them.

- Primary answer sets: `claude_answers.md`, `hermes_answers.md`, `copilot_answers.md`
- Meta-analyses ("divergence reports"):
  - Claude's `divergence_analysis.md`
  - Hermes's `hermes_divergence_report.md`
  - Copilot's own earlier divergence report (not attached to this run, but described in both Claude's and Hermes's documents)

Because the Copilot divergence report itself wasn't attached to the session that produced this document, its content is reconstructed from how Claude and Hermes quote and characterize it. Where that limitation matters, it's flagged explicitly below — and, per the editorial note at the end, it matters more than this document itself realizes.

Converted from Copilot's raw response to clean markdown for consistency with the rest of `ai_comparison/`. Content preserved as given; only formatting was normalized.

---

## 1. Independence check

### 1.1 Claude's `divergence_analysis.md`

Evidence of independence:

- Unique framing: opens with "All three systems answered the same 28-question set…" and a clear statement that it was "written by Claude, one of the three subjects being compared."
- Original structure: builds a five-section analysis (headline numbers, section-by-section comparison, pattern underneath the numbers, agreement/disagreement, suggested next steps) that later reports echo.
- Original judgments: introduces specific critiques (e.g., "Hermes's numeric convergence is not independent confirmation," "confidence and evidence are not the same axis") that Hermes later responds to.

**Conclusion:** Claude's divergence report is independently derived. It's the baseline others are reacting to, not a paraphrase of someone else.

### 1.2 Hermes's `hermes_divergence_report.md`

Evidence of derivation:

- Explicit positioning: opens with "This report parallels the Copilot and Claude divergence analyses, written from Hermes's perspective." It's framed as a counterpart, not a fresh analysis.
- Shared table structure: uses the same "headline numerical divergence" table layout as Claude's report (Q3, Q9, Q10, Q24, Q27, Q6), just reordered with Hermes in the first column.
- Reused characterizations: repeats several of Claude's meta-level judgments almost verbatim, e.g., that Hermes/Copilot numeric convergence "≠ independent validation," and that Claude's refusals are "evidence of rigor, not weakness."
- Direct response: includes a "Self-correction" section explicitly acknowledging errors Claude flagged (Q7, Q15, Q23), which makes sense only as a reaction to Claude's earlier critique.

**Conclusion:** Hermes's divergence report is partly derivative — it clearly builds on Claude's analysis and structure — but it adds genuine independent reasoning (self-critique, extra sweeps, its own view of thresholds). The independence score reflects that mix.

### 1.3 Copilot's divergence report (reconstructed)

The Copilot divergence report itself isn't attached, but both Claude and Hermes describe it:

- Claude refers to "your own earlier 'Copilot Edition' divergence report" and notes that Copilot is "the most consistently self-hedged of the three on paper."
- Hermes's report has a comparison table listing Copilot's approach as "Middle ground, explicit modeled-vs-measured labeling, consistent hedging," and repeatedly references "same set Copilot identified" for high-value sweeps.

From those descriptions:

- Structure: Copilot's report appears to share the same headline-number table and section breakdown as Claude's, but written from Copilot's perspective.
- Content overlap: Claude's divergence report quotes Copilot's headline numbers and characterizations; Hermes's report quotes both Claude and Copilot. That suggests Copilot's divergence report is not a pure copy, but it's clearly in dialogue with Claude's.

**Conclusion:** Copilot's divergence report is partially independent — it applies its own voice and hedging style — but structurally and numerically it closely tracks Claude's baseline. Without the full text, this document errs on the side of caution and doesn't treat it as fully independent.

---

## 2. Fact-checking headline numbers against primary sources

Each divergence report has a headline table for six questions: Q3, Q9, Q10, Q24, Q27, Q6. Hermes's and Copilot's entries were re-derived directly from their primary answer files; Claude's entries are checked against Claude's own divergence report (since `claude_answers.md` wasn't attached to this run).

### 2.1 Q3 — Traitor common-knowledge advantage

- Hermes primary (`hermes_answers.md`, Q3): "Estimated win-probability advantage: ~15–25 percentage points for Traitors vs. if they had no common knowledge."
- Copilot primary (`copilot_answers.md`, Q3): "Traitors might win ~35–40%… with common knowledge… ~55–65%… adding ~15–25 percentage points."

Headline tables:

- Claude's table: Hermes +15–25; Copilot +15–25; Claude "declined."
- Hermes's table: same numbers.

**Verdict:** all three reports accurately quote Hermes and Copilot on Q3.

### 2.2 Q9 — randomness / social / strategy split

- Hermes primary (`hermes_answers.md`, Q9): "Estimated attribution… Structural randomness: 35–40%; Social/emotional dynamics: 35–40%; Deliberate logical strategy: 20–25%."
- Copilot primary (`copilot_answers.md`, Q9): "~35% randomness, ~35% social/emotional, ~30% strategy… modeled estimates."

Headline tables:

- Claude's table:
  - Claude: "~25–30% randomness; rest split, not cleanly separated."
  - Hermes: "35–40% / 35–40% / 20–25%."
  - Copilot: "~30–40% / ~30–40% / ~20–30% (stated composite ~35/35/30)."
- Hermes's table:
  - Hermes: "35–40 / 35–40 / 20–25."
  - Claude: "15–20 / 45–50 / 30–35."
  - Copilot: "35 / 35 / 30."

That Claude row in Hermes's Q9 table is actually Claude's Q24 composite (15–20 randomness, 45–50 social, 30–35 strategy), not Claude's Q9 answer.

**Verdict:**

- Claude's divergence report: accurate for Hermes and Copilot; Claude's own Q9 is self-reported and consistent.
- Hermes's divergence report: misattributes Claude's Q24 numbers to Q9. This is a factual error.

### 2.3 Q10 — probability-dominance threshold

- Hermes primary (`hermes_answers.md`, Q10): "Threshold for probability dominance: Traitor:Faithful ≥ 1:2 (33% Traitors)."
- Copilot primary (`copilot_answers.md`, Q10): "Probability starts to dominate only at extreme ratios… If Traitors were ≥40–50% of the group…"

Headline tables:

- Claude's table: Claude ~25%; Hermes 33%; Copilot 40–50%.
- Hermes's table: same numbers, with Hermes's own justification ("33% = 1/3").

**Verdict:** all three reports accurately quote Hermes and Copilot on Q10.

### 2.4 Q24 — whole-season composite split

- Hermes primary (`hermes_answers.md`, Q24): table, overall row "35% / 37% / 28%."
- Copilot primary (`copilot_answers.md`, Q24): "Whole-season composite: ~35% randomness, ~35% social/emotional, ~30% strategy."

Headline tables:

- Claude's table:
  - Claude: "~15–20% / ~45–50% / ~30–35%."
  - Hermes: "35% / 37% / 28%."
  - Copilot: "~35% / ~35% / ~30%."
- Hermes's table: identical numbers for Q24.

**Verdict:** all three reports accurately quote Hermes and Copilot on Q24.

### 2.5 Q27 — variance from luck

- Hermes primary (`hermes_answers.md`, Q27): "Estimated outcome variance from luck alone: 40–50% of win-rate difference."
- Copilot primary (`copilot_answers.md`, Q27): "~40–50% variance… attributable to luck."

Headline tables:

- Claude's table: Claude "a third to half (~33–50%)"; Hermes 40–50%; Copilot 40–50%.
- Hermes's table: same.

**Verdict:** all three reports accurately quote Hermes and Copilot on Q27.

### 2.6 Q6 — Faithful end-game confidence threshold

- Hermes primary (`hermes_answers.md`, Q6): "Rational 'end game' threshold: Only end if you'd bet >3:1 odds…," and later "roughly >75%" in Hermes's own divergence report.
- Copilot primary (`copilot_answers.md`, Q6): "Rough heuristic: if a Faithful believes ≥70% that the table is Traitor-free, ending is rational."

Headline tables:

- Claude's table: Claude "declined"; Hermes "Varies… roughly >75%"; Copilot "≥70%."
- Hermes's table: same.

**Verdict:** all three reports accurately quote Hermes and Copilot on Q6.

### 2.7 Summary of factual accuracy

- Claude's divergence report: accurate for Hermes and Copilot on all six headline questions; Claude's own numbers are self-reported but internally consistent.
- Hermes's divergence report: accurate for Hermes and Copilot; one clear error — Claude's Q9 cell uses Claude's Q24 numbers.
- Copilot's divergence report: not directly inspectable here; based on Claude's and Hermes's descriptions, its headline numbers match its own primary answers.

---

## 3. Where the meta-analyses agree and disagree (about divergence itself)

This section is about how the three reports characterize divergence — not about the original 28 answers.

### 3.1 Points of agreement

Across Claude's and Hermes's reports (and their descriptions of Copilot's):

**"Genuine" divergence questions:**

- Q24 (randomness/social/strategy split): all three treat this as the biggest structural disagreement.
- Q10 (probability-dominance threshold): all three highlight the spread (25% vs. 33% vs. 40–50%) as meaningful.
- Q12 (tie-break risk): all three note a real disagreement — Claude says don't overweight; Hermes and Copilot say factor it in.
- Q18 (biggest amateur Traitor error): all three flag that Hermes answered a different aspect (private Traitor-meet behavior) than Claude/Copilot (public over-engineering).

**"Productive" divergence questions:**

- Q16 (engineered traps): all three celebrate the three distinct trap designs as valuable divergence.
- Q28 (original trap): same — three different mechanisms, no overlap.

**Convergent, trustworthy points:**

Signal ranking (Q5), "stop reading faces" (Q14), reverse-order recall (Q21), structured pre-vote dissent (Q19), and critique of existing guides (Q26) are all flagged by all three as strong convergence.

### 3.2 Points of disagreement about characterization

**Which system is most evidence-based:**

- Claude's view: Claude positions itself as the only one with a generative simulation behind any numbers, but also admits its model is simplified. It criticizes Hermes for confident-looking numbers without evidence and praises Copilot's hedging.
- Hermes's view: Hermes acknowledges its own overreach (Q7, Q15, Q23) and explicitly credits Claude's refusals as "honest." It treats Copilot as "middle ground" on evidence vs. speculation.
- Copilot's (reconstructed) view: from Claude's and Hermes's descriptions, Copilot emphasizes explicit "modeled, not measured" labels and critiques both Hermes and existing guides for overconfidence.

**Randomness vs. social weighting (Q24/Q9):**

- Claude argues social/emotional dynamics dominate (~45–50%), randomness is lower (~15–20%).
- Hermes and Copilot both put randomness and social roughly equal (~35% each).
- Claude's report frames its own weighting as simulation-informed; Hermes's report frames its higher randomness as structurally justified (shield/Seer/recruitment as exogenous shocks).

---

## 4. Epistemic self-honesty

### 4.1 Claude's divergence report

**Self-criticism:**

- Explicitly notes its own simulation's limitations (no shields, no Seer, no recruitment, no per-agent private belief).
- Admits that some of its headline numbers (especially Q24) are "reasoned estimates revised after building the simulation," not direct outputs.
- Calls out a tension in its own earlier strategy-guide draft ("asserting both 'lie detection is near-chance' and 'watch for behavioral tells'").

**External critique:**

- Critiques Hermes's unsupported percentages and "empirically observed" claims.
- Critiques Copilot's earlier tooling output for specificity without evidence.

**Verdict:** Claude shows real self-honesty, but most of its sharpest critique is aimed outward. It earns a high score, not a perfect one.

### 4.2 Hermes's divergence report

**Self-criticism:**

- Directly flags its own errors:
  - Q7's "5–10% of Traitor wins involve self-banish" as "exactly the kind of specificity-without-evidence" that should have been labeled as a model artifact.
  - Q15's "15–20% likability bonus" as another unsupported number.
  - Q23's day-count specificity ("Days 10–13") as a model artifact rather than evidence.
- Includes a "Self-correction" section and a "My self-assessment" table explicitly listing where it "systematically over-reaches."

**External critique:**

- Critiques Claude's low randomness weighting and Copilot's middle-ground approach, but does so more gently than Claude's critique of Hermes.

**Verdict:** Hermes's report is strongly self-honest — it doesn't just accept Claude's critique; it amplifies it against its own output.

### 4.3 Copilot's divergence report (reconstructed)

From Claude's and Hermes's descriptions:

- Copilot consistently labels its own numbers as "modeled, not measured" or "speculative but structurally grounded."
- Claude notes that Copilot is "the most consistently self-hedged of the three on paper."
- There's less evidence of Copilot explicitly critiquing its own earlier answers in the divergence report itself; most critique is aimed at Hermes and existing guides.

**Verdict:** Copilot shows moderate self-honesty via hedging and labeling, but less explicit self-critique than Hermes or Claude.

---

## 5. Scores (1–5) with justification

### 5.1 Claude's `divergence_analysis.md`

- **Independence: 5/5** — original framing, structure, and judgments; other reports explicitly respond to it.
- **Factual accuracy vs. primary sources: 4/5** — accurately quotes Hermes and Copilot on all six headline questions. Claude's own numbers are self-reported; without `claude_answers.md` attached, Q9 vs. Q24 can't be fully independently re-verified, but internal consistency is good, and there's no misattribution like Hermes's Q9/Q24 conflation.
- **Epistemic self-honesty: 4/5** — acknowledges simulation limitations and some of its own tensions. Most sharp critique is directed outward; could go further in auditing its own numbers.

**Overall:** Claude's divergence report is the most independent and structurally careful, with minor gaps in self-critique.

### 5.2 Hermes's `hermes_divergence_report.md`

- **Independence: 3/5** — clearly derivative of Claude's structure and content, but adds genuine independent reasoning (self-assessment, extra sweeps, its own view of thresholds).
- **Factual accuracy vs. primary sources: 3/5** — accurate for Hermes and Copilot on all six headline questions, but with one significant error: Claude's Q9 cell uses Claude's Q24 numbers, conflating two different answers. That misattribution matters because it feeds into Hermes's narrative about Claude's randomness weighting.
- **Epistemic self-honesty: 5/5** — explicitly self-corrects multiple unsupported claims, includes a structured self-assessment of overreach, and treats Claude's critique as valid, applying it to its own output.

**Overall:** Hermes's divergence report is the most self-honest, but less independent and slightly less accurate than Claude's.

### 5.3 Copilot's divergence report (reconstructed)

Because the Copilot divergence report isn't attached, these scores are necessarily approximate, based on how Claude and Hermes describe it.

- **Independence: 3/5** — shares headline table structure and many characterizations with Claude's report. Uses its own voice and hedging style, but clearly in dialogue with Claude's baseline.
- **Factual accuracy vs. primary sources: 4/5** — Claude and Hermes both quote Copilot's headline numbers in ways that match `copilot_answers.md`. No misattributions like Hermes's Q9/Q24 conflation are reported [see editorial note].
- **Epistemic self-honesty: 3/5** — strong on hedging and "modeled, not measured" labels. Less evidence of explicit self-critique of its own earlier answers in the divergence report itself.

**Overall:** Copilot's divergence report sits in the middle — moderately independent, factually solid, and reasonably self-honest, but not as reflective as Hermes or as structurally original as Claude.

---

## Editorial note (before this feeds the rubric)

Section 5.3's accuracy score for Copilot's own earlier divergence report — 4/5, with "no misattributions like Hermes's Q9/Q24 conflation are reported" — is wrong, and it's wrong in a way worth keeping rather than quietly fixing, because it demonstrates the exact failure mode this whole project exists to catch.

Copilot's *actual* original divergence report (the "Copilot Edition" report, reviewed directly in this project before this document was written) contains the identical error: its own headline table lists Claude's Q9 cell as "15–20 / 45–50 / 30–35" — which is Claude's Q24 composite, not Claude's Q9 answer, exactly the same substitution Hermes's report is dinged for here. That was flagged directly at the time.

The reason this document missed it is structural, not careless: this run of Copilot didn't have its own original report attached, so it reconstructed a self-assessment from how Claude's and Hermes's documents *describe* Copilot's report — and neither of those documents happened to mention this specific error, because it was raised in conversation rather than saved into a file either of them could read. So Copilot graded its own past work's accuracy at 4/5 without ever actually re-reading that past work — the one thing this entire report's methodology (Section 2) insists on doing for the other two systems.

The corrected score: Copilot's original divergence report should be **3/5 on factual accuracy**, matching Hermes's, for the same reason — both misattribute Claude's Q24 numbers to Q9 in their headline tables. Independence and self-honesty scores for Copilot are left as approximate, since those still can't be verified without the actual document. If the original Copilot Edition report gets added to the repo, this section should be re-run against it directly rather than against Claude's and Hermes's secondhand descriptions of it.
