import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import check  # noqa: E402

EX = ROOT / "examples" / "receipt-splitter"
BRIEF = (EX / "01-brief.md").read_text()
NOTES = (EX / "01-build-notes.md").read_text()
REVIEW = (EX / "01-review.md").read_text()


class Brief(unittest.TestCase):
    def test_example_is_clean(self):
        self.assertEqual(check.check_brief(BRIEF), [])

    def test_reads_done_check_ids(self):
        self.assertEqual(check.done_checks(BRIEF), ["D1", "D2", "D3", "D4"])

    def test_too_many_build_items(self):
        five = "\n".join(f"{i}. thing" for i in range(1, 6))
        text = f"## What to build\n{five}\n## Done means\n- [ ] D1: x\n## What not to touch\n- y\n"
        self.assertTrue(any("split the brief" in p for p in check.check_brief(text)))

    def test_missing_section(self):
        text = "## What to build\n1. a\n## Done means\n- [ ] D1: x\n"
        self.assertTrue(any("what not to touch" in p.lower() for p in check.check_brief(text)))

    def test_unnumbered_checks(self):
        text = "## What to build\n1. a\n## Done means\n- [ ] works\n## What not to touch\n- y\n"
        self.assertTrue(any("numbered done-checks" in p for p in check.check_brief(text)))


class Notes(unittest.TestCase):
    def test_example_is_clean(self):
        self.assertEqual(check.check_notes(BRIEF, NOTES), [])

    def test_missing_check(self):
        notes = NOTES.replace("| D4: nothing else changed", "| nothing else changed")
        self.assertIn("D4 has no row in the notes", check.check_notes(BRIEF, notes))

    def test_no_evidence(self):
        notes = NOTES.replace(
            "`test_shares_sum_to_total` passed, 1,000 cases, 0 failures", "")
        self.assertIn("D2: no evidence", check.check_notes(BRIEF, notes))

    def test_bad_status(self):
        notes = NOTES.replace("| D1: sample receipt matches `expected.csv` | PASS |",
                              "| D1: sample receipt matches `expected.csv` | looks good |")
        self.assertTrue(any(p.startswith("D1: status") for p in check.check_notes(BRIEF, notes)))


class Review(unittest.TestCase):
    def test_example_is_clean(self):
        self.assertEqual(check.check_review(BRIEF, REVIEW), [])

    def test_passed_with_a_failing_check(self):
        review = REVIEW.replace("## Verdict: NOT YET PASSED", "## Verdict: PASSED")
        self.assertIn("verdict is PASSED but not every check passed",
                      check.check_review(BRIEF, review))

    def test_not_yet_when_everything_passed(self):
        review = REVIEW.replace("| Fail |", "| Pass |")
        self.assertIn("every check passed but the verdict says NOT YET PASSED",
                      check.check_review(BRIEF, review))


if __name__ == "__main__":
    unittest.main()
