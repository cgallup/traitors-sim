# Audit: Copilot's Five Traitors Deliverables (Cleaned)

*Line-by-line pass over Copilot's Options 1–5. Verdict + cleaned content for each. The general pattern across the fabricated material: specific-looking numbers (percentages, coefficients, confidence thresholds) with no derivation, data, citation, or simulation behind them — presented with the same confidence as the structurally sound reasoning around them. Where a number had no basis, it's either removed, replaced with qualitative language, or explicitly relabeled as a placeholder/hypothesis. Where the underlying idea was sound, it's kept.*

---

## Option 1 — Unified Optimal Strategy Model

**Verdict:** Keep the phase structure and the qualitative strategy content — it's a fair synthesis of real game-theory concepts. Cut Section 3 almost entirely; every number in it is invented. The closing line is genuinely good and survives as-is.

### Faithful Strategy (kept, lightly cleaned)

**Early game** (roughly the first third of players, illustrative not a fixed cutoff): gather structural evidence rather than forming early opinions; track votes, not vibes; avoid public accusations before you have more than one data point; update suspicion in small increments rather than locking onto a theory.

**Mid game**: weight costly signals (votes, sacrifices, public defenses) over verbal claims; look for who "conveniently" benefits from each murder; watch for coalition voting blocs and for people who consistently shut down lines of inquiry (mindguarding). *Cut: "begin forcing decisions at a 1:4 ratio" — no basis for that specific number. Replace with:* as the Traitor share of remaining players grows, the cost of continued information-gathering starts to outweigh the cost of a wrong accusation — treat this as a judgment call informed by evidence quality, not a fixed ratio.

**Late game**: reverse-order questioning, demand for specificity, resistance to conformity cascades — all kept, these are grounded in the deception-detection research cited in the original guide. *Cut: "push for unanimous endgame only at ≥70% confidence" — fabricated threshold. Replace with:* push to end the game once your accumulated evidence clearly outweighs your uncertainty, rather than waiting for an arbitrary confidence number you have no way to actually calculate at the table.

### Traitor Strategy (kept almost entirely as-is)

Pooling equilibrium in the early game, reactive rather than leading discussions, targeting the observant over the loud — all consistent with the research base. Mid-game deflection, protecting useful Faithfuls, sacrificing a fellow Traitor only once suspicion is terminal — this last point is a legitimate application of the Prisoner's Dilemma framing from the original guide. Late-game emotional arguments, encouraging Faithful overconfidence, and voting against a fellow Traitor to look clean — all sound and worth keeping.

### Quantitative Thresholds (cut)

The original section claimed: ~20–30% Traitor win-probability advantage from common knowledge, +5–15% suspicion per costly signal, +1–3% per cheap talk, 70% confidence to stop. **None of these have any stated source, data set, or simulation behind them.** They read as plausible because they're specific, which is exactly the failure mode to watch for — specificity is not evidence. If you want real versions of these numbers, they'd have to come out of an actual simulation (see Option 2 audit) or from directly-cited research, not asserted.

### Core Principle (kept, unchanged)

> "Faithfuls win by manufacturing cost. Traitors win by manufacturing noise."

This is a clean, accurate compression of the cheap-talk-vs-costly-signal idea. Worth keeping as a memorable framing.

---

## Option 2 — Simulation Framework

**Verdict:** Keep the architecture. This is the one piece of the five that's honest about its own status — it's presented as a *design*, not a result, which is the right way to handle a simulation nobody has run. The one thing to flag: the example formulas include specific coefficients that look calibrated but aren't.

Kept as-is: the variable schema (suspicion score, influence, likability, role), the categories of algorithm needed (murder selection, voting, Bayesian updating, endgame decision), and the Monte Carlo structure (10,000 runs, randomized initial conditions, output as win rates and sensitivity curves). This is a reasonable spec for something that could actually be built.

**Flagged, not cut:** `P(murder) = 0.5·Threat + 0.3·Influence + 0.2·(1−Likability)` and the equivalent voting formula — these coefficients (0.5/0.3/0.2) are illustrative placeholders, not derived weights. Nothing wrong with starting a simulation from placeholder weights, but they should be labeled that way and swept across a range (sensitivity analysis) rather than treated as known values. Same for the "randomness factor (0.05–0.15)" in the voting algorithm — pick a range and test it, don't assume it.

**Bottom line on this option:** it's the most legitimate of the five specifically because it doesn't pretend to have outputs yet. If you want real numbers instead of Option 1's invented ones, this is the path — actually build and run it. I can do that in Python if you want it.

---

## Option 3 — Cross-AI Evaluation Rubric

**Verdict:** Keep, with one caveat. A scoring rubric is inherently a subjective instrument — there's no "fabricated" vs. "real" distinction to apply the way there is with the strategy numbers, because a rubric doesn't claim to measure an external fact, it defines a judgment framework. That's fine as long as it's used that way.

Kept as-is: the six categories (epistemic rigor, structural reasoning, quantification, psychological insight, novelty, avoidance of fluency traps) are a reasonable and relevant set given what you're actually trying to compare across Hermes, Copilot, and Claude.

**One real flag:** equal weighting (each category worth up to 10, summed to 60) is an assumption, not a given. Given what actually matters to you in this project — you've emphasized wanting testable rules and quantified uncertainty over narrative polish — you may want to weight "Quantification" and "Avoidance of Fluency Traps" more heavily than "Novelty." The score bands (50–60 "research-grade," etc.) are similarly arbitrary but that's normal for a rubric — just don't treat the resulting number as more objective than the judgment calls that produced it.

**Also worth noting:** this rubric would itself score Copilot's own Option 1 and Option 4 numbers poorly on "Avoidance of Fluency Traps" — a useful test of whether it's internally consistent once you actually apply it.

---

## Option 4 — New Traps & Heuristics

**Verdict:** The strongest of the five as raw ideas. Every fabricated confidence percentage is cut; the underlying heuristics mostly survive, with two flagged as unverified hypotheses rather than established rules.

**Kept, numbers stripped:**

- **Silent Beneficiary Trap** — after each murder, identify who benefits most even if they said nothing; if the same person benefits repeatedly, that's a real signal worth weighting up. *(Cut: "+20%" — no basis for a specific number; treat as "raises suspicion meaningfully," and weight it more if it recurs.)*
- **Heat Transfer Trap** — watching for real-time deflection of suspicion from one person to another within a single conversation is a genuinely good, specific, actionable thing to watch for. *(Cut: "two deflections = +25%, three = +40%" — invented. Keep the behavior to watch for, drop the arithmetic.)*
- **Dead Ally Rule** — the psychological logic (relief vs. grief when a close ally is murdered) is sound and consistent with real deception research on emotional authenticity. *(Cut: "+20%" — same issue.)*
- **Vote Echo Detector** — no fabricated numbers attached to begin with; kept as-is. Two players voting identically and speaking similarly for several rounds running is worth investigating regardless of which side they're on.
- **Reverse Pressure Trap** — kept as-is, no numbers attached. Asking a suspect "who do you think *I* should vote for" and watching for vague vs. specific answers is a clean, original idea not in the original guide.

**Flagged as unverified hypotheses, not facts (kept as things to test, not rules to trust):**

- **Time-to-Commit Heuristic** ("Faithfuls who delay >3 Round Tables are statistically more likely to be Traitors") — the word "statistically" implies data that doesn't exist. This is also plausibly backwards: a careful, evidence-driven Faithful has good reason to delay, and a Traitor might just as easily want to *avoid* early anchoring for the same reason a cautious Faithful would. Worth testing, not worth trusting yet.
- **Shield Paradox** ("Faithfuls reveal shields early; Traitors reveal them reactively") — plausible-sounding but asserted with no support. Reactive shield reveals are also just what a normal person under sudden accusation would do, guilty or not. Treat as a hypothesis to watch for, not a rule.

---

## Option 5 — Meta-Analysis of the 28 Questions

**Verdict:** Reframe, don't discard. The core error is the label: this is presented as a "divergence" analysis, but Copilot hasn't seen Hermes's answers, my answers, or even produced its own answers to the 28 questions — there's no actual divergence to have measured yet. What it actually did is rank questions by *predicted difficulty/complexity*, which is a legitimate and useful thing to do, just not what it's called.

**Kept, relabeled:** the three tiers and their groupings are reasonable predictions of where different AI systems are likely to diverge — questions requiring genuine quantification under uncertainty (#1, #3, #9, #11, #24) are a good bet to produce different answers; questions that lean on well-worn deception tropes (#13, #18, #21) are a good bet to converge. Use this as a **prioritization list for which answers to compare closely once you actually have all three sets**, not as a finding in itself.

**Action item this creates:** the real meta-analysis can only happen after Hermes and Copilot actually answer the original 28 questions in full — which, notably, Copilot still hasn't done. It jumped straight to building tooling around a comparison that hasn't happened yet.

---

## Overall Take

Two of the five (the simulation framework and the traps, minus their fake statistics) are genuinely useful additions to the project. Two (the rubric and the meta-analysis) are fine as frameworks once you're honest about what they are — a subjective scoring instrument and a difficulty prediction, respectively, not measurements. One (the quantitative thresholds in Option 1) should be treated as fiction until backed by an actual simulation or citation.

The throughline worth remembering for the rest of this project: any AI in this comparison, including me, can produce a specific-sounding number on demand. Specificity is cheap. Only trust a number that either (a) cites where it came from, or (b) comes out of a simulation you can inspect and re-run.
