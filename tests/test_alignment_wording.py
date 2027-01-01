"""Wording of the spec alignment review (004, T004): instructions, rules, wrapper, manifest.

The review is carried out by an agent from these texts, so the tests fix what they must say.
"""

import os
import unittest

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


if __name__ == "__main__":
    unittest.main()
