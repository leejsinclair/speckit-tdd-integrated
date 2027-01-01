# Feature Specification: Word Count

**Feature Branch**: `001-word-count`

**Created**: 2027-01-01

**Status**: Draft

**Input**: User description: "A command, python3 wordcount.py FILE, that prints how many words a file holds, and tells me which file it could not find."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Count the words in a file (Priority: P1)

A person runs the word counter on a file and reads the number of words.

**Why this priority**: It is the whole feature.

**Independent Test**: Run the counter on a small file, an empty file and a missing file.

**Acceptance Scenarios**:

1. **Given** a file holding "the quick brown fox", **When** the counter is run on it, **Then** it prints 4.
2. **Given** an empty file, **When** the counter is run on it, **Then** it prints 0.
3. **Given** a path with no file, **When** the counter is run on it, **Then** it names the path and exits with status 1.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The counter MUST print the number of words in the file it is given.
- **FR-002**: For a missing file the counter MUST name the path and exit with status 1.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A person reads the right count from the output for each file of the acceptance scenarios.
