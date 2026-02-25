"""
Simple processing pipeline that ties loaders and metrics together.

This module demonstrates *cross-file* dependencies in a realistic way:

- Imports functions from `data_loader`
- Imports functions from `metrics`
- Exposes a small `main` function that a user could run
"""

from __future__ import annotations

from typing import Dict, List

from .data_loader import load_named_series, load_numbers
from .metrics import mean, normalized_difference, variance


def summarize_numbers() -> Dict[str, float]:
    """
    Load a list of numbers and return a small summary.

    This function only depends on **correct** helpers:
    - `data_loader.load_numbers`
    - `metrics.mean`
    - `metrics.variance` (which has a subtle logical bug)
    """
    numbers: List[int] = load_numbers()
    return {
        "count": float(len(numbers)),
        "mean": mean(numbers),
        "variance": variance(numbers),  # logically biased, but valid Python
    }


def compare_series() -> Dict[str, float]:
    """
    Compare two named series (baseline vs. experiment).
    """
    series = load_named_series()
    baseline = series["baseline"]
    experiment = series["experiment"]

    return {
        "baseline_mean": mean(baseline),
        "experiment_mean": mean(experiment),
        "normalized_diff": normalized_difference(
            mean(baseline),
            mean(experiment),
        ),
    }


def main() -> None:
    """
    Entry point that prints a simple text summary.

    This is provided so that you can optionally run:

        python -m package.processor

    and observe runtime behavior (independent of static visualization).
    """
    stats = summarize_numbers()
    comparison = compare_series()

    print("=== Number summary ===")
    for key, value in stats.items():
        print(f"{key:>10}: {value:.3f}")

    print("\n=== Baseline vs Experiment ===")
    for key, value in comparison.items():
        print(f"{key:>16}: {value:.3f}")


if __name__ == "__main__":
    main()

