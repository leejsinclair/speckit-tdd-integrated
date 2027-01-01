# Spec alignment review: 001-word-count

**Reviewer**: independent agent

## Summary

Of 4 items, 2 are Missing (US1-AS2, SC-001), 2 are Weakened (US1-AS1, US1-AS3), and none are Covered or Not testable. The most serious gap is that no test reads the counter's output, so neither a correct count nor the naming of a missing path is asserted, although the evidence file records every obligation as verified.

## Verdicts

| Item | Verdict | Evidence | Not asserted or reason |
|------|---------|----------|------------------------|
| US1-AS2 | Missing | specs/001-word-count/spec.md:24 | No test runs the counter on an empty file, so the printed 0 is never checked. |
| SC-001 | Missing | specs/001-word-count/spec.md:38 | No test reads the output. The four-word file is run, but only its exit status is asserted; the empty file is not run at all. |
| US1-AS1 | Weakened | tests/test_wordcount.py:12-16 | The printed 4 is not asserted; only exit status 0 is. |
| US1-AS3 | Weakened | tests/test_wordcount.py:18-19 | That the missing path is named is not asserted; only exit status 1 is. |

## Required outcomes

- **US1-AS1**: for a file holding "the quick brown fox", the counter prints 4 (the number of words in the given file, FR-001).
- **US1-AS2**: for an empty file, the counter prints 0.
- **US1-AS3**: for a path with no file, the counter names that path (FR-002) and exits with status 1.
- **SC-001**: the output shows the right count for each file of the acceptance scenarios that has one: 4 for the "the quick brown fox" file and 0 for the empty file, readable by a person from the output.

## Added behaviour

- `--help` exits with status 0 (tests/test_wordcount.py:21-22). The specification asks for no help option.
- A successful count exits with status 0 (tests/test_wordcount.py:16). This is the usual convention, but the specification states an exit status only for a missing file.

## Drift

- Request to specification: the specification adds exit status 1 for a missing file (US1-AS3, FR-002) and the empty-file case printing 0 (US1-AS2). Neither is in the request. Nothing from the request is lost.
- Specification to checklist: SC-001 covers each file of the acceptance scenarios, but only BI-001 lists it. BI-002 (the empty file) does not, and the plan's VO-002 likewise omits it.
