# Research: Spec Alignment Review

## D1. Where the step runs

- **Decision**: a step of the implement wrapper, after `gate --all` and `status`.
- **Rationale**: every task is then complete and nothing has been reported yet.
- **Alternatives**: an `after_implement` hook needs a command (FR-001 forbids one) and runs
  after the final report.

## D2. Independence

- **Decision**: the rules say "start a fresh agent" and name no tool. The agent passes the
  feature directory and the instructions path only. The report's `Reviewer` line says
  `independent agent` or `inline, not independent`.
- **Alternatives**: naming Claude Code's tool would break the agent-neutral rules. A check
  that proves independence is not possible from files.

## D3. Item ids

- **Decision**: scenarios `USn-ASm` and criteria `SC-nnn` as the script already derives them.
  An edge case uses its `EC-` label, or `EDGE-n`, its position in the Edge Cases section.
- **Rationale**: the review must not edit the specification (FR-008).
- **Alternatives**: labelling edge cases during the review edits `spec.md`.

## D4. What the check can establish

- **Decision**: presence, form, citation resolution, order and the reviewer line.
- **Rationale**: these are objective. Whether a verdict is right is not.

## D5. An incomplete report

- **Decision**: the findings go back to a reviewer once. If the check still fails, the final
  report says the review is incomplete and quotes them. No task is held.
- **Alternatives**: the implementing agent filling the rows would be the author judging.
