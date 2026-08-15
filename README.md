# Traitors Project

Game-theory, psychology, and Monte Carlo analysis of *The Traitors* (UK format) see on wiki https://en.wikipedia.org/wiki/The_Traitors_(British_TV_series), built around comparing independent reasoning from multiple AI systems (Claude, Copilot, Hermes) against an actual runnable simulation.

## <span style="color:green">**See the PowerPoint for Executive Brief, and findings — [traitors_ai_comparison_brief.pptx](traitors_ai_comparison_brief.pptx)**</span>

## Structure

```
docs/            Strategy guide, the 28-question research set, and the audit of Copilot's early deliverables
sim/             The simulation engine (model.py) and the Monte Carlo runner (run_simulation.py)
analysis/        Real output from the simulation -- CSVs, plots, and a written results doc
ai_comparison/   Placeholder for Hermes / Copilot / Claude answers to the 28-question set, once collected
```

## Running the simulation

```bash
cd sim
pip install -r ../requirements.txt
python run_simulation.py
```

This runs 4,000-trial Monte Carlo sweeps over four parameters (starting Traitor count, herding/bandwagon strength, Traitor deflection skill, and guilt-leak rate) and writes CSVs + PNG plots into `analysis/`. `analysis/results.md` has the write-up of what came out of the last run, including one finding that contradicts the conventional "groupthink is bad for Faithfuls" wisdom in `docs/traitors_strategy_guide.md` — read the caveat in that section before taking it at face value.

## Status / how this project is organized

This repo grew out of a comparison exercise: the same set of 28 research questions about *The Traitors* was given to three different AI systems independently, to see where they converge, where they diverge, and which claims can actually be backed up versus which just sound confident. Two lessons drove the current structure:

1. **Specificity isn't evidence.** An earlier round of AI-generated "quantitative thresholds" (e.g. "Traitor advantage from common knowledge: ~20-30%") turned out to have no data, citation, or model behind them — see `docs/traitors_copilot_audit.md` for the full line-by-line audit. The simulation in `sim/` exists specifically to replace that kind of number with one that has a script behind it.
2. **A model's assumptions matter more than its output.** The herding-strength sweep in `analysis/results.md` produced a genuinely surprising result (more bandwagon voting *helped* Faithfuls in this model) that turned out to be an artifact of how the herding mechanic was built, not a real finding about groupthink. That's left in the results doc on purpose, with the explanation, rather than quietly fixed and rerun -- it's a useful example of why you read the model before trusting the chart.

## Contributing / next steps

See the "Suggested next iterations" section at the bottom of `analysis/results.md` for the concrete list of what v2 of the model should add (per-agent private belief, shields/Seer/recruitment mechanics, a proper false-consensus term for herding, and calibration against real season data if it's ever compiled).
