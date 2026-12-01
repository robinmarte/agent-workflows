# Review 01 — Split a receipt

**Reviewed:** the build commit · **Builder notes:** `01-build-notes.md`

*Illustrative example.*

## Verdict: NOT YET PASSED

D3 fails on an empty file, and the builder parked it correctly after two rounds.

## Done-checks, one by one

| Brief check | Status | Evidence level and source |
|---|---|---|
| D1: sample receipt matches | Pass | Test output in the notes; re-ran it, same result |
| D2: shares add up | Pass | Property test, 1,000 cases |
| D3: malformed row stops the run | Fail | Notes record the empty-file case failing |
| D4: nothing else changed | Pass | Diff touches only the brief's folders |

## Outside the checks

The 18% tip default is a builder call that no one approved. Silence is not a yes: it stays a guess until the director decides.

## What the director decides

Keep 18% as the default tip, or require the user to enter one? Brief 01b will fix the empty-file case.
