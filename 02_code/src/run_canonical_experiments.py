"""
Run all canonical experiment reports (baseline batch + ablations + CLC).

Usage (from 02_code/):
  .venv\\Scripts\\python.exe -m src.run_canonical_experiments
  .venv\\Scripts\\python.exe -m src.run_canonical_experiments --quick
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

from src import compare_clc, compare_macro, compare_network
from src.experiment_config import GATE1_RUNS


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true", help=f"Gate1 with 20 runs instead of {GATE1_RUNS}")
    args = parser.parse_args()

    root = Path(__file__).resolve().parent.parent
    py = sys.executable
    n_gate = "20" if args.quick else str(GATE1_RUNS)

    subprocess.run([py, "-m", "src.batch_gate1", "--runs", n_gate], cwd=root, check=True)
    compare_macro.run_contrast()
    compare_network.run_network_contrast()
    compare_clc.run_clc_contrast()
    print("\nCanonical reports: runs/gate1_canonical.md, macro_contrast_canonical.md, "
          "network_contrast_canonical.md, clc_contrast_canonical.md")


if __name__ == "__main__":
    main()
