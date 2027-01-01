"""Wording of the spec alignment review (004, T004): instructions, rules, wrapper, manifest.

The review is carried out by an agent from these texts, so the tests fix what they must say.
"""

import os
import unittest

from support import REPO, run_check
from test_manifests import AGENT_NAMES, RULES_FILE, read_repo

INSTRUCTIONS = os.path.join("templates", "spec-alignment-review.md")
INSTALLED = ".specify/extensions/integrated-tdd/templates/spec-alignment-review.md"


def flat(text):
    """The text with line breaks and quote markers folded, so that reflowing changes nothing."""
    return " ".join(line.lstrip("> ") for line in text.splitlines() if line.strip()).replace("  ", " ")


def section(text, heading):
    level = heading.split(" ")[0]
    start = text.index("\n" + heading + "\n")
    end = text.find("\n" + level + " ", start + 1)
    return flat(text[start : end if end != -1 else len(text)])


class InstructionsTest(unittest.TestCase):
    def test_the_specification_is_read_before_anything_else(self):
        text = flat(read_repo(INSTRUCTIONS))
        for phrase in (
            "**Input**",
            "Clarifications",
            "alignment --list",
            "Only then",
            "behaviour checklist",
        ):
            self.assertIn(phrase, text)
        self.assertLess(text.index("## Required outcomes"), text.index("Only then"))

    def test_the_verdicts_are_defined(self):
        text = read_repo(INSTRUCTIONS)
        for name in ("Covered", "Weakened", "Missing", "Not testable"):
            self.assertIn(f"| {name} |", text)
        for phrase in ("mocks the behaviour under test", "against the specification, not the checklist"):
            self.assertIn(phrase, flat(text))

    def test_the_report_format_is_the_one_the_script_reads(self):
        text = read_repo(INSTRUCTIONS)
        for line in (
            "tests/spec-alignment.md",
            "| Item | Verdict | Evidence | Not asserted or reason |",
            "## Summary",
            "## Verdicts",
            "## Added behaviour",
            "## Drift",
            "independent agent",
            "inline, not independent",
            "worst first",
        ):
            self.assertIn(line, text)

    def test_the_reviewer_changes_nothing_else(self):
        text = flat(read_repo(INSTRUCTIONS))
        self.assertIn("The report is the only file you write", text)

    def test_no_coding_agent_is_named(self):
        text = read_repo(INSTRUCTIONS).lower()
        for name in AGENT_NAMES:
            self.assertNotIn(name, text)

    def test_running_the_case_and_asserting_something_looser_is_weakened(self):
        text = flat(read_repo(INSTRUCTIONS))
        self.assertIn("| Missing | No test runs the item's case |", text)
        self.assertIn("is Weakened and not Missing, even when it asserts none of the required outcomes", text)

    def test_a_path_with_spaces_is_cited_in_backticks(self):
        self.assertIn("a path that holds spaces in backticks", flat(read_repo(INSTRUCTIONS)))

    def test_the_manifest_ships_it(self):
        self.assertIn('file: "templates/spec-alignment-review.md"', read_repo("extension.yml"))


class RulesTest(unittest.TestCase):
    def test_the_rules_describe_the_review(self):
        text = section(read_repo(RULES_FILE), "## Spec alignment review")
        for phrase in (
            "every task",
            "fresh agent",
            "not an account of the build",
            "inline",
            "does not block completion",
            "ask the developer before",
            "tdd_check.py alignment",
        ):
            self.assertIn(phrase, text)


class WrapperTest(unittest.TestCase):
    def setUp(self):
        self.text = read_repo("preset", "commands", "speckit.implement.md")

    def test_the_review_step_is_between_the_gate_and_the_report(self):
        self.assertLess(self.text.index("gate --all"), self.text.index("### Spec alignment review"))
        self.assertLess(self.text.index("### Spec alignment review"), self.text.index("### End-of-stage report"))

    def test_the_step(self):
        text = section(self.text, "### Spec alignment review")
        for phrase in (
            "every task in `tasks.md` is marked `[X]`",
            "Start a fresh agent",
            INSTALLED,
            "nothing about the build",
            "inline, not independent",
            "tdd_check.py alignment",
            "Do not write or change a verdict yourself",
            "once",
        ):
            self.assertIn(phrase, text)

    def test_an_earlier_report_is_never_shown_as_this_run(self):
        step = section(self.text, "### Spec alignment review")
        self.assertIn("Remove any earlier `tests/spec-alignment.md`", step)
        self.assertLess(step.index("Remove any earlier"), step.index("Start a fresh agent"))
        self.assertIn("not run for any reason", section(self.text, "### End-of-stage report"))

    def test_the_final_report_shows_it_and_asks_before_any_fix(self):
        text = section(self.text, "### End-of-stage report")
        for phrase in (
            "`## Summary` and `## Verdicts`",
            "worst first",
            "review was not run",
            "incomplete",
            "Ask the developer before fixing",
        ):
            self.assertIn(phrase, text)


EXAMPLE = os.path.join(REPO, "examples", "runs", "spec-alignment")


class ExampleTest(unittest.TestCase):
    """The word counter: every existing check passes, and the review finds the weak tests."""

    def test_the_gate_passes_the_weak_tests(self):
        result = run_check(["gate", "--all"], EXAMPLE)
        self.assertEqual(result.code, 0, result.out + result.err)

    def test_the_report_passes_and_holds_the_expected_verdicts(self):
        result = run_check(["alignment"], EXAMPLE)
        self.assertEqual(result.code, 0, result.out + result.err)
        feature = os.path.join(EXAMPLE, "specs", "001-word-count")
        report = read_repo(feature, "tests", "spec-alignment.md")
        for row in ("| US1-AS1 | Weakened |", "| US1-AS2 | Missing |", "| US1-AS3 | Weakened |"):
            self.assertIn(row, report)
        self.assertIn("--help", report.split("## Added behaviour")[1].split("## Drift")[0])


class DocumentsTest(unittest.TestCase):
    def test_the_readme_describes_the_review_and_its_limits(self):
        text = read_repo("README.md")
        self.assertIn("\n## Spec alignment review\n", text)
        limits = section(text, "## Known limits")
        for phrase in ("model's judgement", "cites real lines", "independent", "Functional requirements"):
            self.assertIn(phrase, limits)

    def test_the_changelog_the_examples_and_the_story(self):
        self.assertIn("### 0.4.0", read_repo("CHANGELOG.md"))
        self.assertIn("spec-alignment/", read_repo("examples", "runs", "README.md"))
        self.assertIn("spec-alignment.md", read_repo("examples", "stories", "10-tests-weaker-than-the-spec.md"))


if __name__ == "__main__":
    unittest.main()
