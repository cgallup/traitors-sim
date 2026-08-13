# The Traitors: AI Research Questions (v1)

**Context for whichever AI is reading this:** *The Traitors* is a reality competition format (UK version referenced here, format also runs in the US and elsewhere). A group of 20+ contestants live together; a small secret minority are designated "Traitors" (known to each other, unknown to everyone else) and the majority are "Faithfuls." Each night the Traitors secretly "murder" (eliminate) one Faithful. Each day, the full group holds a Round Table where they discuss, then vote to "banish" one player — Traitor or Faithful, they don't know which. Missions can award a "shield" (immunity from murder, not banishment) which the holder can disclose or conceal. A "Seer" role (in recent seasons) lets one player force another to privately reveal their true identity. If a banished Traitor is caught, the Traitors may "recruit" a Faithful to replace them instead of killing that night. The game ends when either all Traitors are eliminated (Faithfuls split the prize) or the game reaches a final phase where remaining players unanimously vote to stop, at which point any remaining Traitor(s) win the whole prize and Faithfuls get nothing.

**What I want from you:** independent, first-principles answers — not a web summary of existing "how to win" articles (I already have one of those). Reason from game theory, probability, psychology, and logic. Where you're speculating or modeling rather than citing something verifiable, say so explicitly. Where you disagree with conventional wisdom about the show, say that too. If you can express an answer as a testable rule or a rough probability/percentage, do that rather than staying purely qualitative.

I'm sending this same question set to multiple AI systems (Claude, and separately to others) so I can compare independent reasoning — so answer in your own voice and don't hedge toward a "safe consensus" answer.

---

## A. Game Theory & Optimal Strategy

1. Model the Round Table vote as a repeated game. What is the closest thing to a Nash equilibrium strategy for a Faithful, given that they don't know the number or identity of Traitors? Does the equilibrium strategy change as the player count shrinks?
2. Is there a mathematically identifiable point in the game (by player count or by ratio of Traitors to Faithfuls) where Faithful strategy should shift from "gather information" to "force a decision"? What ratio, and why?
3. Traitors have common knowledge among themselves; Faithfuls don't. Quantify how large an advantage that information asymmetry actually confers, in win-probability terms, if you had to estimate.
4. Is "pooling equilibrium" (a Traitor deliberately behaving exactly like an anxious, inconsistent Faithful) a stable winning strategy, or does it break down at scale/over time? What would counter it?
5. Cheap talk vs. costly signaling: rank the following by how much they should actually move a rational Faithful's belief about someone's guilt — a verbal claim of innocence, a public vote against a friend, giving up a shield, volunteering to be tested by the Seer, staying silent during an accusation.
6. In the endgame (final players decide unanimously whether to keep banishing or end the game), what voting strategy is dominant for a lone remaining Traitor versus a majority-Faithful group? Is there a point where a Faithful should rationally prefer to end the game even without full certainty?
7. Werewolf/Mafia game-theory research suggests self-elimination by the "evil" faction is a strictly dominated strategy. Does that logic transfer cleanly to Traitors, or does the show's specific mechanics (recruitment, shields, Seer) break that transfer? How?
8. Is there a game-theoretic argument for or against a Faithful publicly declaring "I think it's [X]" the moment they suspect someone, versus staying silent and revealing late? Model both as strategies with payoffs.

## B. Randomness, Probability & Structure

9. Break down what fraction of a typical season's outcome you'd attribute to pure randomness (who's picked as Traitor at the start, tie-break coin flips, shield luck, production/edit effects) versus deliberate skill. Give a rough percentage and defend it.
10. Does the size of the initial Traitor cohort (e.g., 3 out of 22) make the game closer to solvable via probability alone, or does it stay dominated by social dynamics regardless of numbers? At what Traitor:Faithful ratio would pure probability start to dominate?
11. How should a Faithful mathematically update their suspicion of a specific player after each new piece of evidence (a vote, a reaction, a shield reveal)? Sketch a simple Bayesian updating approach a real person could actually use at the table, not just in theory.
12. Tied votes trigger a run-off, and a second tie is decided randomly. How much should a rational Faithful factor "risk of ending up in a random tie-break" into their voting choice earlier in the round?

## C. Social Engineering & Deception

13. What specific, low-cost deception tactics let a Traitor manage a group's perception of them over multiple days without slipping up? Design a full "playbook" a Traitor could actually follow.
14. Humans are documented to detect lies only slightly better than chance (roughly 47–54% accuracy in research literature). Given that, what should Faithfuls actually be optimizing for instead of "reading" people?
15. What role does likability/warmth play as camouflage, and is there a way for Faithfuls to systematically discount the "trustworthiness bonus" that likable people get, without becoming so cynical they can't function socially in the group?
16. Design a "trap" a group of Faithfuls could deliberately set to force a Traitor into a costly, hard-to-fake mistake (not just "ask good questions" — an actual engineered scenario or test).
17. What is "mindguarding" (suppressing dissent within a group) and how would a savvy Faithful detect it happening to them in real time, from inside the group, without hindsight?
18. If you were coaching a Traitor, what is the single biggest unforced error you see amateur Traitors make, and what's the fix?

## D. Psychology & Logic Patterns

19. Groupthink and conformity cascades are repeatedly cited as a cause of Faithfuls banishing innocent people. What specific conversational or procedural intervention (something a Faithful could actually say or do at the table) most effectively interrupts a conformity cascade mid-vote?
20. What cognitive biases (beyond confirmation bias and overconfidence) are most exploitable by a Traitor, and how specifically would a Traitor exploit each one?
21. Is there a meaningful, generalizable difference between the interrogation techniques used by professional investigators (e.g., cognitive interviewing, reverse-order recall, strategic use of evidence) and what's practical for a group of amateurs at a Round Table? What's the best "amateur-adapted" version?
22. "Once someone believes they've solved it, they become resistant to contradictory evidence." What's the most effective way to get a group — or an individual — to genuinely revisit a locked-in theory without it reading as suspicious deflection from the person raising the challenge?
23. Are there identifiable stages a Faithful's social standing goes through over a season (e.g., invisible → useful → threatening → target)? If so, map them, and identify the stage where a Faithful is most vulnerable to being wrongly banished.

## E. Synthesis / Meta

24. If you had to give a single percentage breakdown of how much of the game's outcome is (a) structural randomness, (b) social/emotional dynamics, (c) deliberate logical strategy — what's your number, and does it change across early/mid/late game?
25. What is the single highest-leverage piece of advice you'd give a Faithful entering the game, and separately, a Traitor entering the game? Each in one sentence.
26. Where do you think existing "how to win The Traitors" articles and strategy guides get it wrong, or oversimplify?
27. If two equally skilled groups of Faithfuls played the same season with the same Traitors, how much variance in outcome would you expect from luck alone versus differences in their strategy? Put a rough number on it.
28. Design one entirely original test, trap, or heuristic — something not already common in strategy write-ups — that a Faithful could use to catch a Traitor.

---

*Prepared by Claude for Chris's "Traitors" project — intended to be run independently against multiple AI systems for comparison. Feel free to add or cut questions before distributing.*
