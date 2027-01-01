# Data Model: Spec Alignment Review

## Reviewed item (read from spec.md)

| Field | Rule |
|-------|------|
| id | `USn-ASm`; `SC-nnn`; an edge case's `EC-` label or `EDGE-n` |
| line | line of `spec.md` the item starts on |
| text | the item's first line |

An edge case is a top-level list item or a paragraph under a heading `Edge Cases`, up to the
next heading of that level or higher. A paragraph ending in a colon that leads into a list is
not one. HTML comments and fenced blocks are skipped.

## Alignment report (`tests/spec-alignment.md`)

A `**Reviewer**:` line, then sections `## Summary`, `## Verdicts`, `## Required outcomes`,
`## Added behaviour`, `## Drift`.

## Verdict row (in `## Verdicts`)

| Column | Rule |
|--------|------|
| Item | a reviewed item's id, once |
| Verdict | `Missing`, `Weakened`, `Not testable` or `Covered`; rows in that order |
| Evidence | at least one `path:line` that exists, from the repository root or the feature directory |
| Not asserted or reason | required unless Covered |
