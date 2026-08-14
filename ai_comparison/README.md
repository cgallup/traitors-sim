# AI Comparison

This folder is where the raw answers from each AI system go, once collected, so the eventual meta-analysis (see `docs/traitors_ai_research_questions.md`) is comparing real answers instead of predictions of divergence.

Suggested layout once fully populated:

```
ai_comparison/
  claude_answers.md         [done]
  copilot_answers.md        [pending]
  hermes_answers.md         [pending]
  rubric_scores.csv         # scores per system per question, using the (weighted) rubric
  divergence_analysis.md    # the real meta-analysis, once all three answer sets exist
```

## Status

- **`claude_answers.md`** — done. Direct, numbered answers to all 28 questions, written independently, with simulation-derived numbers flagged separately from reasoned estimates.
- **Copilot** — pivoted to building tooling (the rubric, the traps document, its own simulation proposal) before ever answering the original 28 questions directly. Still pending.
- **Hermes** — blocked on a local Docker daemon outage as of the last status check (`nemoclaw` sandbox stuck in `Error` phase). Still pending.

The real divergence analysis (as opposed to the predicted-difficulty version in `docs/traitors_ai_research_questions.md`'s companion meta-analysis) can't be written honestly until all three answer sets exist side by side.
