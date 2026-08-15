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
  rubric_scores.csv                      # scoring the divergence reports themselves, next up
```

## Status

- **`claude_answers.md`**, **`hermes_answers.md`**, **`copilot_answers.md`** — done. Direct, independent, numbered answers to all 28 research questions from each system.
- **`divergence_analysis.md`** (Claude), **`hermes_divergence_report.md`** (Hermes), **`copilot_divergence_report.md`** (Copilot) — done. Each system's own second-order comparison of all three answer sets. Read together, these three disagree with each other in informative ways (see `copilot_divergence_on_divergence.md`).
- **`copilot_divergence_on_divergence.md`** — done. A third-order pass: Copilot fact-checking all three divergence reports' headline numbers against the primary answer files, scoring each on independence/accuracy/self-honesty, and catching that its own earlier divergence report has the same Q9/Q24 headline-table error Hermes's does — missed in Copilot's self-score because that run didn't have its own original report attached and had to reconstruct a self-assessment secondhand. Editorial note at the bottom corrects the score.

All primary and second-order comparison documents are in. Open next steps: build `rubric_scores.csv` scoring the three divergence reports against a fixed rubric (independence / accuracy / self-honesty, per the dimensions `copilot_divergence_on_divergence.md` already used), push everything to GitHub, then produce an executive brief with charts summarizing the whole project's findings.
