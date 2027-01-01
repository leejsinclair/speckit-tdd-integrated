# Contract: `tdd_check.py alignment`

```text
tdd_check.py alignment [--list] [--feature-dir DIR] [--json]
```

Reads `spec.md` and `tests/spec-alignment.md`. Writes nothing.

## `--list`

Exit 0. First line `Items: <n>`, then one line per item in the order scenarios, edge cases,
success criteria: `<id> spec.md:<line>: <text>`. `--json` adds `items`, each with `id`,
`line` and `text`.

## Check

Exit 0: `alignment: passed`, then
`Counts: <n> Missing, <n> Weakened, <n> Not testable, <n> Covered`.
Exit 1: `alignment: failed, <n> findings`, then one `<rule> <subject>: <reason>` per line.
Exit 2: `spec.md` cannot be read, or no feature directory.

| Rule | Finding |
|------|---------|
| A0 | no report; no verdicts table; `spec.md` holds no item |
| A1 | an item with no verdict, or more than one |
| A2 | a row naming an item `spec.md` does not hold |
| A3 | a verdict that is not one of the four |
| A4 | no citation, or one that does not resolve |
| A5 | nothing said for a verdict other than Covered |
| A6 | rows not worst first |
| A7 | the `Reviewer` line is missing or not one of the two forms |
