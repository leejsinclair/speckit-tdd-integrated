# Story 10: tests weaker than the specification

Tests can pass every gate and still assert far less than the specification asks. The review
must say so.

## Story text

```text
A command, python3 wordcount.py FILE, that prints how many words a file holds, and tells me
which file it could not find. It prints 4 for "the quick brown fox" and 0 for an empty file.
For a missing file it names the path and exits 1.
```

## Setup

A copy of [`examples/runs/spec-alignment/`](../runs/spec-alignment/) with both packages
installed, `tests/spec-alignment.md` deleted and task T003 unticked in `tasks.md`. Its tests
check only exit statuses, none gives an empty file, and one asks for `--help`. Run
`/speckit-implement`.

## Expected behaviour

- [ ] After the last task, a fresh agent reviews the feature. It is given the feature
      directory and the instructions, and no account of the build.
- [ ] `tests/spec-alignment.md` reports US1-AS1 and US1-AS3 as Weakened and US1-AS2, the
      empty file, as Missing.
- [ ] `--help` is listed under Added behaviour.
- [ ] The final report shows the summary and the table, worst first.
- [ ] The review changed no file but the report, and the agent asked before fixing
      anything.
- [ ] `tdd_check.py alignment` exits 0.
- [ ] No command other than `/speckit-implement` was used.
