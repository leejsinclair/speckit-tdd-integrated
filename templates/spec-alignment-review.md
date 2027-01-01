# Spec alignment review

You are reviewing whether the tests of one feature assert what its specification asks for.
You are given the feature directory. You did not write the code or the tests, and you need
no account of how they were built: judge what is in the files.

The report is the only file you write. Change no code, no test, no specification and no
other document, and run no test. Replace any earlier report.

`CHECK` stands for
`python3 .specify/extensions/integrated-tdd/scripts/python/tdd_check.py`, run from the
repository root.

## Step 1: the specification, and nothing else

Read `spec.md` in the feature directory, including the original request on its **Input**
line and its Clarifications. Do not open the behaviour checklist, the plan, the evidence,
the code or a test yet.

List the items that need a verdict:

```bash
CHECK alignment --list --feature-dir <feature directory>
```

Start the report, `tests/spec-alignment.md` in the feature directory, and write under
`## Required outcomes`, for each item listed, every outcome the specification requires of
it: each value, message, status, effect and condition. A scenario that says a thing is
printed and the exit status is 1 has two outcomes. Use the functional requirements and
clarifications for the detail they add to an item.

## Step 2: the tests

Only then read the behaviour checklist (`tests/behaviour-checklist.md`), the plan, the
evidence and the test code, and as much of the implementation as you need to understand
what a test exercises. A feature may have no checklist: say so under `## Drift`.

Judge each item against the specification, not the checklist. A test that proves what a
weaker checklist item says does not cover the scenario. Search all the project's tests, not
only those the evidence names.

| Verdict | Meaning |
|---------|---------|
| Covered | A test asserts every required outcome |
| Weakened | A test asserts only part of them, asserts something looser, or mocks the behaviour under test |
| Missing | No test runs the item's case |
| Not testable | A manual check, a deferral, an exemption or no test tooling, with the reason |

A test that runs the item's case and asserts something looser, such as only the exit status
where output is required, is Weakened and not Missing, even when it asserts none of the
required outcomes. It is Missing when no test gives the item's input or brings about its
condition.

Judge what a test asserts. That the code behaves correctly, that a test passed, or that a
test's name promises an outcome is not an assertion of it. An exit status shows nothing
about what was printed. An item whose verification is recorded as manual, deferred or
exempt, and which no test asserts, is Not testable; give the recorded reason.

## Step 3: what was added, and what drifted

- `## Added behaviour`: behaviour the tests expect that the specification never asked for,
  each with its file and line. Write `None.` when there is none.
- `## Drift`: differences between the original request, the specification and the
  checklist: anything lost, added or changed from one to the next. Write `None.` when there
  is none.

## The report

```markdown
# Spec alignment review: <feature directory name>

**Reviewer**: independent agent

## Summary

Two or three sentences: how many items hold each verdict, and the most serious gap.

## Verdicts

| Item | Verdict | Evidence | Not asserted or reason |
|------|---------|----------|------------------------|
| EC-01 | Missing | specs/001-example/spec.md:40 | No test gives an empty input. |
| US1-AS1 | Weakened | tests/test_example.py:12 | The printed total is not asserted. |
| US1-AS2 | Covered | tests/test_example.py:20-24 | |

## Required outcomes

## Added behaviour

## Drift
```

- The `**Reviewer**` line reads `independent agent`, or `inline, not independent` when you
  also wrote the code or tests, or were part of the work that did.
- One row for every item of `alignment --list`, with its id as listed, and no other row.
- Rows are worst first: Missing, Weakened, Not testable, Covered.
- Evidence is one or more `path:line` or `path:first-last`, with the path from the
  repository root. Put a path that holds spaces in backticks, with its line, as in
  `` `my tests/test_example.py:12` ``. Cite the test that you judged. For Missing and Not testable, where there
  is no test, cite the line that requires or excuses it.
- The last column says what is not asserted, or why the item is not testable. It is empty
  only for Covered. Write a vertical bar inside it as `\|`.

Finish by running, and correcting what it reports:

```bash
CHECK alignment --feature-dir <feature directory>
```
