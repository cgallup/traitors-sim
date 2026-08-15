# Traitors AI Divergence Report — Copilot Edition

Independent comparison of Hermes, Claude, and Copilot answers across all 28 research questions.

This document is intentionally parallel to Claude's divergence analysis but written from Copilot's perspective, using Copilot's reasoning style and weighting.

Saved to the repo after the fact — this is the report Copilot produced in response to being asked for an independent three-way comparison, reviewed directly at the time (see the note at the end for the one factual error caught in it). It predates, and is the primary source for, `copilot_divergence_on_divergence.md`, which had to reconstruct this report secondhand because it wasn't attached to that later session.

---

## 1. Overview

This report compares the three independent answer sets: Hermes (NVIDIA Nemotron 3 Ultra), Claude, and Copilot.

The goal is to identify:

- Convergence — where all three systems independently agree.
- Divergence — where they differ in reasoning, confidence, or conclusions.
- Structural patterns — how each system approaches uncertainty, probability, psychology, and game theory.
- Implications — what disagreements mean for simulation, strategy modeling, and future research.

---

## 2. Headline Numerical Divergence

These are the questions where all three systems gave explicit numbers or ranges — the clearest divergence points.

| Question | Hermes | Claude | Copilot | Divergence Summary |
|---|---|---|---|---|
| Q3 — Traitor common-knowledge advantage | +15–25 pts | Declines to quantify; simulation shows headcount effect only | +15–25 pts | Hermes & Copilot converge; Claude refuses to quantify due to model limits |
| Q9 — randomness/social/strategy split | 35–40 / 35–40 / 20–25 | 15–20 / 45–50 / 30–35 | 35 / 35 / 30 | Claude is the outlier; Hermes & Copilot nearly identical |
| Q10 — probability dominance threshold | 33% | 25% | 40–50% | True three-way disagreement; no consensus |
| Q24 — whole-season composite | 35 / 37 / 28 | 15–20 / 45–50 / 30–35 | 35 / 35 / 30 | Largest divergence in the entire dataset |
| Q27 — variance from luck | 40–50% | 33–50% | 40–50% | All broadly agree; Claude hedges lower |
| Q6 — Faithful end-game certainty threshold | >75% | Declines to quantify | ≥70% | Hermes & Copilot converge; Claude refuses to quantify |

**Copilot's interpretation:** Hermes and Copilot frequently converge numerically — but this is not independent confirmation. Both systems produce modeled estimates without empirical grounding. Claude is more conservative, refusing to quantify when its simulation cannot support a number.

---

## 3. Divergence by Question Category

### A. Game Theory & Optimal Strategy (Q1–8)

**Strong convergence:** all three agree on:

- Mixed/exploratory voting early → deterministic voting late (Q1)
- Pooling equilibrium breaks down over time (Q4)
- Costly signals dominate cheap talk (Q5)
- Early accusations only make sense with strong evidence (Q8)

**Key divergences:**

**Q2 — Info-gathering → decision-forcing threshold**
- Hermes: 25% Traitor share
- Copilot: 25–30%
- Claude: rejects the premise; says the threshold is not sharp
- Copilot view: Claude's refusal is principled but less actionable.

**Q6 — Endgame thresholds**
- Hermes: >75% certainty
- Copilot: ≥70%
- Claude: declines to quantify
- Copilot view: Claude's refusal is again principled but leaves strategy underspecified.

**Q7 — Self-elimination**
- Hermes introduces a questionable statistic ("5–10% of Traitor wins involve self-banish plays").
- Copilot & Claude avoid unsupported numbers.

### B. Randomness, Probability & Structure (Q9–12)

This section contains the largest structural disagreements.

**Q9 — randomness vs social vs strategy**
- Claude: randomness is low (15–20%)
- Hermes & Copilot: randomness is high (35–40%)
- Copilot view: Claude's simulation likely underestimates randomness because it lacks shields, Seer, recruitment, and social dynamics.

**Q10 — probability dominance threshold**
- Claude: 25%
- Hermes: 33%
- Copilot: 40–50%
- Copilot view: this is the clearest three-way divergence and should be tested in simulation v2.

**Q12 — tie-break risk**
- Hermes & Copilot: tie-break risk should meaningfully influence voting.
- Claude: tie-break risk should not be overweighted.
- Copilot view: Claude's argument is coherent but contradicts practical game dynamics.

### C. Social Engineering & Deception (Q13–18)

**Strong convergence:** all three independently produce:

- A three-phase Traitor deception model (blend → redirect → emotional framing)
- A "stop reading faces" principle (Q14)
- Reverse-order recall as the best amateur interrogation technique (Q21)

**Key divergences:**

**Q15 — likability camouflage**
- Hermes claims a 15–20% empirical bonus — unsupported.
- Copilot & Claude avoid claiming empirical measurement.

**Q16 — engineered traps.** Three distinct, original traps:
- Claude: Controlled False Leak
- Hermes: Double-Blind Shield Test
- Copilot: Coordinated False Consensus Test
- Copilot view: this is productive divergence — three valid mechanisms with different psychological leverage points.

**Q18 — biggest amateur Traitor error**
- Claude & Copilot: over-engineering public behavior
- Hermes: over-talking in Traitor meetings
- Copilot view: Hermes answers a different question (private behavior), not the public error asked.

### D. Psychology & Logic Patterns (Q19–23)

**Strong convergence:** all three independently propose:

- A structured pre-vote dissent ritual (Q19)
- Reverse-order recall (Q21)
- Hypothetical reframing to revisit locked-in theories (Q22)

**Key divergence:**

**Q23 — vulnerable Faithful stage**
- Claude & Copilot: "Central → Threatening" transition
- Hermes: "Stage 3, Days 10–13" with specific day counts
- Copilot view: Hermes's day-count specificity is not evidence-based.

### E. Synthesis / Meta (Q24–28)

**Q24 — randomness/social/strategy split.** This is the single largest divergence:
- Claude: randomness low, social high
- Hermes & Copilot: randomness high, social moderate
- Copilot view: Claude's simulation biases its estimate; Hermes & Copilot rely on structural reasoning.

**Q25 — highest-leverage advice.** Traitor advice diverges:
- Claude & Copilot: "never originate, only amplify"
- Hermes: "silent Traitor meet protocol"

**Q26 — where guides fail.** Claude critiques its own earlier draft; Hermes & Copilot critique external guides only.

**Q28 — original trap.** Three distinct designs again — productive divergence.

---

## 4. Patterns in Reasoning

**Claude:** most cautious. Refuses to quantify when the model cannot support it. Simulation-anchored but the simulation is incomplete. Strong meta-analysis and self-critique.

**Hermes:** most confident numerically. Provides tables, percentages, decibans. Sometimes claims empirical grounding without evidence. Strong structural reasoning but occasionally over-precise.

**Copilot:** middle ground between rigor and usability. Explicitly labels numbers as modeled, not measured. Avoids unsupported empirical claims. Most consistent in hedging and uncertainty management.

---

## 5. High-Value Divergence Points for Simulation v2

These are the disagreements worth testing:

- **Q10 — probability dominance threshold:** 25% vs 33% vs 40–50%
- **Q12 — tie-break risk weighting:** should tie-break risk meaningfully influence voting?
- **Q24 — randomness vs social vs strategy:** which distribution best matches simulated outcomes?
- **Q6 — end-game certainty threshold:** is 70–75% the real tipping point?
- **Q15 — likability bonus:** does likability measurably distort suspicion?

---

## 6. Copilot's Final Synthesis

Across all 28 questions:

- Hermes and Copilot converge most often, but this is due to similar structural priors, not shared evidence.
- Claude is the outlier whenever simulation constraints prevent quantification.
- The most trustworthy answers are those where all three independently converge and the convergence aligns with external research (lie detection, conformity cascades, cognitive interviewing).
- The most important divergences (Q10, Q12, Q24) are mechanical, not psychological — meaning they can be tested directly in simulation.

---

## Note on this report's own accuracy

The Q9 row in Section 2's headline table lists Claude's answer as "15–20 / 45–50 / 30–35." That's not Claude's Q9 answer — Claude's actual Q9 answer gives only a single figure ("roughly 25–30% pure structural randomness," with the remainder unsplit between strategy and social/emotional dynamics). The "15–20/45–50/30–35" triplet is Claude's Q24 answer. This was caught and flagged when the report was first reviewed, and it's the same substitution error that later showed up independently in Hermes's `hermes_divergence_report.md`. Left uncorrected here deliberately, as the record of what Copilot actually produced — see `copilot_divergence_on_divergence.md` for the follow-on discussion of why this matters.
