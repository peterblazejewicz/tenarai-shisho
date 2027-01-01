---

description: "Task list template for feature implementation"
---

# Tasks: [FEATURE NAME]

**Input**: Design documents from `/specs/[###-feature-name]/`

**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are MANDATORY for source code, views, and results or metrics that can be counted, also when the specification does not ask for them or the `speckit-tasks` skill calls them optional. They are written first and fail before the implementation. Documents, configuration files, workflows and settings on GitHub get a check instead: one task for each check that the plan names, with its expected result.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story. Setup with Foundational, each user story, and Polish are the phases that stand alone: each ends with the tasks Verify, Review and Commit before the next one starts.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Domain**: `src/TenaraiShisho.Core/`, tests in `tests/TenaraiShisho.Core.Tests/`
- **Views and view models**: `src/TenaraiShisho.App/`, tests in `tests/TenaraiShisho.App.Tests/`
- **Desktop entry point**: `src/TenaraiShisho.Desktop/`
- **Tooling**: `tools/`

<!--
  ============================================================================
  IMPORTANT: The tasks below are SAMPLE TASKS for illustration purposes only.

  The /speckit-tasks command MUST replace these with actual tasks based on:
  - User stories from spec.md (with their priorities P1, P2, P3...)
  - Feature requirements from plan.md
  - Entities from data-model.md
  - Endpoints from contracts/

  Tasks MUST be organized by user story so each story can be:
  - Implemented independently
  - Tested independently
  - Delivered as an MVP increment

  When a story delivers nothing that needs tests, replace its section "Tests for User Story N" with
  "Checks for User Story N", placed after the implementation. Its tasks have this form:
  - [ ] TXXX [USN] Check [file or setting]: [what to do]; expected: [result]
  A story that delivers both has both sections.

  Keep the tasks Verify, Review and Commit at the end of each phase, with real task IDs.

  DO NOT keep these sample tasks in the generated tasks.md file.
  ============================================================================
-->

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create the folders and projects named in plan.md
- [ ] T002 Add each new dependency from plan.md to `Directory.Packages.props`, and its licence to `THIRD-PARTY-NOTICES.md`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (only what more than one story needs):

- [ ] T003 [P] Test [shared behaviour] in tests/TenaraiShisho.Core.Tests/[Area]/[Type]Tests.cs
- [ ] T004 Add [shared type] in src/TenaraiShisho.Core/[Area]/[Type].cs
- [ ] TXXX Verify: run the checks named under Commands in `AGENTS.md`; all pass
- [ ] TXXX Review: the `phase-reviewer` agent reviews the diff of this phase once; mark each finding confirmed or refuted with file and line, fix the confirmed ones, and verify again
- [ ] TXXX Commit: stage the files of this phase by explicit path and write the message with `good-commit:guard`; do not push

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - [Title] (Priority: P1) MVP

**Goal**: [Brief description of what this story delivers]

**Independent Test**: [How to verify this story works on its own]

### Tests for User Story 1

> **Write these tests first and see them fail before the implementation**

- [ ] T005 [P] [US1] Test [behaviour] in tests/TenaraiShisho.Core.Tests/[Area]/[Type]Tests.cs
- [ ] T006 [P] [US1] Test [view or interaction] on the headless platform in tests/TenaraiShisho.App.Tests/[Area]/[View]Tests.cs

### Implementation for User Story 1

- [ ] T007 [P] [US1] Add [type] in src/TenaraiShisho.Core/[Area]/[Type].cs
- [ ] T008 [US1] Add [view model] in src/TenaraiShisho.App/[Area]/[Name]ViewModel.cs (depends on T007)
- [ ] T009 [US1] Add [view] in src/TenaraiShisho.App/[Area]/[Name]View.axaml (depends on T008)
- [ ] TXXX [US1] Verify: run the checks named under Commands in `AGENTS.md`; all pass
- [ ] TXXX [US1] Review: the `phase-reviewer` agent reviews the diff of this phase once; mark each finding confirmed or refuted with file and line, fix the confirmed ones, and verify again
- [ ] TXXX [US1] Commit: stage the files of this phase by explicit path and write the message with `good-commit:guard`; do not push

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - [Title] (Priority: P2)

**Goal**: [Brief description of what this story delivers]

**Independent Test**: [How to verify this story works on its own]

### Tests for User Story 2

> **Write these tests first and see them fail before the implementation**

- [ ] T010 [P] [US2] Test [behaviour] in tests/TenaraiShisho.Core.Tests/[Area]/[Type]Tests.cs
- [ ] T011 [P] [US2] Test [view or interaction] on the headless platform in tests/TenaraiShisho.App.Tests/[Area]/[View]Tests.cs

### Implementation for User Story 2

- [ ] T012 [P] [US2] Add [type] in src/TenaraiShisho.Core/[Area]/[Type].cs
- [ ] T013 [US2] Add [view model] in src/TenaraiShisho.App/[Area]/[Name]ViewModel.cs (depends on T012)
- [ ] T014 [US2] Add [view] in src/TenaraiShisho.App/[Area]/[Name]View.axaml (depends on T013)
- [ ] TXXX [US2] Verify: run the checks named under Commands in `AGENTS.md`; all pass
- [ ] TXXX [US2] Review: the `phase-reviewer` agent reviews the diff of this phase once; mark each finding confirmed or refuted with file and line, fix the confirmed ones, and verify again
- [ ] TXXX [US2] Commit: stage the files of this phase by explicit path and write the message with `good-commit:guard`; do not push

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

[Add more user story phases as needed, following the same pattern]

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] TXXX [P] Update `README.md` and the other documents that describe changed behaviour, with `good-readme:guard`
- [ ] TXXX Remove unused code and simplify without changing behaviour
- [ ] TXXX Run quickstart.md validation
- [ ] TXXX Verify: run the checks named under Commands in `AGENTS.md`; all pass
- [ ] TXXX Review: the `phase-reviewer` agent reviews the diff of this phase once; mark each finding confirmed or refuted with file and line, fix the confirmed ones, and verify again
- [ ] TXXX Commit: stage the files of this phase by explicit path and write the message with `good-commit:guard`; do not push

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion, and run one after the other in priority order (P1 → P2 → P3), so that each phase can be verified, reviewed and committed alone
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### Within Each User Story

- Tests MUST be written and FAIL before implementation. Checks of documents, configuration files, workflows and settings come after it
- Core before view models, view models before views
- Verify, then Review, then Commit, before moving to the next story

### Parallel Opportunities

- Tasks marked [P] in the same phase change different files and can run in parallel

---

## Parallel Example: User Story 1

```bash
# All tests of User Story 1:
Task: "Test [behaviour] in tests/TenaraiShisho.Core.Tests/[Area]/[Type]Tests.cs"
Task: "Test [view or interaction] in tests/TenaraiShisho.App.Tests/[Area]/[View]Tests.cs"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently

### Incremental Delivery

1. Setup + Foundational → verified, reviewed, committed
2. Each user story in priority order → verified, reviewed, committed, and usable without the later ones
3. Polish → verified, reviewed, committed

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- One commit per phase, made by its Commit task
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
