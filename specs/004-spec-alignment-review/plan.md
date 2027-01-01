# Implementation Plan: Spec Alignment Review

**Branch**: `004-spec-alignment-review` | **Date**: 2027-01-01 | **Spec**: [spec.md](./spec.md)

## Summary

The implement wrapper gains a last step: when every task is complete, a fresh agent reviews
the tests against the specification and writes `tests/spec-alignment.md`. The agent is
given the feature directory and one instructions file, `templates/spec-alignment-review.md`.
A new `alignment` subcommand of the check script lists the items that need a verdict and
checks the finished report. The judgement is the model's; the completeness check is not.

## Technical Context

**Language/Version**: Python 3.9 or later for the check script; Markdown; YAML manifests

**Primary Dependencies**: Python standard library only. No new Spec Kit mechanism

**Storage**: one Markdown report per feature, `tests/spec-alignment.md`, overwritten each run

**Testing**: `unittest`, Ruff, markdownlint; installation by the `specify` CLI in a throwaway
project; one agent-driven run of the word counter of SC-001 with `claude -p`

**Target Platform**: as 001 to 003

**Project Type**: changes to one preset and one extension

**Performance Goals**: `alignment` finishes in under 2 seconds

**Constraints**: every existing subcommand's output and exit code unchanged; process rules
and instructions name no coding agent

**Scale/Scope**: about 150 lines in `tdd_check.py`, one new template, edits to the implement
wrapper, the process rules and the documents

## Constitution Check

| Principle | Result |
|-----------|--------|
| I. Integrate, Don't Add | Inside the implement stage, no command. Two departures below |
| II. Developers Stay Accountable | Verdicts are shown, nothing is fixed without asking |
| III. Deterministic Checks, Agent Judgement | Completeness is a script check; what a test asserts is judgement. A failed report check blocks the work it guards, which is presenting the review as complete, and not the feature (FR-008) |
| IV. Test-First | Script by failing tests first. Wrapper, rules and instructions by wording tests first, as approved for 001 to 003 |
| V. Verify Against Current Spec Kit | No new mechanism: the `templates` entry and wrap strategy already in use, confirmed by an installation run |
| VI. Compatible and Removable | Nothing existing changes behaviour; removal leaves a readable report |

## Architecture

**Feature architecture**: [architecture.md](./architecture.md). No project-level view
exists, so context, containers and ERD have nothing to update.

## Project Structure

```text
specs/004-spec-alignment-review/  spec, plan, research, data-model, quickstart,
                                  architecture, contracts/, tasks
scripts/python/tdd_check.py       alignment subcommand
templates/spec-alignment-review.md  new: the reviewer's instructions and report format
templates/tdd-process-rules.md    new section
preset/commands/speckit.implement.md  new step and report bullet
tests/test_alignment.py           new
examples/runs/spec-alignment/     new: the word counter, with the report of a real run
examples/stories/10-tests-weaker-than-the-spec.md  new
```

**Structure Decision**: the layout of 001 to 003, unchanged.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|--------------------------------------|
| A new subcommand of the check script, `alignment` (Principle I) | The developer asked for a deterministic check in `tdd_check.py` | Adding it to `gate` or `compliance` would let a judgement block completion |
| A new document, `tests/spec-alignment.md` (Principle I) | The developer asked for the full report to be saved | The evidence document is written only by the script from real runs; a model's opinion does not belong in it |

Both were asked for by name in the feature request of 2027-01-01 (Lee Sinclair).

## As built (T013)

Re-read against what was built on 2027-01-01.

- **Principle I.** The one subcommand and the one document recorded above. No command.
- **Principle III.** As planned. The retry after a failing report was not exercised.
- **Principle IV.** Script, wording and example tests each have a failing commit before the
  change. Two existing assertions changed, both inventory facts the request changes: the
  extension's file count (4 to 5) and the manifest version (0.3.0 to 0.4.0).
- **Principle VI.** Existing subcommands are unchanged; the suite passes, compatibility
  tests included.
- **Not done.** The `after_specify` comprehension checkpoint was not run: it is a quiz for
  the developer and this work ran without one. `ruff format` was applied to the script only.
- **Pull request review.** Seven findings fixed with failing tests first: six in this
  feature and the run count in `docs/evaluation.md`, which predates it.
