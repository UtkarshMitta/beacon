"""
Public API for the demo `package`.

This file exposes a couple of helpers so that tools which
inspect package-level exports also see some dependencies.
"""

from .data_loader import load_numbers, load_named_series
from .metrics import mean, variance, normalized_difference

__all__ = [
    "load_numbers",
    "load_named_series",
    "mean",
    "variance",
    "normalized_difference",
]

