# Feature Specification: Spec Alignment Review

**Feature Branch**: `004-spec-alignment-review`

**Created**: 2027-01-01

**Status**: Draft

**Input**: User description: "Add a spec alignment review to Integrated TDD, shown when a feature is completed." The checks verify ids, links, quotes and test runs, but nothing judges what a test asserts: a test can be far weaker than its acceptance scenario and still pass every gate. Whether the tests match the original intent of the feature is a key thing the developer looks at in review, without reading the behaviour checklist to find out.

## Clarifications

### Session 2027-01-01

- Q: Is a new command needed? → A: No. The review runs as part of the implement stage, when all of the feature's tasks are complete, before the final report.
- Q: Who reviews? → A: A fresh agent that wrote neither the code nor the tests, given the feature directory and the review instructions and no account of the build. If no agent can be started, the review is done inline and says it was not independent.
- Q: Does a poor verdict block completion? → A: No. It is a model's judgement. It changes no code, test or specification, and the developer is asked before anything is fixed.
- Q: Must anything about the review be checked deterministically? → A: Yes. The report must hold a verdict for every acceptance scenario, edge case and success criterion, so that none is silently skipped.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - The developer sees whether the tests match the intent (Priority: P1)

When the last task of a feature is complete, the developer is shown, item by item, whether the tests assert what the specification requires, without opening the checklist or the tests to find out.

**Why this priority**: It is the feature. Every existing check can pass while a test asserts far less than its scenario.

**Independent Test**: Build a word counter whose specification says it prints 4 for "the quick brown fox", prints 0 for an empty file, and for a missing file names the path and exits 1. Give it tests that check only return codes, none for the empty file, and an unrequested `--help` test. Complete the implement stage and read the final report.

**Acceptance Scenarios**:

1. **Given** a feature under the process whose tasks are all complete, **When** the implement stage ends, **Then** a fresh agent reviews the feature, and the final report shows a summary and a table of verdicts, worst first.
2. **Given** a test that checks only the return code of a scenario that requires printed output, **When** the review judges the scenario, **Then** the verdict is Weakened, it cites the test by file and line, and it says the output is not asserted.
3. **Given** a scenario or edge case that no test checks, **When** the review judges it, **Then** the verdict is Missing.
4. **Given** a test of behaviour the specification never asked for, **When** the review reports, **Then** that behaviour is listed as added.
5. **Given** a difference between the original request, the specification and the checklist, **When** the review reports, **Then** it is listed as drift.
6. **Given** an agent that cannot start another agent, **When** the review is due, **Then** it is done inline and the report says it was not independent.
7. **Given** a feature with a task still incomplete, **When** the implement stage ends, **Then** no review is run and the final report says why.

---

### User Story 2 - No item is silently skipped (Priority: P2)

The developer can rely on the table naming every item, because a repeatable check compares the report with the specification.

**Why this priority**: A judgement that quietly leaves out the weakest item is worse than none.

**Independent Test**: Remove one verdict row from a complete report and run the check.

**Acceptance Scenarios**:

1. **Given** a report with a verdict for every acceptance scenario, edge case and success criterion, **When** the report check runs, **Then** it passes.
2. **Given** a report that lacks a verdict for one item, **When** the report check runs, **Then** it fails and names the item.
3. **Given** a report with an unknown verdict, an item the specification does not hold, an item judged twice, a citation that does not resolve or rows that are not worst first, **When** the report check runs, **Then** it fails and names the row.
4. **Given** a report that still fails the check, **When** the implement stage reports, **Then** it says the review is incomplete and gives the findings, and no task is reopened or held.

---

### User Story 3 - The review informs and does not act (Priority: P3)

The developer decides what to do with the verdicts.

**Why this priority**: A judgement that blocks or edits would take the decision away from the person who is accountable.

**Independent Test**: Complete the acceptance feature of User Story 1 and compare the working tree before and after the review.

**Acceptance Scenarios**:

1. **Given** a report with Weakened and Missing verdicts, **When** the implement stage ends, **Then** the feature is still reported complete on the existing checks, and the gate and compliance results are unchanged.
2. **Given** a finished review, **When** the working tree is compared with its state before the review, **Then** only the report file differs.
3. **Given** verdicts that call for work, **When** the final report is shown, **Then** it asks the developer before anything is fixed.

### Edge Cases

- **EC-01**: An edge case in the specification carries no `EC-` label. It still needs a verdict, and the specification is not edited to add one.
- **EC-02**: The specification has no edge cases or no success criteria. The report check asks for none.
- **EC-03**: The project has no test tooling, or an obligation is deferred, exempt or manual. The item is Not testable, with the reason.
- **EC-04**: The feature was planned before the behaviour checklist existed. The review runs and reports that there is no checklist to compare.
- **EC-05**: The feature has no Verification Plan. No review is run.
- **EC-06**: No report file exists when the report check runs. The check says so and does not pass.
- **EC-07**: A report from an earlier run exists. It is replaced, not added to.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The implement stage MUST run the review when every task of a feature under the process is complete, before the final report, and MUST NOT add a command.
- **FR-002**: The review MUST be done by a fresh agent given only the feature directory and the review instructions. Where none can be started it MUST be done inline, and the report MUST say it was not independent.
- **FR-003**: The reviewer MUST read `spec.md` first, including the Input line and clarifications, and record the outcomes each acceptance scenario, edge case and success criterion requires, before it reads the checklist, plan, evidence or test code.
- **FR-004**: Each item MUST be judged against the specification, not the checklist, as Covered, Weakened, Missing or Not testable.
- **FR-005**: Each verdict MUST cite a file and line. A Weakened or Missing verdict MUST say what is not asserted, and a Not testable verdict MUST give the reason.
- **FR-006**: The report MUST list behaviour the tests expect that the specification never asked for, and drift between the original request, the specification and the checklist.
- **FR-007**: The full report MUST be saved as `tests/spec-alignment.md` in the feature directory, and its summary and table, worst first (Missing, Weakened, Not testable, Covered), MUST appear in the final report.
- **FR-008**: The review MUST NOT block completion, MUST change no code, test or specification, and MUST ask the developer before anything is fixed.
- **FR-009**: The check script MUST report, the same way each time, any acceptance scenario, edge case or success criterion with no verdict or more than one, any unknown item or verdict, any missing reason or unresolvable citation, and rows out of order.
- **FR-010**: Existing checks, gates and compliance results MUST be unchanged.
- **FR-011**: The README, with its Known limits, the CHANGELOG, the examples and both manifest versions MUST describe the review, as version 0.4.0.

### Key Entities

- **Reviewed item**: an acceptance scenario, edge case or success criterion of the specification, with an id and the line it is on.
- **Verdict**: one item's judgement, with its citation and what is not asserted.
- **Alignment report**: the saved document: reviewer, summary, verdicts, required outcomes, added behaviour and drift.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: For the word counter of User Story 1, the review reports the first and third scenarios as Weakened, the empty file as Missing and `--help` as added.
- **SC-002**: A developer can say from the final report which items the tests do not fully assert, without opening the checklist or a test.
- **SC-003**: The report check gives the same result on ten runs of the same input, and reports every seeded omission.
- **SC-004**: A feature is completed with the standard commands only.
- **SC-005**: Every check that existed before gives the same result as before.

## Assumptions

- Functional requirements get no verdict of their own: they are read for the outcomes they add to a scenario, edge case or success criterion. The developer asked for verdicts on those three.
- An edge case is one top-level list item under the specification's Edge Cases heading. One without a label is named by its position.
- The review is for features under the process. A feature with no Verification Plan carries on as core Spec Kit does.
- "Cannot start an agent" is the coding agent's own knowledge of its tools. Independence is stated in the report and is not verified by a check.
