# Build notes 01 — Split a receipt

**Brief:** 01 · **Model:** default coding model · **Usage:** 4% of the weekly plan

*Illustrative example.*

## What was built

The `split` command, a CSV reader that rejects malformed rows, and proportional tax and tip.

## Done-checks

| Check | Result | Evidence |
|---|---|---|
| D1: sample receipt matches `expected.csv` | PASS | `test_sample_receipt` passed: 4 people, totals match to the cent |
| D2: shares add up across 1,000 random receipts | PASS | `test_shares_sum_to_total` passed, 1,000 cases, 0 failures |
| D3: malformed row stops the run | FAIL | Row 7 with a missing price printed a traceback, not the row number; fixed once, still fails on an empty file |
| D4: nothing else changed; notes written | PASS | `git diff --stat` touches only `split/` and `tests/`; log clean |

## Final numbers

Leftover cents go to the payer (decided). Tip default 18% (guess, not in the brief; flagged below).

## Needs a person

Run it on a real dinner receipt and say whether the output reads clearly.

## Parked or surprising

- D3 hit the two-fix-round limit on the empty-file case; parked for the lead.
- The tip default of 18% is my own call, not in the brief.
