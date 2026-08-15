# Copilot — Traitors AI Research Answers

Converted from an RTF export (Copilot's macOS app can't export documents natively, so Chris pasted its response into RTF and it was converted here). Content is preserved as given — only formatting was cleaned up (the RTF round-trip had escaped markdown characters and a couple of garbled LaTeX fragments in Q11, both fixed without changing the meaning).

---

## A. Game Theory & Optimal Strategy

### 1. Round Table as repeated game; Faithful Nash-like strategy

Treat each Round Table as a repeated Bayesian game with incomplete information. A Faithful's closest thing to a Nash equilibrium is:

- **Strategy:**
- **Vote based on a weighted suspicion score** that combines: prior suspicion, costly signals (votes, sacrifices), and consistency over time.
- **Avoid pure herd voting**; introduce mild randomness when evidence is weak to avoid being predictable and manipulable.
- **Never fully lock onto a single suspect early**; keep multiple candidates in play.

As player count shrinks, the equilibrium shifts:

- Early: more exploration (information-gathering, diverse votes).
- Mid: more exploitation (focus on high-suspicion targets).
- Late: near-deterministic voting on top suspects, because each mistake is more costly.

So yes, the equilibrium changes: it moves from mixed, exploratory voting to more deterministic, evidence-driven voting as the game narrows.

---

### 2. Point to shift from "gather information" to "force a decision"

There's no exact closed-form threshold, but we can model it:

- Let T = number of Traitors, F = number of Faithfuls.
- As T / (T+F) approaches **~0.25--0.30**, the cost of continued uncertainty (risk of Traitors surviving into endgame) starts to outweigh the benefit of more information.

Rule of thumb:

- **Early game (Traitors ≤ ~15--20% of players):** prioritize information-gathering, diverse voting, and pattern tracking.
- **Once Traitors are plausibly ≥ ~25% of remaining players:** shift toward forcing decisions on top suspects, because each round left gives Traitors disproportionate leverage.

This is a modeled threshold, not measured data -- but it's testable via simulation.

---

### 3. Quantifying Traitor common-knowledge advantage

Traitors share perfect information about each other; Faithfuls share none. In game-theoretic terms, that's a **coordination advantage** plus a **belief advantage**.

Rough estimate (speculative, but structurally grounded):

- In a symmetric version of the game with no common knowledge, Traitors might win ~35--40% of the time.
- With common knowledge and coordination, that win rate plausibly rises to **~55--65%**, depending on player skill and season structure.

So I'd model the common-knowledge advantage as **adding ~15--25 percentage points** to Traitor win probability relative to a hypothetical "no coordination" baseline. This is a hypothesis to be validated by simulation, not a measured fact.

---

### 4. Is pooling equilibrium a stable winning strategy for Traitors?

Pooling equilibrium -- Traitors behaving like anxious, inconsistent Faithfuls -- is **stable in early and mid game**, but **fragile in late game**:

- Early: anxiety and inconsistency are common among real Faithfuls; Traitors can safely mimic them.
- Mid: as voting histories accumulate, pure pooling breaks down because behavior over time becomes distinguishable (who protects whom, who deflects, who never takes costly risks).
- Late: repeated patterns (consistent deflection, never voting against allies, reactive shield reveals) expose Traitors even if their surface behavior looks "Faithful-like."

What counters pooling:

- **Tracking costly signals over time** (votes, sacrifices, defenses).
- **Coalition analysis** (who moves together, who protects whom).
- **Reverse-order questioning and specificity traps**, which stress fabricated narratives more than genuine ones.

So pooling is a strong baseline strategy, but not sufficient alone; it must be combined with long-term consistency and careful coalition management.

---

### 5. Ranking signals by impact on rational Faithful belief

Ranked from **most** to **least** belief-shifting for a rational Faithful:

1. **Volunteering to be tested by the Seer**
- High-cost if Traitor; low-cost if Faithful. Strong separating signal if Seer is trusted and mechanics are known.

2. **Giving up a shield**
- Sacrifices personal safety; costly for both types, but Traitors have more to lose. Strong costly signal.

3. **Public vote against a friend/close ally**
- Costly socially and strategically; can be either genuine or calculated, but still a meaningful signal.

4. **Staying silent during an accusation**
- Ambiguous: could be shock, fear, or calculated avoidance. Weak signal without context.

5. **Verbal claim of innocence**
- Pure cheap talk; should move belief minimally.

So: Seer volunteering > shield sacrifice > vote against ally > silence > verbal claim.

---

### 6. Endgame unanimous vote: dominant strategies

For a **lone Traitor**:

- Dominant strategy: **push to end the game as soon as plausible**, using emotional and risk-framing arguments ("We'll lose everything if we keep banishing").
- If suspicion is high, they may prefer one more banishment to remove a vocal accuser -- but this is risky.

For a **majority-Faithful group**:

- Dominant strategy: **continue banishing until they are reasonably confident all Traitors are gone**, because ending early risks handing the entire pot to a hidden Traitor.

Is there a point where a Faithful should end without full certainty?

- Yes: when **marginal expected value of another banishment is negative** -- i.e., the probability that another banishment hits a Faithful and destabilizes trust outweighs the probability of catching a Traitor.
- Rough heuristic: if a Faithful believes **≥70%** that the table is Traitor-free, ending is rational; below that, continuing is rational. This is a modeled threshold, not a measured one.

---

### 7. Does "self-elimination is dominated" transfer cleanly to Traitors?

In Werewolf/Mafia, self-elimination by the evil faction is strictly dominated: it reduces their numbers without compensating gain.

In **Traitors**, the mechanics complicate this:

- **Recruitment:** sacrificing a Traitor to recruit a strong Faithful can be strategically beneficial.
- **Shields:** a Traitor might accept banishment to avoid being exposed by a Seer or to protect a more central Traitor.
- **Seer:** if a Traitor is likely to be revealed, letting themselves be banished can cool suspicion off the remaining Traitors.

So:

- **Pure self-elimination with no compensating benefit is still dominated.**
- But **conditional self-elimination** -- where a Traitor's banishment yields recruitment, resets suspicion, or removes a high-risk exposure -- is **not strictly dominated** and can be rational.

The logic transfers in principle but is broken in practice by Traitors' ability to convert a loss into strategic gain.

---

### 8. Publicly declaring suspicion early vs revealing late

Model two strategies:

- **Early declaration:**
- Pros: shapes group narrative, forces others to respond, can build coalitions.
- Cons: gives Traitors time to counter-narrate, makes the declarer a target, risks groupthink lock-in around a wrong theory.

- **Late reveal:**
- Pros: preserves information, avoids early targeting, can deliver a high-impact accusation when Traitors have less time to respond.
- Cons: risks being seen as withholding, may miss chances to steer earlier votes.

Game-theoretic argument:

- Early declaration is better when **evidence is strong and time-sensitive** (e.g., Seer result, clear voting pattern).
- Late reveal is better when **evidence is weak or still forming**, and when the declarer is at risk of being targeted for "rocking the boat."

Testable rule:

- **Declare early only when you have at least two independent, structural pieces of evidence (e.g., voting pattern + murder benefit). Otherwise, hold and refine.**

---

## B. Randomness, Probability & Structure

### 9. Randomness vs skill in a typical season

Rough breakdown (modeled, not measured):

- **Structural randomness (~30--40%)**
- Initial Traitor selection
- Shield luck
- Tie-break randomness
- Production twists

- **Social/emotional dynamics (~30--40%)**
- Groupthink
- alliances
- personality clashes
- fatigue and paranoia

- **Deliberate logical strategy (~20--30%)**
- Bayesian updating
- pattern tracking
- trap-setting
- optimal voting

I'd model a typical season as **~35% randomness, ~35% social/emotional, ~30% strategy**, with strategy's share increasing in late game and randomness dominating early selection and tie-breaks.

---

### 10. Does Traitor cohort size make the game solvable via probability?

With typical ratios (e.g., 3 Traitors out of 22), the game remains **dominated by social dynamics**, not pure probability:

- The prior probability any given player is a Traitor is low (~13--15%), and evidence is noisy.
- Social behavior, alliances, and emotional reactions swamp simple probabilistic reasoning.

Probability starts to dominate only at **extreme ratios**, e.g.:

- If Traitors were **≥40--50%** of the group, random banishment would hit Traitors often enough that simple probabilistic strategies (e.g., always banish the most suspicious from a random subset) could outperform social reasoning.

In the actual show's ratios, probability is a useful tool for updating suspicion, but not a standalone solution.

---

### 11. Simple Bayesian updating for Faithful suspicion

A practical, table-usable Bayesian rule:

- Start with a **prior suspicion** for each player, e.g. P(Traitor) = 0.15.
- For each new event (vote, reaction, shield reveal), assign a **likelihood ratio**:

- Example:
- Voting against a known Traitor: likelihood ratio 0.7 (slightly reduces suspicion).
- Deflecting suspicion from a Traitor: likelihood ratio 1.5 (increases suspicion).
- Giving up a shield: likelihood ratio 0.5 (reduces suspicion).

- Update using odds form:

- Convert prior to odds: Odds = P / (1 - P).
- Multiply by likelihood ratio: Odds' = Odds x LR.
- Convert back: P' = Odds' / (1 + Odds').

A real person can approximate this by:

- **Incrementally nudging suspicion up or down** based on a small set of pre-agreed "weights" for key behaviors, rather than trying to compute exact probabilities.

---

### 12. How much to factor random tie-break risk into voting

Random tie-breaks introduce **pure noise** into outcomes. A rational Faithful should:

- **Avoid ties whenever possible**, especially in late game, because random elimination can remove a strong Faithful or miss a Traitor entirely.
- Factor tie risk more heavily when:
- Player count is low.
- The suspected Traitor is in the tie.
- The group is already fragmented.

Practical rule:

- If your vote is likely to create or sustain a tie, and you have a moderate preference between the tied candidates, **break the tie deliberately** rather than leaving it to randomness.
- In early game, tie risk is less critical; in late game, it should be a major consideration.

---

## C. Social Engineering & Deception

### 13. Low-cost Traitor deception playbook

A Traitor's season-long playbook:

1. **Early game: blend and over-share**
- Be slightly anxious, talkative, and self-doubting.
- Volunteer small vulnerabilities to build trust.
- Avoid leading accusations; echo others' suspicions.

2. **Mid game: redirect, don't originate**
- Use soft deflections: "Has anyone noticed X acting off?"
- Protect useful Faithfuls who trust you; let expendable ones burn.
- Vote with the majority unless it threatens a fellow Traitor.

3. **Late game: emotional framing and selective honesty**
- Lean into "we'll lose everything if we keep banishing."
- Admit minor mistakes to appear authentic.
- Be willing to sacrifice a fellow Traitor if it cools suspicion.

Throughout:

- Avoid hard lies about checkable facts.
- Stick to emotional interpretations and ambiguous claims.
- Keep your story simple and consistent.

---

### 14. What Faithfuls should optimize for instead of lie-reading

Given lie detection is near chance (~50%), Faithfuls should optimize for:

- **Structural behavior patterns**, not micro-tells:
- Voting history
- coalition behavior
- who benefits from murders
- who deflects suspicion

- **Costly signals over cheap talk**:
- Sacrifices, votes against allies, shield usage.

- **Consistency over time**:
- Story changes, shifting alliances, reactive behavior.

In short: **optimize for pattern recognition and cost analysis, not "reading faces."**

---

### 15. Likability as camouflage; how to discount it

Likability is powerful camouflage:

- Warm, funny, open people are trusted more.
- Traitors can exploit this by leaning into charm.

To systematically discount likability without becoming dysfunctional:

- **Separate "I like them" from "I trust them."**
- Explicitly track:
- who they vote for,
- who they protect,
- how they react to structural events (Seer results, shields, murders).

Rule:

- **Never reduce suspicion solely because someone is likable.**
- Only adjust suspicion based on **costly, structural behavior**, and treat likability as noise.

---

### 16. Engineered trap to force Traitor into a costly mistake

Trap: **The Coordinated False Consensus Test**

Scenario:

1. A subgroup of Faithfuls privately agrees to **pretend to suspect a specific innocent player** at the next Round Table.
2. They all lightly voice suspicion of that player, but **none of them actually vote for them**.
3. Watch who:
- jumps aggressively onto the bandwagon,
- pushes for a banishment,
- or tries to steer the vote hard toward that innocent.

Costly mistake:

- A Traitor who sees an easy misdirection may overcommit to pushing the innocent out, revealing:
- eagerness to eliminate a non-threatening player,
- disproportionate pressure relative to evidence.

This is hard to fake because it exploits the Traitor's incentive to capitalize on apparent consensus.

---

### 17. Mindguarding and how to detect it in real time

**Mindguarding**: suppressing dissent or alternative views to protect a dominant narrative or leader.

Signs at the table:

- Repeated phrases like:
- "We've already talked about this."
- "Let's not go down that road again."
- "We're wasting time on that."

- Cutting off people who raise new suspicions.
- Redirecting conversation away from specific players or topics.

Detection rule:

- If one or two players **consistently shut down lines of inquiry** rather than engaging them, especially when those lines target specific people, they may be mindguarding -- either as Traitors or as over-invested Faithfuls.

---

### 18. Biggest unforced error amateur Traitors make; the fix

Biggest unforced error:

- **Over-engineering their behavior** -- trying too hard to look "normal," which leads to stiffness, over-defensiveness, and suspiciously polished narratives.

Fix:

- **Lean into natural imperfection.**
- Admit confusion.
- Make small, harmless mistakes.
- Allow yourself to be wrong about innocent people occasionally.

In other words: stop trying to be the "perfect Faithful"; be a flawed, believable one.

---

## D. Psychology & Logic Patterns

### 19. Intervention to interrupt conformity cascade mid-vote

Most effective intervention:

- **Structured "devil's advocate" round before voting.**

Procedure:

1. Before final votes, one person says:
- "Let's take 2 minutes where we each name one reason why our current top suspect might be *innocent*."
2. Everyone must contribute at least one counterpoint.
3. Only after that round do votes proceed.

This forces the group to generate and hear disconfirming evidence, breaking the automatic cascade toward a single narrative.

---

### 20. Exploitable cognitive biases and how Traitors use them

Beyond confirmation bias and overconfidence:

1. **Availability bias**
- People over-weight recent or vivid events.
- Traitor exploit: create dramatic moments (emotional speeches, visible reactions) to anchor suspicion on others.

2. **Halo effect**
- Positive traits (charm, competence) spill over into perceived trustworthiness.
- Traitor exploit: be warm and helpful early to gain a "too nice to be a Traitor" shield.

3. **Anchoring**
- First suspicion or theory heavily influences later thinking.
- Traitor exploit: seed early suspicion on a convenient scapegoat, then keep reinforcing it.

4. **In-group bias**
- People trust those they feel similar to.
- Traitor exploit: mirror language, values, and emotional tone of key players to become "one of us."

5. **Sunk cost fallacy**
- People stick with a theory they've invested in.
- Traitor exploit: encourage continued pursuit of a wrong suspect once the group has committed.

---

### 21. Best amateur-adapted interrogation technique

Adapted technique: **Reverse-order recall + specificity trap**

At the Round Table:

1. Ask a player to **recount a key interaction or day in reverse order** (end to beginning).
2. Then ask **specific, checkable follow-ups**:
- "Who was standing next to you?"
- "What exact words did they use?"
- "Who else heard it?"

Why:

- Genuine memories can be reconstructed flexibly.
- Fabricated stories are built forward and often crack when reversed or probed for detail.

This is a practical, low-skill version of cognitive interviewing and reverse-order recall.

---

### 22. Getting a group to revisit a locked-in theory without seeming suspicious

Most effective approach:

- **Frame the revisit as protecting the group, not defending yourself or a specific person.**

Example:

- "We've all put a lot of weight on the idea that X is a Traitor. Before we commit fully, can we take 2 minutes to ask: if X is actually Faithful, who benefits most from us being wrong?"

This:

- Shifts focus to structural consequences.
- Avoids directly attacking the group's competence.
- Doesn't center the speaker as defensive or self-serving.

---

### 23. Stages of a Faithful's social standing; most vulnerable stage

Typical stages:

1. **Invisible**
- Early game; low speaking time, low influence.

2. **Useful**
- Contributes ideas, helps missions, gains mild trust.

3. **Central**
- Becomes a hub of discussion; others defer to them.

4. **Threatening**
- Seen as "too influential"; others worry they could be a Traitor with power.

5. **Target**
- Suspicion crystallizes; narratives form around them.

Most vulnerable stage:

- **Transition from Central → Threatening.**
- This is where a strong Faithful can be wrongly banished because their influence makes them a convenient focal point for fear and suspicion.

---

## E. Synthesis / Meta

### 24. Percentage breakdown: randomness vs social vs strategy

Modeled breakdown:

- **Early game:**
- Randomness: ~50% (Traitor selection, shield luck, first impressions)
- Social/emotional: ~35%
- Strategy: ~15%

- **Mid game:**
- Randomness: ~30%
- Social/emotional: ~40% (groupthink, alliances, fatigue)
- Strategy: ~30%

- **Late game:**
- Randomness: ~20% (tie-breaks, twists)
- Social/emotional: ~30%
- Strategy: ~50% (pattern analysis, endgame decisions)

Whole-season composite:

- **~35% randomness, ~35% social/emotional, ~30% strategy.**
These are modeled estimates, not measured data -- but they're testable via simulation.

---

### 25. Single highest-leverage advice for Faithful and Traitor

- **Faithful:**
> Treat words as free and votes as expensive -- track costly signals over time and never fully lock onto a theory without structural evidence.

- **Traitor:**
> Behave like a flawed, anxious Faithful, not a perfect one -- blend in, redirect gently, and let real Faithfuls do most of the heavy lifting.

---

### 26. Where existing strategy guides get it wrong or oversimplify

Common oversimplifications:

- Overemphasis on **"reading people"** (body language, vibes) despite lie-detection research showing near-chance accuracy.
- Underemphasis on **structured pattern tracking** (votes, coalitions, murder benefits).
- Treating Traitors as a unified, loyal bloc, ignoring **Prisoner's Dilemma dynamics** that make defection rational.
- Overstating the power of single "big moves" and understating the importance of **incremental Bayesian updating**.

In short: they lean too hard on psychology and charisma, not enough on structure and cost.

---

### 27. Variance in outcome from luck vs strategy between equally skilled groups

If two equally skilled Faithful groups play the same season with the same Traitors:

- I'd expect **~40--50% variance** in outcome attributable to luck (murder order, shield distribution, tie-breaks, production twists).
- The remaining **~50--60%** would be driven by differences in:
- how quickly they break groupthink,
- how well they track patterns,
- how effectively they use information roles (Seer).

So even with equal skill, luck can swing outcomes significantly -- but strategy still meaningfully shifts probabilities.

---

### 28. Original test/trap/heuristic to catch a Traitor

**The "Delayed Alignment Test"**

Heuristic:

1. A Faithful privately decides on a suspect and **does not reveal it** for one Round Table.
2. At the next Round Table, they **publicly announce** their suspicion and watch who:
- immediately aligns strongly,
- versus who waits to see how the group reacts before committing.

Trap:

- Traitors are more likely to **wait and align only once they see whether the suspicion is gaining traction**, to avoid being on the wrong side of a failed accusation.
- Faithfuls with genuine suspicion are more likely to **commit early**, even at social cost.

Rule:

- Players who consistently **delay alignment until a suspicion is "safe"** are more suspicious than those who commit early and risk being wrong.

This is a behavioral heuristic not commonly discussed in existing guides and is testable over multiple rounds.
