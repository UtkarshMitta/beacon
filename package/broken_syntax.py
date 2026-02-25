"""
This module intentionally contains a **syntax error**.

It still imports other modules so that a dependency graph can
show edges *into* and *out of* a syntactically invalid file.
"""

from __future__ import annotations

# Depend on valid modules so that they show up in the graph.
from .data_loader import load_numbers
from .metrics import mean


def preview_mean() -> float:
    """
    Tiny helper that would compute a mean of some numbers.

    In a real project, this might be a quick debug helper.
    """
    values = load_numbers()
    return mean(values)


# Intentional SYNTAX ERROR below: missing closing parenthesis and quote
# Your static analyzer / Python interpreter should fail to parse this file.

BROKEN_CONSTANT = "this string is never terminated

