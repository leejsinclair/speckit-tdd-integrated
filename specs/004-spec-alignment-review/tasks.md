---

description: "Task list for the Spec Alignment Review"
---

# Tasks: Spec Alignment Review

**Input**: Design documents from `/specs/004-spec-alignment-review/`

**Tests**: mandatory (constitution IV). As in 003: each test task is committed while its new
tests fail, with the failure in the commit message; the implementation is a later commit.
No existing fixture or assertion changes, except the two that name the released version.

## Phase 1: Setup

- [X] T001 Confirm the unit suite passes on the branch base before any change, in tests/

## Phase 2: User Story 2, no item is silently skipped (P2, built first)

The check defines the report format that the review writes, so it comes first.

**Independent test**: remove one verdict row from a complete report and run `alignment`.

- [X] T002 [US2] Write failing tests for `alignment --list` and rules A0 to A7 in tests/test_alignment.py
- [X] T003 [US2] Implement the `alignment` subcommand in scripts/python/tdd_check.py

## Phase 3: User Stories 1 and 3, the review and its limits (P1, P3)

**Independent test**: the word counter of SC-001.

- [X] T004 [US1] Write failing wording tests for the instructions, rules, wrapper and manifest in tests/test_alignment_wording.py
- [X] T005 [US1] Write templates/spec-alignment-review.md and list it in extension.yml
- [X] T006 [US1] Add the review section to templates/tdd-process-rules.md
- [X] T007 [US3] Add the review step and report bullet to preset/commands/speckit.implement.md
- [X] T008 [US1] Install both packages in a throwaway project and run the word counter through `/speckit-implement`; record the result in specs/004-spec-alignment-review/quickstart.md

## Phase 4: Polish

- [X] T009 Write failing tests for the example, version 0.4.0 and the documents in tests/test_alignment_wording.py and tests/test_manifests.py
- [X] T010 [P] Add examples/runs/spec-alignment/ from the T008 run, and examples/stories/10-tests-weaker-than-the-spec.md
- [X] T011 [P] Update README.md, CHANGELOG.md, examples/runs/README.md and docs/evaluation.md
- [X] T012 Set version 0.4.0 in extension.yml and preset.yml
- [X] T013 Run the unit suite, Ruff and markdownlint, and re-read the Constitution Check against what was built in specs/004-spec-alignment-review/plan.md

## Dependencies

T001, T002, T003, then T004 to T007, T008, T009, then T010 to T012, then T013. T010 and
T011 are parallel.

## Implementation strategy

User Story 2 and then User Story 1 give a usable review; there is no smaller release.
