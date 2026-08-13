"""
Monte Carlo runner: sweeps key parameters of the model in model.py and
reports REAL (simulated) win rates -- not asserted ones. Every number in
analysis/results.md comes from this script. Re-running it will produce
slightly different numbers due to Monte Carlo noise, but the same
qualitative shape, given enough trials (default 4000 per configuration).

Usage:
    python run_simulation.py
"""

import csv
import statistics
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from model import Game, SimParams

OUT_DIR = Path(__file__).resolve().parent.parent / "analysis"
OUT_DIR.mkdir(exist_ok=True)

N_TRIALS = 4000


def run_batch(params_kwargs, n_trials=N_TRIALS):
    faithful_wins = 0
    rounds = []
    for i in range(n_trials):
        params = SimParams(seed=i, **params_kwargs)
        game = Game(params)
        result = game.run()
        if result["winner"] == "faithful":
            faithful_wins += 1
        rounds.append(result["rounds"])
    return {
        "faithful_win_rate": faithful_wins / n_trials,
        "mean_rounds": statistics.mean(rounds),
        "n_trials": n_trials,
    }


def sweep_traitor_count():
    rows = []
    for n_traitors in [2, 3, 4, 5]:
        res = run_batch({"n_traitors": n_traitors})
        rows.append({"n_traitors": n_traitors, **res})
        print(f"n_traitors={n_traitors}: faithful_win_rate={res['faithful_win_rate']:.3f}  "
              f"mean_rounds={res['mean_rounds']:.2f}")
    return rows


def sweep_herding():
    rows = []
    for h in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]:
        res = run_batch({"herding_strength": h})
        rows.append({"herding_strength": h, **res})
        print(f"herding_strength={h}: faithful_win_rate={res['faithful_win_rate']:.3f}")
    return rows


def sweep_deflection():
    rows = []
    for d in [0.0, 0.05, 0.1, 0.15, 0.2]:
        res = run_batch({"deflection_effect": d})
        rows.append({"deflection_effect": d, **res})
        print(f"deflection_effect={d}: faithful_win_rate={res['faithful_win_rate']:.3f}")
    return rows


def sweep_guilt_leak():
    rows = []
    for g in [0.0, 0.025, 0.05, 0.1, 0.2]:
        res = run_batch({"guilt_leak_rate": g})
        rows.append({"guilt_leak_rate": g, **res})
        print(f"guilt_leak_rate={g}: faithful_win_rate={res['faithful_win_rate']:.3f}")
    return rows


def write_csv(rows, filename):
    path = OUT_DIR / filename
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    return path


def plot_sweep(rows, xkey, filename, title, xlabel):
    xs = [r[xkey] for r in rows]
    ys = [r["faithful_win_rate"] for r in rows]
    plt.figure(figsize=(6, 4))
    plt.plot(xs, ys, marker="o")
    plt.ylim(0, 1)
    plt.xlabel(xlabel)
    plt.ylabel("Faithful win rate")
    plt.title(title)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(OUT_DIR / filename, dpi=150)
    plt.close()


def main():
    print(f"Baseline (n_players=22, n_traitors=3), {N_TRIALS} trials:")
    baseline = run_batch({})
    print(baseline)
    with open(OUT_DIR / "baseline.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(baseline.keys()))
        writer.writeheader()
        writer.writerow(baseline)

    print("\nSweeping traitor count...")
    traitor_rows = sweep_traitor_count()
    write_csv(traitor_rows, "sweep_traitor_count.csv")
    plot_sweep(traitor_rows, "n_traitors", "sweep_traitor_count.png",
               "Faithful win rate vs. starting Traitor count (22 players)",
               "Number of Traitors at game start")

    print("\nSweeping herding/bandwagon strength...")
    herding_rows = sweep_herding()
    write_csv(herding_rows, "sweep_herding.csv")
    plot_sweep(herding_rows, "herding_strength", "sweep_herding.png",
               "Faithful win rate vs. conformity/bandwagon strength",
               "Herding strength (0 = independent voting, 1 = strong bandwagon)")

    print("\nSweeping traitor deflection skill...")
    deflection_rows = sweep_deflection()
    write_csv(deflection_rows, "sweep_deflection.csv")
    plot_sweep(deflection_rows, "deflection_effect", "sweep_deflection.png",
               "Faithful win rate vs. Traitor deflection effectiveness",
               "Deflection effect (suspicion redirected per round)")

    print("\nSweeping guilt leak rate (how fast real tells accumulate)...")
    guilt_rows = sweep_guilt_leak()
    write_csv(guilt_rows, "sweep_guilt_leak.csv")
    plot_sweep(guilt_rows, "guilt_leak_rate", "sweep_guilt_leak.png",
               "Faithful win rate vs. how fast real evidence accumulates",
               "Guilt leak rate (suspicion/round from real Traitor 'tells')")

    print(f"\nAll results written to {OUT_DIR}")


if __name__ == "__main__":
    main()
