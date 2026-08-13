# Simulation Results (v1 model, 4,000 trials per configuration)

These numbers came out of running `sim/run_simulation.py` against `sim/model.py` — they're real output from an actual simulation, not asserted. Re-running produces slightly different numbers (Monte Carlo noise) but the same shape. Full CSVs and plots are in this folder alongside this file.

**Read the model's limitations (`sim/model.py` docstring) before treating any of this as a claim about the real show.** This is a toy model built to replace invented numbers with derived ones — it is not validated against actual Traitors seasons, and several real mechanics (shields, the Seer, recruitment, per-player private belief) aren't implemented yet. Treat everything below as "what this specific, simplified model predicts," not "what happens on TV."

## Baseline

22 players, 3 Traitors, default parameters: **Faithful win rate = 53.1%**, averaging 9.3 rounds per game.

That's close to a coin flip, which is a reasonable sanity check — it means the model isn't trivially rigged toward either side by construction.

## Traitor count vs. Faithful win rate

| Traitors (of 22) | Faithful win rate | Mean rounds |
|---|---|---|
| 2 | 68.6% | 8.56 |
| 3 | 53.1% | 9.31 |
| 4 | 34.1% | 9.55 |
| 5 | 20.1% | 9.35 |

This is the clearest, least surprising result: each additional Traitor is worth roughly 15-19 points of win probability in this model. It also gives a real answer to one of the 28 questions ("does the Traitor:Faithful ratio at the start matter more than skill?") — in this model, yes, enormously; going from 2 to 5 Traitors swings the outcome from a Faithful-favored game to a heavily Traitor-favored one, before any strategy is even considered. Compare this to whatever number Hermes or Copilot give for the same question — this is a real one to check theirs against.

## Herding / bandwagon strength vs. Faithful win rate

| Herding strength | Faithful win rate |
|---|---|
| 0.0 (independent voting) | 38.1% |
| 0.2 | 43.3% |
| 0.4 | 47.9% |
| 0.6 (baseline) | 53.1% |
| 0.8 | 56.2% |
| 1.0 (strong bandwagon) | 58.6% |

**This result is worth sitting with, because it contradicts the conventional wisdom in the strategy guide** — the widely repeated claim (mine included) that groupthink/conformity hurts Faithfuls. In this model, more herding *helps* the Faithful side.

Here's why, and why that's a limitation rather than a refutation: in this model, "herding" means suspicion snowballs toward whoever *already* has the most suspicion — and because true Traitors accumulate real suspicion over time (the `guilt_leak_rate` term) faster than noise accumulates on innocent players, the highest-suspicion player is usually already the correct target. Herding here just accelerates convergence onto a signal that's already mostly right. It does **not** model the real-world failure mode described in the source articles — early impressions, likability, and social status creating a false consensus *before* real evidence exists. That's a systematic bias this version of the model doesn't include yet. The honest conclusion isn't "groupthink is actually good" — it's "whether herding helps or hurts depends entirely on whether the thing being herded toward is already correlated with guilt, which is exactly the kind of assumption that needs to be modeled explicitly rather than asserted either way." A v2 model with an explicit "false early consensus" term (suspicion that snowballs from likability/social factors, uncorrelated with actual guilt) would likely reverse this finding, and building that is a good next step.

## Traitor deflection skill vs. Faithful win rate

| Deflection effect | Faithful win rate |
|---|---|
| 0.0 (no deflection) | 81.9% |
| 0.05 (baseline) | 53.1% |
| 0.10 | 27.1% |
| 0.15 | 18.1% |
| 0.20 | 13.8% |

This is the single most sensitive parameter in the model. Traitor deflection skill — the ability to redirect suspicion onto an innocent Faithful — moves the win rate more per unit than any other parameter tested. This lines up directionally with the qualitative research summarized in the strategy guide (deflection/social engineering as the highest-leverage Traitor tool) and gives it an actual gradient instead of just a direction.

## Guilt leak rate (how fast real "tells" accumulate) vs. Faithful win rate

| Guilt leak rate | Faithful win rate |
|---|---|
| 0.0 (no real tells leak at all) | 13.2% |
| 0.025 | 23.4% |
| 0.05 (baseline) | 53.1% |
| 0.10 | 86.7% |
| 0.20 | 97.6% |

This is the model's version of the lie-detection research cited in the strategy guide: if Traitors leaked zero real behavioral signal, Faithfuls would almost always lose (13.2%), which matches the "humans are barely better than chance at lie detection" finding qualitatively. The win rate is extremely sensitive to this parameter — small improvements in a Faithful's ability to extract real signal (the reverse-chronological questioning, specificity traps, etc. from the strategy guide) would, if this model is even roughly right, matter more than almost anything else in the game.

## What this actually replaces

Compare these to the numbers Copilot generated without running anything:

| Claim | Copilot (asserted, no basis) | This model (simulated) |
|---|---|---|
| Traitor advantage from common knowledge | "~20-30% increased win probability" | Not directly comparable — but going from 2→5 Traitors alone swings win rate by ~48 points, dwarfing any single "information advantage" framing |
| Suspicion update per costly signal | "+5-15%" | Depends entirely on `guilt_leak_rate` and `deflection_effect`, which range from near-zero to dominant effect depending on values — there is no single correct number, which is itself the finding |
| Endgame stop threshold | "≥70% confidence" | The model's stand-in heuristic uses a suspicion-gap threshold (0.15) chosen arbitrarily for v1 — flagged as a placeholder in the code, not offered as a real answer |

The point isn't that this model's numbers are "the truth" either — it's a simplified toy model with documented gaps. The point is that every number above has a script behind it that you can read, change, and re-run, instead of a sentence that sounds confident.

## Suggested next iterations

1. Add a "false early consensus" term to the herding mechanic (suspicion that snowballs from likability/social factors uncorrelated with guilt) to properly test whether groupthink helps or hurts once it isn't implicitly tracking real signal.
2. Move from one shared public suspicion score to per-agent private belief, so individual Faithfuls can genuinely disagree — this is the biggest fidelity gap in v1.
3. Add shields, the Seer, and recruitment as explicit mechanics and re-run the sweeps to see which findings above survive.
4. Calibrate `murder_threat_weight`, `murder_likability_cost`, and the other placeholder constants against actual season data (voting patterns, murder order) if that's ever compiled, instead of leaving them at plausible-looking defaults.
