# TDD Evidence: 001-word-count

<!-- Written by tdd_check.py. Do not edit by hand: use the script's subcommands. -->

## Summary

_Generated from the tables below on 2027-01-01T11:09:52Z._

| Obligation | Requirements | Status | Tests | Latest result |
|------------|--------------|--------|-------|---------------|
| VO-001 | FR-001, US1-AS1, SC-001 | verified | - | pass (#3) |
| VO-002 | FR-001, US1-AS2 | verified | - | pass (#3) |
| VO-003 | FR-002, US1-AS3 | verified | - | pass (#3) |

| Behaviour item | Scenario | Obligations | Status | Tests |
|----------------|----------|-------------|--------|-------|
| BI-001 | US1-AS1 | VO-001 | verified | - |
| BI-002 | US1-AS2 | VO-002 | verified | - |
| BI-003 | US1-AS3 | VO-003 | verified | - |

**Not verified**: none.

**Open decisions**: none. **Exceptions**: none. **Expectation changes**: none.

**Item changes**: none.

**Pre-existing failures**: #1 suite: no tests existed before this feature.

## Baseline

| Seq | Command | Result | Pre-existing failures |
|-----|---------|--------|-----------------------|
| 1 | suite | fail | no tests existed before this feature |

## Test execution records

| Seq | Time | Task | Obligations | Phase | Command | Selector | Result | Valid | Classification | Files | Fingerprint | Note | Check |
|-----|------|------|-------------|-------|---------|----------|--------|-------|----------------|-------|-------------|------|-------|
| 1 | 2027-01-01T11:09:31Z | - | - | baseline | suite | - | fail | yes | unclassified | - | - | no tests existed before this feature | 184804 |
| 2 | 2027-01-01T11:09:32Z | T001 | VO-001, VO-002, VO-003 | red | suite | - | fail | yes | assertion | tests/test_wordcount.py | f16cd8 | expected: AssertionError | 12a2a8 |
| 3 | 2027-01-01T11:09:32Z | T002 | VO-001, VO-002, VO-003 | green | suite | - | pass | yes | - | tests/test_wordcount.py | f16cd8 | - | 05f826 |
| 4 | 2027-01-01T11:09:32Z | - | - | checkpoint | suite | - | pass | yes | - | - | - | - | c30255 |
| 5 | 2027-01-01T11:09:52Z | - | - | checkpoint | suite | - | pass | yes | - | - | - | - | 12742e |

## Exceptions

| ID | Time | Task | Obligations | Kind | Rationale | Alternative verification | Needs approval | Approved by |
|----|------|------|-------------|------|-----------|--------------------------|----------------|-------------|

## Expectation changes

| ID | Time | Task | Files | Requirements | Justification | Alters behaviour | Approved by | New fingerprint |
|----|------|------|-------|--------------|---------------|------------------|-------------|-----------------|

## Decisions

| ID | Opened | Question | Tasks | Status | Answer | Decided by | Resolved |
|----|--------|----------|-------|--------|--------|------------|----------|

## Behaviour items at baseline

| Item | Verified by | Fingerprint | Seq |
|------|-------------|-------------|-----|
| BI-001 | VO-001 | 86c5c3 | 1 |
| BI-002 | VO-002 | 8dc3e1 | 1 |
| BI-003 | VO-003 | 558936 | 1 |

## Behaviour item changes

| ID | Time | Item | Requirements | Justification | Alters behaviour | Approved by | New fingerprint |
|----|------|------|--------------|---------------|------------------|-------------|-----------------|
