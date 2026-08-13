# AI Comparison

This folder is where the raw answers from each AI system go, once collected, so the eventual meta-analysis (see `docs/traitors_ai_research_questions.md`) is comparing real answers instead of predictions of divergence.

Suggested layout once populated:

```
ai_comparison/
  claude_answers.md
  copilot_answers.md
  hermes_answers.md
  rubric_scores.csv        # scores per system per question, using the (weighted) rubric
  divergence_analysis.md   # the real meta-analysis, once all three answer sets exist
```

Nothing is in here yet because, as of this repo's creation, only Claude has answered the full 28-question set directly (see the main project conversation) -- Copilot pivoted to building tooling (the rubric, the traps, this simulation) before answering the original questions, and Hermes's answers hadn't been shared back yet either.
