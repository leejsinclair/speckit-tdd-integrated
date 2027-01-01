# Behaviour Checklist: Word Count

## US1-AS1

> **Given** a file holding "the quick brown fox", **When** the counter is run on it, **Then** it prints 4.

- **BI-001** Expresses: FR-001, US1-AS1, SC-001. Verified by: VO-001.
  - **Given** a file holding "the quick brown fox"
  - **When** the counter is run on it
  - **Then** it prints 4

## US1-AS2

> **Given** an empty file, **When** the counter is run on it, **Then** it prints 0.

- **BI-002** Expresses: FR-001, US1-AS2. Verified by: VO-002.
  - **Given** an empty file
  - **When** the counter is run on it
  - **Then** it prints 0

## US1-AS3

> **Given** a path with no file, **When** the counter is run on it, **Then** it names the path and exits with status 1.

- **BI-003** Expresses: FR-002, US1-AS3. Verified by: VO-003.
  - **Given** a path with no file
  - **When** the counter is run on it
  - **Then** it names the path
  - **And** it exits with status 1
