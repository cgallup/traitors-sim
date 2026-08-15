# AI Comparison

This folder is where the raw answers from each AI system go, once collected, so the eventual meta-analysis (see `docs/traitors_ai_research_questions.md`) is comparing real answers instead of predictions of divergence.

Suggested layout once fully populated:

```
ai_comparison/
  claude_answers.md         [done]
  copilot_answers.md        [done]
  hermes_answers.md         [done]
  divergence_analysis.md    [done]
  rubric_scores.csv         # per-question scores against the weighted rubric, if this gets extended further
```

## Status

- **`claude_answers.md`** — done. Direct, numbered answers to all 28 questions, written independently, with simulation-derived numbers flagged separately from reasoned estimates.
- **`hermes_answers.md`** — done. NVIDIA Nemotron 3 Ultra, via the Hermes agent harness, answered all 28 questions independently. Converted from raw terminal output to markdown; a few duplicated/truncated fragments from a copy-paste artifact were removed (verified against the complete versions elsewhere in the same response, nothing unique was lost).
- **`copilot_answers.md`** — done. After an earlier round where Copilot pivoted to building tooling (the rubric, the traps document, its own simulation proposal) instead of answering directly, this is Copilot's actual direct, numbered response to all 28 questions. Converted from an RTF export (Copilot's macOS app can't export documents natively) — only formatting was cleaned up, no content changed.
- **`divergence_analysis.md`** — done. The real comparison: question-by-question convergence/divergence across all three systems, a section on why Hermes and Copilot's numeric agreement isn't independent confirmation (both are unsourced estimates that happen to be close), where all three genuinely agree (and why those points are more trustworthy), and where they substantively disagree (Q10, Q12, Q18, and especially Q24 — the headline randomness/social/strategy split).

All three answer sets and the divergence analysis are done. Open next step, if this continues: build `rubric_scores.csv` to score all 28 x 3 answers against `docs/traitors_copilot_audit.md`'s evidentiary framework, or push Hermes/Copilot on justifying their Q24 confidence given neither derived it from data.
