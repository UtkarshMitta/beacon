"""
This module is syntactically valid but has **broken dependencies**.

It demonstrates a few different failure modes that a visualizer
or static analyzer might want to surface:

- Importing a name that does not exist in the target module
- Calling a function with the wrong number of arguments
"""

from __future__ import annotations

# This import is valid: `load_numbers` exists in `data_loader`.
from .data_loader import load_numbers

# This import is INVALID: `non_existent_helper` is not defined
# anywhere inside `metrics.py`.
from .metrics import non_existent_helper  # type: ignore[attr-defined]


def do_something() -> None:
    """
    Pretend to do some work using imported helpers.

    The function body intentionally calls functions in ways that
    will fail at runtime, but the file still parses.
    """
    numbers = load_numbers()

    # Wrong: `non_existent_helper` is not defined in `metrics`.
    # A static analyzer might report "unresolved import" or
    # "cannot find reference".
    non_existent_helper(numbers)  # noqa: F821  (intentionally unresolved)

    # Wrong: the real `metrics.mean` function takes exactly one argument,
    # but here we pretend it takes two. This code is never executed in
    # normal usage, but keeps the example interesting for tooling.
    # (We don't import `mean` here to keep the graph a bit simpler.)
    # mean(numbers, extra=True)  # Uncomment to add another bad edge

