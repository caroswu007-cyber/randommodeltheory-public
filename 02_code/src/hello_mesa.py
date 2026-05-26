"""
CLI entry: smoke-test Mesa + Pluchino baseline (W1 task A).

Usage (from repository `02_code/`):

  .venv\\Scripts\\python.exe -m src.hello_mesa
  .venv\\Scripts\\python.exe -m src.hello_mesa --steps 5 --agents 200
"""

from __future__ import annotations

import argparse

from src.pluchino_baseline import PluchinoBaselineModel, PluchinoParams, run_single


def main() -> None:
    parser = argparse.ArgumentParser(description="RSM Mesa hello / Pluchino baseline smoke run")
    parser.add_argument("--agents", type=int, default=200, help="N agents (default 200 for quick run)")
    parser.add_argument("--steps", type=int, default=5, help="Number of years to simulate")
    parser.add_argument("--seed", type=int, default=42, help="RNG seed")
    args = parser.parse_args()

    params = PluchinoParams(n_agents=args.agents, n_steps=args.steps)
    model = PluchinoBaselineModel(params=params, rng=args.seed)
    model.run()
    s = model.summary()

    print("RSM / Mesa hello - Pluchino baseline v0.1")
    print(f"  agents={args.agents}, steps={args.steps}, seed={args.seed}")
    print(f"  Gini={s['gini']:.4f}  mean_wealth={s['mean_wealth']:.2f}")
    print(f"  mean_talent_pop={s['mean_talent_pop']:.4f}  mean_talent_top1%={s['mean_talent_top1pct']:.4f}")
    print("OK - Mesa Model.step() + Agent.step() pipeline runs.")

    s2 = run_single(args.seed + 1, params)
    print(f"(sanity) run_single(seed={args.seed + 1}) gini={s2['gini']:.4f}")


if __name__ == "__main__":
    main()
