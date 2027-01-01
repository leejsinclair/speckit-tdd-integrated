# Architecture: Spec Alignment Review

**Feature**: `004-spec-alignment-review` | **Date**: 2027-01-01
**Feature docs**: [Spec](./spec.md) | [Plan](./plan.md) |
[Data model](./data-model.md) | [Contracts](./contracts/)

## Components

### Integrated TDD packages

```mermaid
C4Component
    title Component View for Integrated TDD - Spec Alignment Review

    Container_Boundary(pkg, "Integrated TDD packages") {
        Component(wrapper, "Implement wrapper", "Markdown", "Starts the review and reports it")
        Component(instructions, "Review instructions", "Markdown", "What the reviewer reads and writes")
        Component(check, "Alignment check", "Python", "Lists items and checks the report")
    }

    Container_Ext(agent, "Implementing agent", "Coding agent", "Runs the implement stage")
    Container_Ext(reviewer, "Reviewing agent", "Coding agent", "Judges tests against the specification")

    Rel(agent, wrapper, "Follows")
    Rel(agent, reviewer, "Starts with")
    Rel(reviewer, instructions, "Follows")
    Rel(reviewer, check, "Lists items with")
    Rel(agent, check, "Checks the report with")
```

| Component | Responsibility | Technology | Status | Source location |
|-----------|----------------|------------|--------|-----------------|
| Implement wrapper | Starts the review and reports it | Markdown | Changed | `preset/commands/speckit.implement.md` |
| Review instructions | What the reviewer reads and writes | Markdown | New | `templates/spec-alignment-review.md` |
| Alignment check | Lists items and checks the report | Python | New | `scripts/python/tdd_check.py` |

## Flows

### Flow 1: Review a completed feature (User Stories 1 to 3)

```mermaid
sequenceDiagram
    autonumber
    actor developer as Developer
    participant agent as Implementing agent
    participant reviewer as Reviewing agent
    participant check as Alignment check

    developer->>agent: /speckit-implement
    agent->>agent: All tasks complete, gate --all passes
    agent->>reviewer: Feature directory and instructions
    reviewer->>check: alignment --list
    reviewer->>reviewer: Outcomes from spec.md, then tests
    reviewer-->>agent: tests/spec-alignment.md
    agent->>check: alignment
    alt Report incomplete
        check-->>agent: Findings
        agent->>reviewer: Findings, once
    end
    agent-->>developer: Summary, table, and a question before any fix
```

**Covers**: FR-001 to FR-009

## Data

Not applicable: no database; the one document is described in [data-model.md](./data-model.md).

## Architecture Impact

No project-level view exists, so there is no difference to record.
