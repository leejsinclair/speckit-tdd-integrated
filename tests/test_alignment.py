"""The spec alignment report check (004, T002).

The review is a model's judgement. What the script establishes is that every acceptance
scenario, edge case and success criterion has a verdict, and that each row is well formed.
"""

import json
import os
import unittest

from support import FEATURE_REL, RepoCase, snapshot, write

SPEC = """\
# Feature Specification: Word Count

**Input**: User description: "Count the words in a file"

## User Scenarios & Testing

### User Story 1 - Count words (Priority: P1)

**Acceptance Scenarios**:

1. **Given** a file holding "the quick brown fox", **When** it is counted, **Then** 4 is printed.
2. **Given** a missing file, **When** it is counted, **Then** the path is named
   and the exit status is 1.

### Edge Cases

<!--
- A commented-out example that is not an edge case.
-->

- **EC-01**: An empty file prints 0.
- A file of blank lines prints 0.
  - A nested note that is part of the item above.

## Success Criteria

- **SC-001**: Counts are right for every test file.
"""

# Line numbers in SPEC: scenarios 11 and 12, edge cases 21 and 22, the criterion 27.
TESTS = "first\nsecond\nthird\n"

HEADER = "| Item | Verdict | Evidence | Not asserted or reason |\n|---|---|---|---|\n"
GOOD_ROWS = [
    "| EC-01 | Missing | spec.md:21 | No test reads an empty file. |",
    "| US1-AS1 | Weakened | tests/test_count.py:2 | The printed 4 is not asserted. |",
    "| EDGE-2 | Not testable | spec.md:22 | Deferred: no tooling. |",
    "| US1-AS2 | Covered | tests/test_count.py:1-3 | — |",
    "| SC-001 | Covered | `tests/test_count.py:3` | |",
]
ITEMS = ["US1-AS1", "US1-AS2", "EC-01", "EDGE-2", "SC-001"]


def report(rows=GOOD_ROWS, reviewer="independent agent"):
    return (
        "# Spec alignment review: 001-demo\n\n"
        f"**Reviewer**: {reviewer}\n\n"
        "## Summary\n\nOne item is missing.\n\n"
        "## Verdicts\n\n" + HEADER + "\n".join(rows) + "\n\n## Added behaviour\n\nNone.\n"
    )


class AlignmentCase(RepoCase):
    def project(self, spec=SPEC, text=None):
        root = self.repo()
        write(root, [FEATURE_REL, "spec.md"], spec)
        write(root, ["tests", "test_count.py"], TESTS)
        if text is not None:
            write(root, [FEATURE_REL, "tests", "spec-alignment.md"], text)
        return root

    def align(self, root, *options):
        return self.check(["alignment", "--feature-dir", FEATURE_REL, *options], root)

    def findings(self, rows=GOOD_ROWS, **kwargs):
        result = self.align(self.project(text=report(rows, **kwargs)))
        self.assertEqual(result.code, 1, result.out + result.err)
        lines = result.out.splitlines()
        self.assertTrue(lines[0].startswith("alignment: failed, "), lines[0])
        return lines[1:]


class ListTest(AlignmentCase):
    def test_list_names_every_item_with_its_line(self):
        result = self.align(self.project(), "--list")
        self.assertEqual(result.code, 0, result.err)
        self.assertEqual(
            result.out.splitlines(),
            [
                "Items: 5",
                'US1-AS1 spec.md:11: **Given** a file holding "the quick brown fox", '
                "**When** it is counted, **Then** 4 is printed.",
                "US1-AS2 spec.md:12: **Given** a missing file, **When** it is counted, **Then** the path is named",
                "EC-01 spec.md:21: **EC-01**: An empty file prints 0.",
                "EDGE-2 spec.md:22: A file of blank lines prints 0.",
                "SC-001 spec.md:27: **SC-001**: Counts are right for every test file.",
            ],
        )

    def test_list_as_json(self):
        result = self.align(self.project(), "--list", "--json")
        data = json.loads(result.out)
        self.assertEqual([item["id"] for item in data["items"]], ITEMS)
        self.assertEqual(data["items"][2]["line"], 21)

    def test_edge_cases_written_as_paragraphs_are_still_items(self):
        spec = "## Edge Cases\n\nAn empty file prints 0.\n\nA binary file is refused,\nwith its path.\n"
        result = self.align(self.project(spec=spec), "--list")
        self.assertEqual(
            result.out.splitlines(),
            ["Items: 2", "EDGE-1 spec.md:3: An empty file prints 0.", "EDGE-2 spec.md:5: A binary file is refused,"],
        )


class LayoutTest(AlignmentCase):
    """Layouts of spec.md in which an item must not be dropped (PR 3 review)."""

    def listed(self, spec):
        result = self.align(self.project(spec=spec), "--list")
        self.assertEqual(result.code, 0, result.err)
        return [line.split(": ", 1) for line in result.out.splitlines()[1:]]

    def texts(self, spec):
        return [text for _ident, text in self.listed(spec)]

    def test_subheadings_stay_inside_the_section(self):
        spec = "## Edge Cases\n\n#### Input\n\n- a\n\n### Errors\n\n- b\n\n## Other\n\n- not one\n"
        self.assertEqual(self.texts(spec), ["a", "b"])

    def test_paragraphs_and_list_items_are_both_kept(self):
        spec = "### Edge Cases\n\n**EC-01**: x\n\n**EC-02**: y\n\n- z\n\nA last one.\n"
        self.assertEqual(self.texts(spec), ["**EC-01**: x", "**EC-02**: y", "z", "A last one."])

    def test_a_lead_in_to_a_list_is_not_an_item(self):
        spec = "### Edge Cases\n\nThe counter also handles\nthe following:\n\n- a\n\n  More about a.\n"
        self.assertEqual(self.texts(spec), ["a"])

    def test_an_indented_list_has_one_item_per_marker(self):
        spec = "### Edge Cases\n\n  - a\n    - part of a\n  - b\n"
        self.assertEqual(self.texts(spec), ["a", "b"])

    def test_a_comment_opener_in_code_hides_nothing(self):
        spec = "### Edge Cases\n\n- a `<!--` file\n- b\n\n```text\n<!--\n```\n\n- c\n\n<!-- - no -->\n- d -->\n"
        self.assertEqual(self.texts(spec), ["a `<!--` file", "b", "c", "d -->"])

    def test_a_comment_between_scenarios_hides_none_of_them(self):
        spec = SPEC.replace("2. **Given** a missing file", "<!-- a note -->\n2. **Given** a missing file")
        idents = [ident.split()[0] for ident, _text in self.listed(spec)]
        self.assertEqual(idents, ["US1-AS1", "US1-AS2", "EC-01", "EDGE-2", "SC-001"])

    def test_a_fence_closes_only_on_its_own_mark(self):
        spec = "### Edge Cases\n\n~~~\n```\n- example\n```\n~~~\n\n- a\n\n```\n- example\n````\n\n- b\n"
        self.assertEqual(self.texts(spec), ["a", "b"])

    def test_a_marker_with_a_parenthesis(self):
        self.assertEqual(self.texts("### Edge Cases\n\n 1) a\n 2) b\n"), ["a", "b"])

    def test_a_criterion_is_listed_where_it_is_defined(self):
        spec = "## Clarifications\n\n- This changes **SC-001**.\n\n## Success Criteria\n\n- **SC-001**: Right.\n"
        self.assertEqual(self.listed(spec), [["SC-001 spec.md:7", "**SC-001**: Right."]])


class CitationTest(AlignmentCase):
    def test_paths_with_brackets_parentheses_and_spaces(self):
        root = self.project()
        for parts in (["app", "[id]", "page.test.ts"], ["app", "(shop)", "a.ts"], ["my tests", "a.py"]):
            write(root, parts, TESTS)
        for cell in (
            "app/[id]/page.test.ts:3",
            "app/(shop)/a.ts:2",
            "`my tests/a.py:1-2`",
            "`my tests/a.py`:3",
            "(tests/test_count.py:1)",
            "`tests/test_count.py:1`, `spec.md:2`",
        ):
            rows = GOOD_ROWS[:4] + [f"| SC-001 | Covered | {cell} | |"]
            write(root, [FEATURE_REL, "tests", "spec-alignment.md"], report(rows))
            result = self.align(root)
            self.assertEqual(result.code, 0, cell + "\n" + result.out)


class CheckTest(AlignmentCase):
    def test_a_complete_report_passes_and_counts(self):
        root = self.project(text=report())
        before = snapshot(root)
        result = self.align(root)
        self.assertEqual(result.code, 0, result.out + result.err)
        self.assertEqual(
            result.out.splitlines(),
            ["alignment: passed", "Counts: 1 Missing, 1 Weakened, 1 Not testable, 2 Covered"],
        )
        self.assertEqual(snapshot(root), before)

    def test_no_report(self):
        result = self.align(self.project())
        self.assertEqual(result.code, 1)
        self.assertEqual(
            result.out.splitlines(), ["alignment: failed, 1 finding", "A0 tests/spec-alignment.md: no report"]
        )

    def test_no_verdicts_table(self):
        result = self.align(self.project(text="**Reviewer**: independent agent\n"))
        self.assertIn("A0 tests/spec-alignment.md: no heading '## Verdicts'", result.out)

    def test_a_specification_with_no_items(self):
        result = self.align(self.project(spec="# Nothing here\n", text=report([])))
        self.assertIn("A0 spec.md: no acceptance scenario, edge case or success criterion found", result.out)

    def test_every_omitted_item_is_named(self):
        for index, ident in enumerate(["EC-01", "US1-AS1", "EDGE-2", "US1-AS2", "SC-001"]):
            rows = GOOD_ROWS[:index] + GOOD_ROWS[index + 1 :]
            self.assertEqual(self.findings(rows), [f"A1 {ident}: no verdict"], ident)

    def test_an_item_judged_twice(self):
        self.assertEqual(self.findings(GOOD_ROWS + [GOOD_ROWS[-1]]), ["A1 SC-001: more than one verdict"])

    def test_an_item_the_specification_does_not_hold(self):
        rows = GOOD_ROWS + ["| US9-AS1 | Covered | spec.md:1 | — |"]
        self.assertEqual(self.findings(rows), ["A2 US9-AS1: is not an item of spec.md"])

    def test_an_unknown_verdict(self):
        rows = GOOD_ROWS[:4] + ["| SC-001 | Partial | spec.md:1 | Something. |"]
        self.assertEqual(
            self.findings(rows), ["A3 SC-001: verdict 'Partial' is not one of Missing, Weakened, Not testable, Covered"]
        )

    def test_citations_that_do_not_resolve(self):
        for cell, reason in (
            ("the test file", "cites no file and line"),
            ("tests/absent.py:1", "cites tests/absent.py:1, which does not exist"),
            ("tests/test_count.py:4", "cites tests/test_count.py:4, which does not exist"),
            ("tests/test_count.py:2, spec.md:999", "cites spec.md:999, which does not exist"),
        ):
            rows = GOOD_ROWS[:4] + [f"| SC-001 | Covered | {cell} | — |"]
            self.assertEqual(self.findings(rows), [f"A4 SC-001: {reason}"], cell)

    def test_a_verdict_other_than_covered_says_why(self):
        rows = [GOOD_ROWS[0], "| US1-AS1 | Weakened | tests/test_count.py:2 | — |", *GOOD_ROWS[2:]]
        self.assertEqual(
            self.findings(rows), ["A5 US1-AS1: says nothing about what is not asserted or why it is not testable"]
        )

    def test_rows_must_be_worst_first(self):
        rows = [GOOD_ROWS[1], GOOD_ROWS[0], *GOOD_ROWS[2:]]
        self.assertEqual(self.findings(rows), ["A6 EC-01: Missing is listed after Weakened: rows are worst first"])

    def test_the_reviewer_line(self):
        self.assertEqual(
            self.findings(reviewer="me"),
            ["A7 Reviewer: must be 'independent agent' or 'inline, not independent'"],
        )
        result = self.align(self.project(text=report(reviewer="inline, not independent")))
        self.assertEqual(result.code, 0, result.out)

    def test_the_same_result_on_ten_runs(self):
        root = self.project(text=report(GOOD_ROWS[2:]))
        outputs = {self.align(root).out for _ in range(10)}
        self.assertEqual(len(outputs), 1)

    def test_a_missing_specification_is_a_usage_error(self):
        root = self.project(text=report())
        os.remove(os.path.join(root, FEATURE_REL, "spec.md"))
        self.assertEqual(self.align(root).code, 2)


class GateCommentTest(RepoCase):
    """The gates read spec.md with HTML comments removed (PR 3)."""

    def plan(self, old, new):
        root = self.repo("valid-minimal")
        path = os.path.join(root, FEATURE_REL, "spec.md")
        with open(path) as handle:
            text = handle.read()
        self.assertIn(old, text)
        write(root, [FEATURE_REL, "spec.md"], text.replace(old, new, 1))
        return self.check(["plan", "--feature-dir", FEATURE_REL], root)

    def test_a_comment_between_scenarios_hides_none_of_them(self):
        result = self.plan("2. **Given** a cart", "<!-- a note -->\n2. **Given** a cart")
        self.assertEqual(result.code, 0, result.out)

    def test_a_scenario_after_a_comment_needs_coverage(self):
        third = "\n<!--\nOver two lines.\n-->\n3. **Given** a third, **When** run, **Then** done.\n\n---"
        result = self.plan("\n\n---", third)
        self.assertIn("C1 US1-AS3: no obligation and no exemption", result.out)

    def test_a_commented_out_requirement_is_not_one(self):
        result = self.plan("## Success Criteria", "<!-- - **FR-009**: Dropped. -->\n\n## Success Criteria")
        self.assertEqual(result.code, 0, result.out)


if __name__ == "__main__":
    unittest.main()
