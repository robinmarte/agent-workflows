# Brief 01 — Split a receipt

**Model / effort:** default coding model, medium — a small, clearly specified feature.
**Source:** design doc, "Splitting" section
**State coming in:** empty repository with a test runner set up

*Illustrative example: an invented project that shows the method end to end.*

---

## What to build

1. A command `split receipt.csv --people 3` that reads item, price and who shared it.
2. Each person's share of every item, with tax and tip split in proportion to what they ordered.
3. Totals rounded to cents, with any leftover cent given to the person who paid.

## How it should feel

- Someone at a dinner table can run it and trust the numbers without checking them by hand.

## Done means

- [ ] D1: The sample receipt splits to the totals in `expected.csv` (checked by a test).
- [ ] D2: Shares always add up to the receipt total to the cent, across 1,000 random receipts (checked by a property test).
- [ ] D3: A malformed row stops the run with a message naming the row; nothing is printed as a total.
- [ ] D4: Nothing outside this brief changed; no errors in the log; notes written with evidence per item.

## What not to touch

- No currency conversion and no saved history; those are later briefs.
- Do not edit the design doc. Conflicts go in the notes.
