"""
Traitors Monte Carlo simulation engine.

This is a deliberately simplified model of The Traitors' core loop (murder ->
suspicion update -> banishment -> repeat), built to generate REAL numbers
instead of asserted ones. Every tunable parameter in SimParams below is a
placeholder chosen for plausibility, not derived from data or the actual
show -- the point of this module is that every assumption is visible and
changeable, and you can re-run it, rather than trust a number someone typed
into a paragraph.

Known simplifications vs. the real show (documented on purpose, not hidden):
- No shields, no Seer, no Traitor recruitment mechanic (v1). These are
  natural extensions -- see TODOs at the bottom of this file.
- Faithful "suspicion" is modeled as one shared public score per player,
  not per-agent private belief. This collapses the real multi-agent belief
  structure into a single tractable number -- a real loss of fidelity,
  worth knowing about before you trust the output too much.
- The endgame "unanimous vote to end the game" is approximated by a simple
  heuristic (see `Game._faithfuls_choose_to_stop`), not modeled as an
  actual multi-player unanimity/coordination game.
- Voting and murder targeting use softmax-with-noise weighting rather than
  a learned or adversarial policy -- Traitors and Faithfuls are not
  "smart" in a game-theoretic sense here, they follow fixed heuristics
  whose strength is controlled by the parameters below.

Run sim/run_simulation.py to execute Monte Carlo sweeps over these
parameters and get real output (CSVs + plots) in analysis/.
"""

from __future__ import annotations

import dataclasses
import random
from typing import Optional


@dataclasses.dataclass
class Player:
    id: int
    is_traitor: bool
    threat: float             # innate ability to generate real evidence (faithful trait; 0 for traitors)
    likability: float         # 0-1, makes a player costlier to murder or banish without real cause
    deflection_skill: float   # traitor trait: ability to redirect suspicion (0 for faithfuls)
    suspicion: float = 0.0    # current public suspicion score (higher = more likely to be voted out)
    alive: bool = True


@dataclasses.dataclass
class SimParams:
    n_players: int = 22
    n_traitors: int = 3
    rounds_max: int = 30

    herding_strength: float = 0.6        # bandwagon effect: how much existing suspicion snowballs
    guilt_leak_rate: float = 0.05        # per-round suspicion increment from a real Traitor's "tells"
    deflection_effect: float = 0.05      # per-round suspicion a Traitor can redirect onto a Faithful
    vote_noise: float = 0.35             # noise added to suspicion before the Round Table vote
    murder_threat_weight: float = 0.6    # how strongly Traitors target high-threat Faithfuls
    murder_likability_cost: float = 0.3  # how much likability protects a Faithful from being murdered

    seed: Optional[int] = None


class Game:
    def __init__(self, params: SimParams):
        self.p = params
        self.rng = random.Random(params.seed)
        self.players = self._init_players()
        self.log: list[tuple] = []

    def _init_players(self) -> list[Player]:
        ids = list(range(self.p.n_players))
        traitor_ids = set(self.rng.sample(ids, self.p.n_traitors))
        players = []
        for i in ids:
            is_traitor = i in traitor_ids
            players.append(
                Player(
                    id=i,
                    is_traitor=is_traitor,
                    threat=self.rng.betavariate(2, 2) if not is_traitor else 0.0,
                    likability=self.rng.betavariate(2, 2),
                    deflection_skill=self.rng.betavariate(2, 2) if is_traitor else 0.0,
                )
            )
        return players

    def living(self) -> list[Player]:
        return [pl for pl in self.players if pl.alive]

    def living_traitors(self) -> list[Player]:
        return [pl for pl in self.living() if pl.is_traitor]

    def living_faithfuls(self) -> list[Player]:
        return [pl for pl in self.living() if not pl.is_traitor]

    def _murder(self) -> None:
        traitors = self.living_traitors()
        faithfuls = self.living_faithfuls()
        if not traitors or not faithfuls:
            return
        weights = []
        for f in faithfuls:
            w = (
                1.0
                + self.p.murder_threat_weight * f.threat * 5
                - self.p.murder_likability_cost * f.likability * 3
            )
            weights.append(max(w, 0.01))
        target = self.rng.choices(faithfuls, weights=weights, k=1)[0]
        target.alive = False
        self.log.append(("murder", target.id))

    def _update_suspicion(self) -> None:
        living = self.living()
        if not living:
            return

        for pl in living:
            if pl.is_traitor:
                pl.suspicion += self.p.guilt_leak_rate * (1 - pl.deflection_skill * 0.5)
            else:
                pl.suspicion += self.rng.gauss(0, 0.02)

        for t in [pl for pl in living if pl.is_traitor]:
            faithfuls = [pl for pl in living if not pl.is_traitor]
            if not faithfuls:
                continue
            target = self.rng.choice(faithfuls)
            target.suspicion += self.p.deflection_effect * t.deflection_skill
            t.suspicion = max(0.0, t.suspicion - self.p.deflection_effect * t.deflection_skill * 0.5)

        max_s = max((pl.suspicion for pl in living), default=0.0)
        if max_s > 0:
            for pl in living:
                pl.suspicion += self.p.herding_strength * (pl.suspicion / max_s) * 0.05

        for pl in living:
            pl.suspicion = max(0.0, pl.suspicion)

    def _vote(self) -> Player:
        living = self.living()
        weights = []
        for pl in living:
            noisy = pl.suspicion + self.rng.gauss(0, self.p.vote_noise)
            weights.append(max(noisy, 0.001))
        banished = self.rng.choices(living, weights=weights, k=1)[0]
        banished.alive = False
        self.log.append(("banish", banished.id, banished.is_traitor))
        return banished

    def _faithfuls_choose_to_stop(self) -> bool:
        """Approximation of the endgame unanimous-vote mechanic: Faithfuls
        give up (which locks in a loss if a Traitor remains) only when no
        one's suspicion clearly stands out anymore -- i.e. they've run out
        of leads. This is a heuristic stand-in for a real multi-player
        unanimity game, not a full model of it (see module docstring)."""
        living = self.living()
        if len(living) > 4:
            return False
        suspicions = sorted((pl.suspicion for pl in living), reverse=True)
        if len(suspicions) < 2:
            return True
        return (suspicions[0] - suspicions[1]) < 0.15

    def run(self) -> dict:
        for rnd in range(1, self.p.rounds_max + 1):
            if not self.living_traitors():
                return {"winner": "faithful", "rounds": rnd, "reason": "all_traitors_removed"}
            if len(self.living_traitors()) >= len(self.living_faithfuls()):
                return {"winner": "traitor", "rounds": rnd, "reason": "traitor_parity_or_majority"}

            self._murder()

            if not self.living_traitors():
                return {"winner": "faithful", "rounds": rnd, "reason": "all_traitors_removed_by_murder"}
            if len(self.living_faithfuls()) < 2:
                return {"winner": "traitor", "rounds": rnd, "reason": "faithfuls_exhausted"}

            self._update_suspicion()

            if self.living_traitors() and self._faithfuls_choose_to_stop():
                return {"winner": "traitor", "rounds": rnd, "reason": "faithfuls_gave_up_endgame"}

            self._vote()

            if not self.living_traitors():
                return {"winner": "faithful", "rounds": rnd, "reason": "all_traitors_removed_by_vote"}

        return {"winner": "traitor", "rounds": self.p.rounds_max, "reason": "round_limit_reached"}


# TODOs for v2 (not implemented -- flagged rather than faked):
# - Shield mechanic: immunity from murder for one player per round.
# - Seer role: one player per game gets to force-reveal another's true role.
# - Traitor recruitment: a banished Traitor can convert a Faithful instead
#   of the group losing a Traitor slot outright.
# - Per-agent private belief instead of one shared public suspicion score,
#   so "who each individual Faithful trusts" can diverge -- this is the
#   single biggest fidelity gap in v1.
