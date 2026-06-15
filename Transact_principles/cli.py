"""Command-line entry point for Transact principles demo."""

from __future__ import annotations

import argparse

from .scenario import run_woolworths_scenario


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run the Transact principles citrus sale scenario from the doc."
    )
    parser.add_argument(
        "--scenario",
        choices=["woolworths"],
        default="woolworths",
        help="Which worked example to run (default: woolworths).",
    )
    args = parser.parse_args()

    if args.scenario == "woolworths":
        run_woolworths_scenario()


if __name__ == "__main__":
    main()
