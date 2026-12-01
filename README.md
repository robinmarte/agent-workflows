# Agent Workflows

[![check](https://github.com/robinmarte/agent-workflows/actions/workflows/check.yml/badge.svg)](https://github.com/robinmarte/agent-workflows/actions/workflows/check.yml)

How I run AI agents on a real software project: one agent plans, one builds, a separate one reviews, and a human makes the calls that matter. Every claim of "done" has to come with evidence.

It follows the planner / generator / evaluator pattern Anthropic describes for long-running agent work, adapted into written rules after running it on a personal project: **69 build briefs, 63 build notes and 47 independent reviews** over the first weeks.

## The roles

| Role | Who | Does | Never does |
|---|---|---|---|
| **Director** | Me | Sets direction, makes final calls, runs the tests only a person can judge | — |
| **Lead** | Planning agent | Writes the design doc and briefs, reviews finished work, reports to me | Builds |
| **Builder** | Coding agent, separate machine | Builds exactly what one brief says, records evidence | Edits the design doc or decides scope |
| **Reviewer** | The lead, in a fresh context | Checks each done-item against the builder's evidence | Grades its own work |

## The loop

```
design doc ──► brief ──► build (fresh session) ──► build notes + evidence
     ▲                                                     │
     └──── decisions log ◄──── director's calls ◄──── review: pass / not yet
```

1. **Brief.** One brief = one sitting. More than about four new mechanics gets split (`03a`, `03b`). Each brief says what to build, how it should feel, what "done" means as checkable items, and what not to touch.
2. **Build.** The builder starts a fresh session for each brief, reads the charter, design doc and brief in a fixed order, and builds only that.
3. **Evidence.** Every done-item is marked PASS or FAIL with the evidence attached: a script assertion or a log excerpt first, a screenshot only where text can't prove it.
4. **Review.** The lead reads the notes in a separate context and writes a verdict per item. A brief passes only when every item passes.
5. **Decide.** Anything the agents can't settle comes to me as a yes/no or a pick, first line of the report.

## Rules that made it work

- **Silence is not a yes.** Approving a brief approves the brief, not every call inside it. Agent calls are logged as *draft* until I confirm them in my own words.
- **Evidence levels.** Every number is labelled `guess`, `tested (small)`, `tested (group)` or `decided`. Nothing is called proven past its level.
- **Two fix rounds, then park.** After two failed attempts at the same problem, the builder stops, writes the failure down and hands it back. A fresh session with a better brief beats a third try in a cluttered context.
- **One brief, one fresh session.** No session spans two briefs, so a mistake can't quietly carry forward.
- **The design doc wins.** If a brief and the design doc disagree, the builder follows the design doc and flags the conflict instead of guessing.
- **Escalate unclear cases.** Conflicts and surprises go into the notes for a person to decide; the builder never edits the rules it works under.
- **Cost is a requirement.** Cheaper model by default, a stronger one only for named reasons (stuck twice, architecture, judgment calls). Usage is recorded per brief, and a session that hits a plan limit stops cleanly and leaves a note saying where to resume.

## What I learned

- **Passing the checks and feeling right are different tests.** Automated checks catch what's wrong; only a person can say if it's good. The brief has to say which is which.
- **Re-running the checklist end to end catches what single fixes miss.** A full re-check after a "small" change found a timing bug in how data was saved.
- **Review for what shouldn't be there.** A dedicated pass for leaked information found data being exposed that no done-check asked about.
- **Short reports get read.** First line: what I need to decide. Detail lives in the notes.

## Templates and checker

- [`templates/`](templates): a brief, build notes and a review. Done-checks are numbered `D1`, `D2`, … so every later file answers them by number.
- [`check.py`](check.py): checks the files against the rules, with no dependencies. It flags a brief with more than four build items or unnumbered checks, notes that skip a check or give no evidence, and a review that says PASSED while a check failed.
- [`examples/receipt-splitter`](examples/receipt-splitter): an invented project run through one full loop: brief, build notes with a parked failure, and a review that holds the gate.

```bash
python check.py brief   examples/receipt-splitter/01-brief.md
python check.py notes   examples/receipt-splitter/01-brief.md examples/receipt-splitter/01-build-notes.md
python check.py review  examples/receipt-splitter/01-brief.md examples/receipt-splitter/01-review.md
python -m unittest tests/test_check.py
```

The method doesn't depend on one AI vendor: any coding agent can play the builder, as long as its work goes through the same brief, notes and review.

The project itself stays private; this repo is the method.
