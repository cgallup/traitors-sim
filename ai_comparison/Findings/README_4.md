# AI Comparison

This folder is where the raw answers from each AI system go, once collected, so the eventual meta-analysis (see `docs/traitors_ai_research_questions.md`) is comparing real answers instead of predictions of divergence.

Suggested layout once fully populated:

```
ai_comparison/
  claude_answers.md                      [done]
  copilot_answers.md                     [done]
  hermes_answers.md                      [done]
  divergence_analysis.md                 [done]   Claude's 28-answer comparison
  copilot_divergence_report.md           [done]   Copilot's 28-answer comparison
  hermes_divergence_report.md            [done]   Hermes's 28-answer comparison
  copilot_divergence_on_divergence.md    [done]   Copilot's third-order comparison of the above three
  rubric_scores.csv                      [done]   Independence/accuracy/self-honesty scores for the 3 divergence reports
```

Chart source + PNGs: `analysis/divergence_charts/` (`make_charts.py` regenerates all three from `rubric_scores.csv` and the answer files).

## Status

- **`claude_answers.md`**, **`hermes_answers.md`**, **`copilot_answers.md`** — done. Direct, independent, numbered answers to all 28 research questions from each system.
- **`divergence_analysis.md`** (Claude), **`hermes_divergence_report.md`** (Hermes), **`copilot_divergence_report.md`** (Copilot) — done. Each system's own second-order comparison of all three answer sets. Read together, these three disagree with each other in informative ways (see `copilot_divergence_on_divergence.md`).
- **`copilot_divergence_on_divergence.md`** — done. A third-order pass: Copilot fact-checking all three divergence reports' headline numbers against the primary answer files, scoring each on independence/accuracy/self-honesty, and catching that its own earlier divergence report has the same Q9/Q24 headline-table error Hermes's does — missed in Copilot's self-score because that run didn't have its own original report attached and had to reconstruct a self-assessment secondhand. Editorial note at the bottom corrects the score.
- **`rubric_scores.csv`** — done. Independence / factual-accuracy / epistemic-self-honesty scores (0–5 each) for all three divergence reports, scored by Claude with an evidence column per row. **Caveat: Claude scoring its own `divergence_analysis.md` alongside the other two is a real conflict of interest** — the accuracy sub-score was self-verified against the primary answer files in the same session that wrote it, not adversarially checked by a second party the way Hermes's and Copilot's numbers were cross-checked by Copilot's third-order report. Treat Claude's 14/15 as the least independently-verified number in this file; if this continues, the most useful next check would be having Hermes or Copilot re-score `divergence_analysis.md` the same way this file scores them.
- **`analysis/divergence_charts/`** — done. Three pie charts: the 28-question convergent/divergent/productive-divergence breakdown, Q24's randomness/social/strategy split by system, and the rubric score share. Built with the dataviz skill's validated 3-color palette; script and methodology notes included so the charts can be regenerated if any underlying number changes.

All primary and second-order comparison documents, the rubric, and the key-findings charts are done. Open next steps: push everything to GitHub, then assemble the executive brief that ties it all together.
