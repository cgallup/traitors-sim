# Divergence Analysis — Claude vs. Hermes vs. Copilot

All three systems answered the same 28-question set (`docs/traitors_ai_research_questions.md`) independently, with no visibility into each other's answers. This is the comparison the project was built to produce. It covers where the three converge, where they diverge, and — the more useful question — *why* they diverge: different reasoning, or just different confidence dressed up to look like different reasoning.

A note on method: this document was written by Claude, one of the three subjects being compared. Where a judgment call favors Claude's own answers, that's flagged explicitly rather than asserted neutrally.

---

## 1. Headline numbers, side by side

The handful of questions where all three gave a specific number or range:

| Question | Claude | Hermes | Copilot |
|---|---|---|---|
| Q3 — common-knowledge advantage to Traitors | Declined to isolate a number; simulation shows headcount alone costs Faithfuls 15.5–19 points per added Traitor, but that conflates raw numbers with coordination advantage | +15–25 points (broken into +8–12 coordination, +5–8 alibi, +2–5 recruitment signaling) | +15–25 points (35–40% baseline win rate → 55–65% with coordination) |
| Q9 — randomness / social / strategy, typical season | ~25–30% randomness; rest split, not cleanly separated | 35–40% / 35–40% / 20–25% | ~30–40% / ~30–40% / ~20–30% (stated composite ~35/35/30) |
| Q10 — ratio where probability starts to dominate | ~25% of remaining field | 33% (1:2 ratio) | 40–50% |
| Q24 — season composite: randomness / social / strategy | **~15–20% / ~45–50% / ~30–35%** | **35% / 37% / 28%** | **~35% / ~35% / ~30%** |
| Q27 — variance from luck alone, equally skilled groups | "a third to half" (~33–50%) | 40–50% | 40–50% |
| Q6 — Faithful "end game" confidence threshold | Declined to give a hard number; framed as marginal-value comparison, not a threshold | Varies by player count; roughly >75% (">3:1 odds") at final 3 | ≥70% |

Two things jump out. First, Hermes and Copilot land within a few points of each other on every single row — despite supposedly reasoning independently. Second, Claude is the outlier on Q24, the single most important number in the whole set, and is also the only one of the three that flatly declined to give a point estimate on two separate questions (Q3, Q6) rather than produce one anyway.

Both of those are worth unpacking rather than taking at face value.

---

## 2. Section-by-section comparison

### A. Game Theory & Optimal Strategy (Q1–8)

- **Q1 (Nash-like equilibrium):** All three converge on the same shape — mixed/exploratory voting early, near-deterministic voting late — using different vocabulary (Claude: "threshold mixed strategy"; Hermes: posterior-threshold voting with explicit P(Traitor) math; Copilot: "weighted suspicion score"). Genuine convergence on the underlying model, not just the words.
- **Q2 (info-gathering → decision-forcing threshold):** Claude explicitly pushes back on the premise ("I don't think there's a sharp threshold... more like a continuous cost curve"). Hermes and Copilot both accept the premise and supply one anyway — Hermes at exactly 25% Traitor share, Copilot at ~25–30%. Claude is the only one that treats "is there a threshold" as an open empirical question rather than answering the question as asked.
- **Q3:** Covered above. Notable that Hermes's number is presented as a *decomposition* (three additive components summing to the same range Copilot gives as a single holistic estimate) — the decomposition looks more rigorous but isn't more evidenced; it's the same unsourced range with a story attached.
- **Q4 (pooling equilibrium stability):** Strong convergence — all three say pooling (Traitor mimicking anxious Faithful) works early/mid and breaks down late, and all three name the same mechanism: behavior compared *across time* is what breaks it, not any single tell. Claude ties this to its simulation's `guilt_leak_rate` parameter; Hermes and Copilot describe the same idea qualitatively ("cognitive load of sustained performance," "long-term consistency").
- **Q5 (signal ranking):** All three produce the *identical ordering*: Seer volunteering / shield sacrifice > vote against an ally > silence > verbal claim. This is the strongest convergence in the whole set — three independent systems, same five items, same order. Hermes attaches specific belief-shift percentages to each (+30–40%, +25–35%, etc.); Claude and Copilot describe the same ranking qualitatively without numbers. The ranking is likely trustworthy (it follows directly from costly-signaling logic, which is well-established game theory); Hermes's specific percentages are decoration, not additional evidence.
- **Q6:** Claude declines to give a threshold; Hermes and Copilot both give one (≥70–75%), and Hermes further complicates its own answer with a phase-dependent "paradox" case at final 3. Worth testing directly in the simulation rather than resolving by comparing confident-sounding prose.
- **Q7 (self-elimination transfer from Werewolf research):** All three agree the clean Werewolf result ("self-elimination is dominated") breaks in Traitors specifically because of recruitment, shields, and the Seer — and all three name the same three mechanics. Hermes adds an invented-looking statistic ("5–10% of Traitor wins involve a deliberate self-banish/recruit play") with no basis given; Claude and Copilot stop at the qualitative claim.
- **Q8 (early accusation vs. late reveal):** Broad convergence — early is better with strong, hard-to-dismiss evidence; late is better when evidence is still forming. Hermes is the most decisive, asserting late reveal "dominates" unless P(Traitor)>0.7; Claude and Copilot present it as a genuine trade-off without picking a winner.

### B. Randomness, Probability & Structure (Q9–12)

- **Q9:** Covered above — Claude is the low-randomness outlier.
- **Q10:** Claude (~25%), Hermes (33%), Copilot (40–50%) — a real three-way spread, not just noise. Claude's number comes closest to actually being anchored to something (the simulation's 5-of-22 sweep point), though even Claude labels it a "hypothesis from one simplified model."
- **Q11 (Bayesian updating a human can actually do):** All three propose the same core mechanism — a running score per player, nudged by discrete evidence categories, not full Bayesian math. Hermes goes furthest into rigor, giving actual log-odds-in-decibans math with a memorizable likelihood-ratio table. Copilot gives the odds-form algebra without applying it to specific evidence types (its LR examples in Q11 are more generic than Hermes's). Claude deliberately stays at "1–5 heat score, capped per-round movement" and does not attempt real Bayesian math, on the reasoning that it's the only version an actual person could run at a table under time pressure. This is a genuine design disagreement, not just a confidence difference: Hermes is optimizing for rigor, Claude is optimizing for usability.
- **Q12 (tie-break risk):** Genuine disagreement. Copilot and Hermes both say factor it in meaningfully (Hermes quantifies at 5–10% of vote weight, with an explicit tie-probability calculation). Claude argues the opposite — that overweighting tie-break risk is a mistake, because situations where a tie is likely are already low-evidence situations, and gaming your vote around a hypothetical tie is a self-inflicted distortion. This is a real, substantive disagreement worth flagging rather than averaging away.

### C. Social Engineering & Deception (Q13–18)

- **Q13 (deception playbook):** Strong structural convergence — all three independently produce a three-phase playbook (blend/build trust early → redirect without originating mid-game → emotional framing + selective sacrifice late). Hermes is the most operationally detailed (a phase-by-phase table with specific scripted lines); Claude and Copilot stay a level more abstract. Same underlying strategy, different resolution.
- **Q14 (what to optimize for instead of lie-reading):** Near-total convergence — all three say track costly signals, patterns over time, and who benefits from murders/banishments, instead of trying to read faces. This is the most consistent answer in the entire set across all three systems.
- **Q15 (discounting likability):** Convergent in mechanism (separate "I like them" from "I trust them," gate suspicion changes on costly/structural evidence only). Hermes attaches a specific number to likability's effect (+15–20% P(Faithful), described as "empirically observed in UK series" — this is worth flagging as the single most concerning unsupported claim in Hermes's answers, since "empirically observed" implies a real dataset that doesn't exist anywhere in this project). Claude and Copilot both describe the same bias without claiming it's measured.
- **Q16 (engineered trap):** This is where the three genuinely diverge productively. Claude's "controlled false leak" (plant fake evidence in a subgroup, watch for off-channel leakage or a shifted murder/vote target), Hermes's "Double-Blind Shield Test" (engineer a situation where any Traitor murder choice leaks information about what they know), and Copilot's "Coordinated False Consensus Test" (fake bandwagon on an innocent, watch who overcommits) are three mechanically distinct designs. All three share a common design principle — force a reaction that's costly or informative regardless of which way it goes — but arrived at genuinely different concrete mechanisms. This is the kind of divergence the whole exercise was meant to surface.
- **Q17 (mindguarding detection):** Strong convergence on the underlying signal (who consistently shuts down or redirects a specific line of inquiry), differing mainly in presentation — Hermes gives a script-response table, Copilot lists trigger phrases, Claude stays at the pattern-level description.
- **Q18 (biggest amateur Traitor error):** All three converge on the same failure mode from different angles: Copilot calls it "over-engineering behavior," Claude calls it "overcorrecting into performed helpfulness," Hermes calls it "over-participating in Traitor-meet strategy discussions." Copilot and Claude are describing the same public-facing error; Hermes's answer is actually about a different failure point (what Traitors do in their private meetings, not at the Round Table) — worth noting this is a partial divergence in what question was actually answered, not just in the answer.

### D. Psychology & Logic Patterns (Q19–23)

- **Q19 (interrupting conformity cascades):** Strong convergence — all three propose a structured pre-vote pause that forces the group to generate counter-evidence or doubt before voting, differing only in phrasing (Claude: "walk me through the actual evidence"; Hermes: "one reason you might be wrong, one sentence each"; Copilot: "structured devil's advocate round"). Independently arriving at essentially the same intervention is a reasonably strong signal this is actually a good idea, not just a shared training-data artifact — it's also directly supported by real conformity-cascade research (forcing dissent generation breaks cascades), so this convergence has outside grounding.
- **Q20 (exploitable biases beyond confirmation/overconfidence):** Convergent core (halo effect and sunk cost both appear in all three) with different fourth/fifth picks — Claude adds recency effect and fundamental attribution error; Hermes adds availability heuristic, illusory truth effect, base rate neglect, reactance, and outcome bias (the longest list by far); Copilot adds anchoring and in-group bias. No contradictions, just different sampling from a real, well-established list of cognitive biases — this is a case where more coverage (Hermes) is straightforwardly better than a shorter list, not a sign of unreliability.
- **Q21 (amateur interrogation technique):** The strongest convergence of the entire set. All three independently landed on the same core technique — reverse-order recall combined with specific, checkable follow-up questions — described using nearly identical justification (fabricated stories are built forward and crack under reversal; genuine memory doesn't). This is real cognitive-interviewing research, and all three cite it correctly without contradiction.
- **Q22 (revisiting a locked-in theory):** Convergent in strategy (frame as protecting the group / adding a hypothesis, not attacking the current one) with different scripts. No real disagreement here.
- **Q23 (stages of social standing, most vulnerable point):** All three propose a similar staged model and land on essentially the same danger zone — the transition into visibility/influence, before enough trust or evidence has been banked to survive a coordinated push. Copilot's labels ("Central → Threatening") and Claude's ("into 'threatening'") describe the same transition; Hermes's stage model is more granular (5 stages with day-count ranges) and names the same zone "Stage 3, Days 10–13" — the day-count specificity is the kind of precision that sounds like data but is a plausible-sounding guess dressed as one.

### E. Synthesis / Meta (Q24–28)

- **Q24:** Covered above — the biggest real divergence in the set.
- **Q25 (single highest-leverage advice):** Convergent in substance for the Faithful (track costly signals/patterns, don't trust a single moment) across all three. For the Traitor, Claude and Copilot converge tightly ("never originate, only amplify" / "let real Faithfuls do the heavy lifting"); Hermes's Traitor advice is procedural rather than behavioral ("say nothing in the Traitor meet, pre-agree a mechanical kill rule") — a genuinely different piece of advice, not a rephrasing.
- **Q26 (where existing guides get it wrong):** All three converge on the same core critique — guides overweight "reading people" despite near-chance lie-detection accuracy. Claude's answer is structurally different from the other two: it explicitly critiques its own earlier draft ("mine included, in its first draft") and names a specific internal tension in strategy-guide writing generally (asserting both "lie detection is near-chance" and "watch for behavioral tells" in the same document without resolving it). Hermes and Copilot both critique guides in general but don't apply the critique reflexively to their own prior output.
- **Q27:** Covered above — genuine convergence (~33–50% range across all three, though Claude's phrasing hedges lower).
- **Q28 (original trap):** Three genuinely distinct designs — Claude's "Forced Prediction Test" (privately predict the next banishment before consensus forms, check who was suspiciously accurate with vague reasoning), Hermes's "Recruitment Canary" (tell two rival factions each that the other is the recruitment target, watch for behavioral flips), and Copilot's "Delayed Alignment Test" (announce a held-back suspicion, watch who waits to see if it's safe before aligning). Like Q16, this is real, productive divergence — three different mechanisms, no overlap, each internally coherent. This is the question the whole comparison exercise was built to produce, and it delivered.

---

## 3. The pattern underneath the numbers

Three things matter more than any single question's answer:

**Hermes and Copilot's numeric convergence is not independent confirmation.** On Q3, Q9, and Q27, Hermes and Copilot land within a few points of each other on numbers that neither can actually source — no cited data, no simulation, no measurement, in either case. Two systems reaching the same unsupported number isn't evidence the number is right; it's more likely both are drawing on similar priors about what a "typical" game-show randomness/skill split sounds plausible, the same way two people guessing a stranger's age might both say "around 30" without either having any real information. The one place in this whole set where a number is actually derived rather than guessed — Claude's simulation-backed figures in Q3 and Q9 — is also the place Claude diverges most from the other two, which is the opposite of what you'd expect if the convergence meant anything.

**Confidence and evidence are not the same axis, and Hermes is the clearest example of the gap.** Hermes's answers are formatted as tables with specific percentages, log-odds-in-decibans math, and phrases like "empirically observed in UK series" (Q15) attached to numbers that have no more basis than Copilot's or Claude's hedged prose versions of the same claims. The formatting reads as more rigorous; the underlying evidentiary status is identical or worse. This is the same failure mode flagged in `docs/traitors_copilot_audit.md` against Copilot's earlier tooling output — it just shows up in a different system here.

**Copilot is, somewhat surprisingly, the most consistently self-hedged of the three on paper** — nearly every numeric claim in its answers carries an explicit "modeled, not measured" or "speculative but structurally grounded" tag. That's a real strength. It doesn't fully offset the underlying issue, though: a number labeled "not measured" that's repeated as a specific range (e.g., "~15–25 percentage points," stated three separate times across different questions) still functions as a confident number in practice, regardless of the caveat attached once.

**Claude is the only one of the three that declined to answer two questions with a specific number (Q3, Q6), and the only one with an actual generative model behind any of its numeric claims** — but that model is simplified enough (see the v2 TODOs in `analysis/results.md`: no shields, no Seer, no recruitment, no per-agent private belief) that its numbers shouldn't be treated as more authoritative than the other two on questions the simulation doesn't actually model. Q24's composite breakdown, for instance, is a *reasoned estimate revised after building the simulation*, not something the simulation directly outputs — the simulation has no concept of "social/emotional" as a labeled category at all, so Claude's Q24 answer is exactly as much a guess as Hermes's or Copilot's, just guided by a different piece of indirect evidence (which parameters produced the largest win-rate swings) than either of the other two had access to.

---

## 4. Where all three genuinely agree (worth trusting more)

- Signal ranking for belief-updating: Seer volunteering / shield sacrifice > vote against ally > silence > verbal claim (Q5).
- Track costly signals and behavioral patterns over time; lie-reading is close to useless (Q14).
- Reverse-order recall + specific follow-up questions as the practical interrogation technique (Q21).
- A structured pre-vote pause that forces counter-evidence generation interrupts conformity cascades (Q19).
- Pooling (Traitor-mimics-anxious-Faithful) works short-term and fails under sustained, cross-time comparison (Q4).
- Existing strategy guides overweight "reading people" given near-chance lie-detection accuracy (Q26).

These are convergent across three independently-reasoning systems *and*, in most cases, line up with real research cited in `docs/traitors_strategy_guide.md` (near-chance lie detection, conformity-cascade-breaking via forced dissent, cognitive interviewing). That combination — independent convergence plus outside grounding — is the strongest evidentiary bar anything in this project clears.

## 5. Where they genuinely disagree (worth testing, not averaging)

- **Q24, the headline number:** Claude weights social/emotional dynamics far higher (~45–50%) and randomness far lower (~15–20%) than Hermes and Copilot (both ~35% social, ~35% randomness). This is the most consequential open disagreement in the project.
- **Q12, tie-break risk:** Claude says don't overweight it; Hermes and Copilot both say factor it in meaningfully. Directly opposed advice, not a phrasing difference.
- **Q10, the probability-dominance threshold:** 25% (Claude) vs. 33% (Hermes) vs. 40–50% (Copilot) — a real spread with real strategic consequences (it changes when a Faithful should stop reasoning socially and start voting off raw ratios).
- **Q18, what the "biggest amateur error" actually is:** Claude/Copilot point at public-facing overcorrection; Hermes points at private Traitor-meet behavior. These aren't the same claim.

## 6. Suggested next steps

- The v2 simulation (per `analysis/results.md`'s "suggested next iterations") could directly test Q10 and Q12 rather than leave them as three competing guesses — both are mechanical enough to simulate with the existing model plus a tie-break rule and a variable Traitor-ratio sweep.
- `rubric_scores.csv`, per the original project layout, would let each answer be scored per-question against the weighted rubric in `docs/traitors_copilot_audit.md`'s framework — worth doing once there's appetite to score all 28 x 3 = 84 answers rather than compare them qualitatively as done here.
- If Chris wants to push this further with Hermes or Copilot, the highest-value next question isn't "who's right" on Q24 — it's asking each system to justify the confidence of its Q24 number given that none of the three actually derived it from data. That question would separate genuine reasoning from confident-sounding pattern completion faster than any of the original 28 did.
