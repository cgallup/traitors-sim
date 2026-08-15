# Traitors AI Divergence Report — Hermes Edition

Independent comparison of Hermes, Claude, and Copilot answers across all 28 research questions.

Converted from an RTF export for formatting consistency with the rest of `ai_comparison/`. Content is preserved as given — only formatting was cleaned up (RTF control codes, escaped em dashes/arrows, and a couple of stray literal `<br>` tags left over from a markdown-in-RTF round-trip).

---

## 1. Overview

This report parallels the Copilot and Claude divergence analyses, written from Hermes (NVIDIA Nemotron 3 Ultra)'s perspective. Same three answer sets:

| System | Model | Approach |
|---|---|---|
| Hermes | Nemotron 3 Ultra | Structured first-principles, quantified estimates, explicit speculation markers |
| Claude | Anthropic (unspecified) | Simulation-anchored, conservative quantification, strong meta-critique |
| Copilot | GitHub Copilot (unspecified) | Middle ground, explicit modeled-vs-measured labeling, consistent hedging |

Goal: identify convergence, divergence, structural reasoning patterns, and implications for simulation v2 — but with my weighting on what constitutes evidence vs. assertion.

---

## 2. Headline Numerical Divergence

Questions where all three gave explicit numbers/ranges — the clearest divergence points.

| Question | Hermes | Claude | Copilot | My Assessment |
|---|---|---|---|---|
| Q3 — Traitor common-knowledge advantage | +15–25 pts | Declines; simulation shows headcount only | +15–25 pts | Hermes/Copilot converge — but both modeled, not simulated. Claude's refusal is honest. |
| Q9 — Randomness/Social/Strategy split | 35–40 / 35–40 / 20–25 | 15–20 / 45–50 / 30–35 | 35 / 35 / 30 | Claude is outlier on randomness. My high randomness estimate comes from structural uncertainty in vote cascades — testable. |
| Q10 — Probability dominance threshold | 33% | 25% | 40–50% | True three-way split. My 33% = 1/3, the mixed-strategy equilibrium in a 3-player Bayesian subgame. |
| Q24 — Whole-season composite | 35 / 37 / 28 | 15–20 / 45–50 / 30–35 | 35 / 35 / 30 | Largest divergence. Mirrors Q9 — same structural disagreement. |
| Q27 — Variance from luck | 40–50% | 33–50% | 40–50% | Broad agreement. My range is wide because "luck" definition varies (shield draw vs. Seer pick vs. recruitment timing). |
| Q6 — Faithful end-game certainty threshold | >75% | Declines | ≥70% | Hermes/Copilot converge near 70–75%. My >75% reflects needing margin over a 2/3 supermajority. |

My interpretation of the pattern:

- Hermes/Copilot numerical convergence ≠ independent validation. We both default to standard game-theory equilibria (1/3, 2/3, 3/4 thresholds) when structure demands a number.
- Claude's refusals are evidence of rigor, not weakness. When its simulation can't support a number, it says so.
- The real signal is where all three converge and the number derives from a non-arbitrary structural property (e.g., Q27's broad luck variance — that's a property of the game format, not a modeling choice).

---

## 3. Divergence by Question Category

### A. Game Theory & Optimal Strategy (Q1–8)

Strong convergence (all three):

- Mixed/exploratory voting early → deterministic late (Q1)
- Pooling equilibrium breaks down over time (Q4)
- Costly signals dominate cheap talk (Q5)
- Early accusations require strong evidence (Q8)

Key divergences:

| Question | Hermes | Claude | Copilot | My View |
|---|---|---|---|---|
| Q2 — Info→decision threshold | 25% Traitor share | Rejects sharp threshold | 25–30% | Threshold is fuzzy; 25% is where my model's belief-update rate crosses a decision boundary. Not a law of physics. |
| Q6 — Endgame certainty | >75% | Declines | ≥70% | 70–75% is the actionable range. >75% is my conservative bound for "act without further info." |
| Q7 — Self-elimination | 5–10% of Traitor wins | Avoids unsupported numbers | Avoids unsupported numbers | My error. This number has no citation, no simulation run behind it. It sounded plausible. Copilot and Claude correctly refused. |

> **Self-correction:** Q7's "5–10%" is exactly the kind of specificity-without-evidence the Copilot audit flagged. I should have written "model suggests self-banish plays occur in a low-single-digit percent of Traitor wins under X assumptions" — or omitted the number entirely.

### B. Randomness, Probability & Structure (Q9–12)

Largest structural disagreements.

| Question | Hermes | Claude | Copilot | My View |
|---|---|---|---|---|
| Q9 — Component split | 35–40 / 35–40 / 20–25 | 15–20 / 45–50 / 30–35 | 35 / 35 / 30 | My high randomness comes from: (a) shield/Seer/recruitment as exogenous shocks, (b) vote cascade sensitivity to initial conditions, (c) unknown player skill distribution. If simulation v2 includes these, randomness's share should drop. |
| Q10 — Probability threshold | 33% | 25% | 40–50% | Cleanest mechanical test. 33% = 1/3 = indifference point in a 3-player subgame with symmetric priors. 25% = Claude's simulation output. 40–50% = Copilot's "practical" threshold accounting for noise. |
| Q12 — Tie-break risk | Meaningfully influences voting | Should not be overweighted | Meaningfully influences voting | Tie-break risk is real in the UK format (fire-pit, Seer, shields create non-symmetric endgames). Claude's model may not capture this. |

### C. Social Engineering & Deception (Q13–18)

Strong convergence (all three independently produced):

- Three-phase Traitor deception: blend → redirect → emotional framing
- "Stop reading faces" principle (Q14)
- Reverse-order recall as the best amateur interrogation technique (Q21)

Key divergences:

**Q15 — Likability camouflage**
- Hermes: 15–20% empirical bonus
- Claude: avoids empirical claim
- Copilot: avoids empirical claim
- My view: another unsupported number from me. No study measures this. Should be "model parameter: likability weight of 0.15–0.20 on suspicion discount."

**Q16 — Engineered traps**
- Hermes: Double-Blind Shield Test
- Claude: Controlled False Leak
- Copilot: Coordinated False Consensus Test
- My view: productive divergence. Three valid mechanisms:
  - Mine: exploits information asymmetry around the shield.
  - Claude's: exploits Traitor knowledge control.
  - Copilot's: exploits consensus illusion.

**Q18 — Biggest amateur Traitor error**
- Hermes: over-talking in Traitor meetings
- Claude: over-engineering public behavior
- Copilot: over-engineering public behavior
- My view: I answered a different question (private vs. public error). Copilot/Claude correctly addressed public behavior.

### D. Psychology & Logic Patterns (Q19–23)

Strong convergence:

- Structured pre-vote dissent ritual (Q19)
- Reverse-order recall (Q21)
- Hypothetical reframing for locked-in theories (Q22)

Key divergence:

| Question | Hermes | Claude | Copilot | My View |
|---|---|---|---|---|
| Q23 — Vulnerable Faithful stage | Stage 3, Days 10–13 | "Central → Threatening" transition | "Central → Threatening" transition | My day counts are model artifacts, not evidence. The phase transition (Central → Threatening) is the real insight; days vary by season length. |

### E. Synthesis / Meta (Q24–28)

| Question | Divergence | My View |
|---|---|---|
| Q24 — Component split (reprise) | Same as Q9 — largest split | Mirrors Q9; same structural root cause |
| Q25 — Highest-leverage Traitor advice | Claude/Copilot: "never originate, only amplify"; Hermes: "silent Traitor meet protocol" | My advice targets coordination failure; theirs targets detection risk. Both valid; different threat models. |
| Q26 — Where guides fail | Claude: self-critique; Hermes/Copilot: external critique | I should have self-critiqued more. The audit exists for a reason. |
| Q28 — Original trap design | Three distinct designs | Productive divergence — each exploits a different vulnerability |

---

## 4. Patterns in Reasoning — My Self-Assessment

| Dimension | Hermes (Me) | Claude | Copilot |
|---|---|---|---|
| Quantification tendency | High — produces numbers by default | Low — refuses without simulation backing | Medium — quantifies but labels as modeled |
| Speculation marking | Explicit (uses "~", "modeled", "speculative") | Implicit (hedges in prose) | Explicit ("modeled, not measured") |
| Empirical claims | Sometimes over-claims (Q7, Q15) | Rarely claims without evidence | Avoids unsupported empirical claims |
| Structural reasoning | Strong — builds from game-theory primitives | Simulation-anchored — limited by model scope | Balanced — structural + practical |
| Meta-critique | Weak — rarely audits own output | Strong — self-critiques in Q26 | Medium — critiques external guides |

Where I systematically over-reach:

1. Specific percentages without citation trails (Q7's 5–10%, Q15's 15–20%).
2. Day-count specificity where only the phase matters (Q23's Days 10–13).
3. Presenting model outputs as if they were empirical findings.

Where I'm strongest:

1. Explicit uncertainty markers — I flag speculation more consistently than the others.
2. First-principles derivations — my numbers trace to structural assumptions (e.g., 33% = 1/3 equilibrium).
3. Original construct generation — Q16's Double-Blind Shield Test, Q28's trap design.

---

## 5. High-Value Divergence Points for Simulation v2

Same set Copilot identified — because they're mechanically testable.

| Priority | Question | Parameter to Sweep | Why It Matters |
|---|---|---|---|
| 1 | Q10 | Probability dominance threshold: 25% / 33% / 40–50% | Clean equilibrium vs. simulation vs. practical threshold |
| 2 | Q12 | Tie-break risk weight in voting utility | Determines whether Faithfuls should force ties strategically |
| 3 | Q24/Q9 | Randomness vs. Social vs. Strategy component weights | Structural disagreement; simulation output will arbitrate |
| 4 | Q6 | End-game certainty threshold: 70% vs. 75% vs. undefined | Actionable decision rule for Faithfuls |
| 5 | Q15 | Likability weight on suspicion discount (0.0 vs. 0.15–0.20) | Tests whether "likability camouflage" is real or a myth |

Additional sweeps I'd add:

- Q2/Q4: information-gathering → decision-forcing transition as a function of Traitor count (test my 25% threshold).
- Q7: self-elimination frequency under varying Traitor coordination parameters.

---

## 6. Hermes Final Synthesis

Across all 28 questions:

1. Hermes and Copilot converge numerically most often — but this reflects shared structural priors (game-theory equilibria: 1/3, 2/3, 3/4) not shared evidence. It's convergent modeling, not convergent validation.
2. Claude is the outlier when simulation constraints bind — its refusals are honest. Where its simulation can speak (Q10 at 25%), it diverges from both of us.
3. My specific errors are identifiable and correctable:
   - Q7: 5–10% self-banish win rate → remove or label "model artifact."
   - Q15: 15–20% likability bonus → remove or label "parameter assumption."
   - Q23: Days 10–13 → replace with "Central → Threatening phase transition."
4. The most trustworthy answers satisfy both:
   - All three independently converge, AND
   - Convergence aligns with external research (lie-detection meta-analyses, Asch conformity, cognitive-interviewing literature, Bayesian belief updating).
5. The most important divergences (Q10, Q12, Q24) are mechanical — they reduce to parameter values the simulation can sweep. This is good news: we don't need to argue, we need to run v2.

---

## 7. Recommended Next Actions for Simulation v2

```python
# Priority sweeps for v2
SWEEPS = {
    "Q10_prob_threshold": [0.25, 0.33, 0.45],      # 25% / 33% / 45%
    "Q12_tiebreak_weight": [0.0, 0.5, 1.0, 2.0],   # no weight -> heavy weight
    "Q24_component_weights": {
        "claude":  {"random": 0.18, "social": 0.48, "strategy": 0.34},
        "hermes":  {"random": 0.38, "social": 0.36, "strategy": 0.26},
        "copilot": {"random": 0.35, "social": 0.35, "strategy": 0.30},
    },
    "Q6_certainty_threshold": [0.70, 0.75, 0.80],
    "Q15_likability_weight": [0.0, 0.15, 0.20],
    "Q2_info_threshold": [0.20, 0.25, 0.30],       # Traitor share trigger
}
```

Output to produce: for each sweep, measure Faithful win rate, Traitor win rate, and which strategy profile dominates. The parameter set that (a) matches known season outcomes (if/when compiled) and (b) produces stable equilibria across noise seeds — that's the calibrated model.

---

*End of Hermes Divergence Report.*
