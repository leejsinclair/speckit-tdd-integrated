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

2027-01-01, Spec Kit 1.5.1, Claude Code with `claude -p --model sonnet`, both packages
installed from `git archive` of the working branch into a new project.

- **Installation**: the composed implement command held "Spec alignment review" and the
  instructions were installed.
- **Acceptance (SC-001, SC-004)**: `/speckit-implement` with one task left. The agent started
  one fresh agent, giving it the feature directory, the instructions path and the repository
  root only. It wrote the outcomes before it opened a test. US1-AS1 and US1-AS3 Weakened,
  US1-AS2 Missing, `--help` under Added behaviour; SC-001, which the example also holds,
  Missing. The final report showed the summary and table and asked before any fix. The
  reviewer wrote only the report. `alignment` passed. The result is committed as
  `examples/runs/spec-alignment/`.
- **Inline fallback**: the same project with the agent tools disallowed. Same four verdicts,
  `Reviewer: inline, not independent`, and the final report said so.
- **Removal**: both packages removed; the section left the implement command and the report
  stayed in the feature directory.
- **Not exercised**: any agent other than Claude Code; a feature with Not testable items;
  the retry after a failing `alignment`.

After the review of pull request 3, same date and tools:

- **Earlier report**: `/speckit-implement` with an old report in place removed it and wrote a
  new one, which passed `alignment`. That run judged US1-AS1 Missing, against SC-001 of this
  feature, because the instructions did not tell Missing from Weakened.
- **After the clarification**: three runs of the reviewer alone, started directly with the
  instructions: US1-AS1 and US1-AS3 Weakened, US1-AS2 Missing and `--help` added, each time.
