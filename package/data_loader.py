"""
Simple data-loading helpers used by other modules.

All functions in this file are intentionally **correct** so that
you can distinguish between good and bad dependencies.
"""

from __future__ import annotations

from typing import Dict, List


def load_numbers() -> List[int]:
    """
    Return a small, hard-coded list of integers.

    In a real application this might read from disk or a database,
    but here we just return an in-memory list for simplicity.
    """
    return [1, 2, 3, 4, 5]


def load_named_series() -> Dict[str, List[float]]:
    """
    Return multiple named numeric series.

    This is used by `metrics` and `processor` to demonstrate that
    several modules can share the same data source.
    """
    return {
        "baseline": [10.0, 10.0, 10.0],
        "experiment": [12.0, 9.0, 11.0],
    }

