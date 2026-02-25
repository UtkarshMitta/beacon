## Beacon Code Visualizer Demo

This repository contains a **small, intentionally-flawed Python codebase** for testing:

- **Static analyzers**
- **Code visualizers**
- **Dependency graph tools**

The code is written to have:

- **Valid, working modules**
- **Modules with logical bugs**
- **Modules with syntax errors**
- **Cross-file dependencies**, including broken ones

Your tool should be able to:

- Parse imports and dependencies between modules
- Potentially flag problematic edges (e.g. imports to non-existing symbols or syntax-broken files)

---

## Project Structure

```text
beacon/
  README.md                 # This file
  pyproject.toml            # Minimal project metadata (optional for your tests)
  package/
    __init__.py             # Exposes a few helpers
    data_loader.py          # Valid code
    metrics.py              # Contains a subtle logical bug
    processor.py            # Depends on metrics and data_loader
    broken_syntax.py        # Contains a syntax error
    broken_dependency.py    # Imports symbols that don't exist
```

---

## Files Overview

- **`package/data_loader.py`**
  - Simple, valid utilities for loading in-memory datasets.
  - Contains docstrings and inline comments.

- **`package/metrics.py`**
  - Contains functions for computing "metrics".
  - Includes at least **one logical error** (wrong formula) but is syntactically correct.

- **`package/processor.py`**
  - Depends on `data_loader` and `metrics`.
  - Contains a small pipeline function and comments referencing dependencies.

- **`package/broken_syntax.py`**
  - Contains an obvious **syntax error**.
  - Still imports symbols from other files so your visualizer sees it in the graph.

- **`package/broken_dependency.py`**
  - Syntactically valid.
  - Imports **non-existent symbols** from other modules.
  - Also calls a function with the wrong signature.

---

## How to Use This Repo

- **Run your visualizer** on the root of this repository.
- Expect:
  - A small, realistic set of Python modules.
  - Clear **import relationships** between modules.
  - Some edges pointing to:
    - Syntax-broken code (`broken_syntax.py`)
    - Non-existent functions / attributes (`broken_dependency.py`)

You can safely ignore runtime correctness; the point is to have **mixed-quality code and dependencies** for testing visualizations.

---

## Optional: Basic Commands

If you want to experiment manually:

```bash
cd beacon
python -m package.processor
```

This may fail at runtime depending on how you wire it up, but it's useful if you want to see how interpreters behave compared to your static visualizer.

---

## Notes

- All functions are **documented with comments** to make the code more readable.
- You are encouraged to **add more broken files** if you need more complex graphs.

