#!/usr/bin/env python3
"""Check briefs, build notes and reviews against the method's rules.

    python check.py brief   BRIEF.md
    python check.py notes   BRIEF.md NOTES.md
    python check.py review  BRIEF.md REVIEW.md

Done-checks are numbered D1, D2, ... in the brief. The notes and the review
must answer every one of them, by number. Exit code 0 = clean, 1 = problems.
Standard library only.
"""
import re
import sys

MAX_BUILD_ITEMS = 4
CHECK_ID = re.compile(r"\bD(\d+)\b")


def sections(text):
    """Map each '## Heading' (lowercased) to the text under it."""
    out, current = {}, None
    for line in text.splitlines():
        if line.startswith("## "):
            current = line[3:].strip().lower()
            out[current] = []
        elif current is not None:
            out[current].append(line)
    return {k: "\n".join(v) for k, v in out.items()}


def table_rows(text):
    """Rows of the first markdown table in text, header and divider removed."""
    rows = [l for l in text.splitlines() if l.strip().startswith("|")]
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    return [r for r in cells[1:] if not all(set(c) <= set("-: ") for c in r)]


def done_checks(brief_text):
    """The brief's done-check ids, in order, e.g. ['D1', 'D2']."""
    body = sections(brief_text).get("done means", "")
    ids = []
    for line in body.splitlines():
        m = re.match(r"\s*- \[[ xX]\]\s*\**(D\d+)\b", line)
        if m:
            ids.append(m.group(1))
    return ids


def check_brief(text):
    problems = []
    secs = sections(text)
    for name in ("what to build", "done means", "what not to touch"):
        if name not in secs or not secs[name].strip():
            problems.append(f"missing or empty section: '## {name.title()}'")
    build = secs.get("what to build", "")
    items = [l for l in build.splitlines() if re.match(r"\d+\.\s", l)]
    if len(items) > MAX_BUILD_ITEMS:
        problems.append(f"{len(items)} build items; split the brief (limit {MAX_BUILD_ITEMS})")
    ids = done_checks(text)
    if not ids:
        problems.append("no numbered done-checks (write them as '- [ ] D1: ...')")
    if len(ids) != len(set(ids)):
        problems.append("done-check ids repeat")
    return problems


def answers(text, heading):
    """{check id: (status, evidence)} from the table under a heading."""
    out = {}
    for row in table_rows(sections(text).get(heading, "")):
        m = CHECK_ID.search(row[0]) if row else None
        if m and len(row) >= 3:
            out[f"D{m.group(1)}"] = (row[1].upper(), row[2])
    return out


def compare(brief_ids, got, allowed, label):
    problems = []
    for cid in brief_ids:
        if cid not in got:
            problems.append(f"{cid} has no row in the {label}")
            continue
        status, evidence = got[cid]
        if status not in allowed:
            problems.append(f"{cid}: status '{status}' is not one of {', '.join(sorted(allowed))}")
        if not evidence or evidence.startswith("<"):
            problems.append(f"{cid}: no evidence")
    for cid in got:
        if cid not in brief_ids:
            problems.append(f"{cid} is in the {label} but not in the brief")
    return problems


def check_notes(brief_text, notes_text):
    got = answers(notes_text, "done-checks")
    return compare(done_checks(brief_text), got, {"PASS", "FAIL"}, "notes")


def check_review(brief_text, review_text):
    got = answers(review_text, "done-checks, one by one")
    problems = compare(done_checks(brief_text), got, {"PASS", "PARTIAL", "NOT TESTED", "FAIL"}, "review")
    m = re.search(r"## Verdict:\s*(.+)", review_text)
    verdict = m.group(1).strip().upper() if m else ""
    all_pass = bool(got) and all(s == "PASS" for s, _ in got.values())
    if verdict.startswith("PASSED") and not all_pass:
        problems.append("verdict is PASSED but not every check passed")
    if verdict.startswith("NOT YET") and all_pass and not problems:
        problems.append("every check passed but the verdict says NOT YET PASSED")
    if not verdict:
        problems.append("no '## Verdict:' line")
    return problems


def main(argv):
    usage = __doc__.strip().splitlines()[2:5]
    if len(argv) < 2:
        print("\n".join(usage))
        return 2
    kind, files = argv[0], argv[1:]
    texts = [open(f, encoding="utf-8").read() for f in files]
    if kind == "brief" and len(texts) == 1:
        problems = check_brief(texts[0])
    elif kind == "notes" and len(texts) == 2:
        problems = check_notes(*texts)
    elif kind == "review" and len(texts) == 2:
        problems = check_review(*texts)
    else:
        print("\n".join(usage))
        return 2
    for p in problems:
        print(f"{files[-1]}: {p}")
    if not problems:
        print(f"{files[-1]}: ok")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
