# pytest-demo

A tiny throwaway project for trying out the **Tests** panel in Polyglot AI.

## What's in here

- `src/calculator/` — five trivial functions (`add`, `subtract`, `multiply`, `divide`, `is_prime`)
- `tests/test_arithmetic.py` — six passing tests
- `tests/test_primes.py` — five passing tests, one **intentionally failing** test (`test_two_is_prime`), plus parametrized cases
- `tests/test_classes.py` — class-grouped tests including a skipped one to show the grey dot

## Setup (one time)

```bash
cd /home/sabiut/Documents/Personal/pytest-demo
python3 -m venv .venv
source .venv/bin/activate
pip install pytest
```

That's it — no other dependencies. The test panel auto-detects `.venv/bin/pytest`.

## Try the test panel

1. In Polyglot AI: **File → Open Project** → select `pytest-demo`
2. Click the **🧪 Tests** icon in the activity bar (the new beaker icon)
3. The tree should populate with `test_arithmetic.py`, `test_classes.py`, `test_primes.py`
4. Click **▶ Run all** in the header
5. Watch the dots flip — most go green, `test_two_is_prime` goes red
6. **Right-click** on `test_two_is_prime` → **✨ Fix with AI** to see the AI mode
7. Try **🟡 re-run failed** to re-run only the failing one

## The bug to fix

`src/calculator/core.py` has `is_prime(2)` returning `False`. It should return `True`. Fix it (or let the AI fix it) and click **↻ refresh** then **▶ run all** — everything should turn green.
