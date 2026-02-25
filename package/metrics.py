"""
Metric computation utilities.

This module is syntactically valid, but contains at least one
**logical error** on purpose. Your visualizer should still be able
to follow imports and function calls here.
"""

from __future__ import annotations

from typing import Iterable, List


def mean(values: Iterable[float]) -> float:
    """
    Compute the arithmetic mean of a sequence of numbers.

    This implementation is correct and can be used as a baseline.
    """
    values_list: List[float] = list(values)
    if not values_list:
        raise ValueError("mean() requires at least one value")
    return sum(values_list) / len(values_list)


def variance(values: Iterable[float]) -> float:
    """
    Compute the sample variance of a sequence of numbers.

    NOTE (intentional bug):
    -----------------------
    The correct formula for *sample* variance is:

        sum((x - mean)^2) / (n - 1)

    but this function **incorrectly** divides by `n` instead of `n - 1`.
    This makes it a biased estimator for small samples.
    """
    values_list: List[float] = list(values)
    if not values_list:
        raise ValueError("variance() requires at least one value")

    mu = mean(values_list)
    squared_diffs = [(x - mu) ** 2 for x in values_list]

    # BUG: should divide by (len(values_list) - 1) for sample variance
    return sum(squared_diffs) / len(values_list)


def normalized_difference(a: float, b: float) -> float:
    """
    Return a simple "normalized difference" between two numbers.

    For example, comparing baseline vs. experiment metrics.
    This function is deliberately simplistic but correct.
    """
    if a == 0 and b == 0:
        return 0.0
    return (b - a) / (abs(a) + abs(b))

