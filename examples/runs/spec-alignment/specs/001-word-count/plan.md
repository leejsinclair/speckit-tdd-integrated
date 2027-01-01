# Implementation Plan: Word Count

**Branch**: `001-word-count` | **Date**: 2027-01-01 | **Spec**: [spec.md](spec.md)

## Summary

A script, `wordcount.py`, that counts the whitespace-separated words of one file.

## Technical Context

**Language/Version**: Python 3, standard library only

## Verification Plan

### Verification commands

| ID | Command | Scope | Source |
|----|---------|-------|--------|
| suite | `python3 -B -m unittest discover -s tests` | broad | Makefile |

### Verification obligations

| ID | Requirements | Scenario | Expected outcome | Level | Origin |
|----|--------------|----------|------------------|-------|--------|
| VO-001 | FR-001, US1-AS1, SC-001 | A file of four words | 4 is printed | end-to-end | planned |
| VO-002 | FR-001, US1-AS2 | An empty file | 0 is printed | end-to-end | planned |
| VO-003 | FR-002, US1-AS3 | A path with no file | The path is named and the exit status is 1 | end-to-end | planned |

### Verification exemptions

| Requirement | Reason | Alternative verification |
|-------------|--------|--------------------------|

### Behaviour checklist

Behaviour items: [tests/behaviour-checklist.md](./tests/behaviour-checklist.md)
