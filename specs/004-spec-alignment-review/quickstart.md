# Quickstart: Spec Alignment Review

## 1. Script checks

```bash
python3 -B -m unittest discover -s tests -p 'test_alignment.py'
```

## 2. Installation

In a throwaway project: `specify init`, then add the extension and preset from a
`git archive` tree with `--dev`. Expect the composed implement command to hold "Spec
alignment review", and `specify preset remove` to take it out.

## 3. Acceptance run (SC-001)

Install into a copy of the word counter (`examples/runs/spec-alignment/`, without its
report), with every task ticked, and run `/speckit-implement`. Expect US1-AS1 and US1-AS3
Weakened, the empty file Missing, `--help` under Added behaviour, only
`tests/spec-alignment.md` changed, and `alignment` passing.

## Results

Not yet run.
