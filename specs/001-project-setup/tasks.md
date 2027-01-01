---

description: "Task list for the project setup before the first application code"
---

# Tasks: Project setup before the first application code

**Input**: Design documents from `/specs/001-project-setup/`

**Prerequisites**: [plan.md](plan.md), [spec.md](spec.md), [research.md](research.md), [data-model.md](data-model.md), [contracts/verify-command.md](contracts/verify-command.md), [quickstart.md](quickstart.md)

**Tests**: The command (User Story 1) and the build settings (User Story 2) have tests, written first and seen to fail. Everything else is a document, a configuration file, a workflow or a setting, and gets a check with its expected result.

**Organization**: One phase for each user story. Setup with Foundational, each user story, and Polish each end with the tasks Verify, Review and Commit before the next one starts.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: can run in parallel (different files, no dependency on an open task)
- **[Story]**: the user story that the task belongs to
- "Part A" to "Part D" are the parts of [quickstart.md](quickstart.md)

## Path Conventions

- **The command and its tests**: `tools/`
- **Shared build files**: the root of the repository
- **Files for GitHub**: `.github/`
- `src/`, `tests/`, a solution and a project are not created (FR-013, no project in this feature)

---

## Phase 1: Setup

**Purpose**: Later reviews read `git diff HEAD`, so the documents of this feature are committed before the work starts

- [x] T001 Verify, review and commit what is already written, and do not push. Verify with the two checks of T004; both pass. The `phase-reviewer` agent reviews `.specify/templates/overrides/tasks-template.md` and the files in `specs/001-project-setup/` once; mark each finding confirmed or refuted with file and line, fix the confirmed ones, and verify again. Then make two commits, each with `good-commit:guard`: first the templates, then the files in `specs/001-project-setup/`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: The SDK version and the test runner, which the tests of User Stories 1 and 2 both need

- [x] T002 Add `global.json` with the values in [research.md](research.md), section 6
- [x] T003 Check `global.json`: run `dotnet --version` at the root; expected: 11.0.101 or a newer 11.0 SDK
- [x] T004 Verify: the command does not exist yet, so run the hook tests with the line in `AGENTS.md`, and the licence check with `uvx --from "reuse[charset-normalizer]==6.3.0" reuse lint`; both pass
- [x] T005 Review: the `phase-reviewer` agent reviews the diff of this phase once; mark each finding confirmed or refuted with file and line, fix the confirmed ones, and verify again
- [x] T006 Commit: stage `global.json` and `specs/001-project-setup/tasks.md` by explicit path and write the message with `good-commit:guard`; do not push

**Checkpoint**: The user stories can start

---

## Phase 3: User Story 1 - One command says whether a change is good (Priority: P1) MVP

**Goal**: `uv run tools/verify.py` runs the ten checks and reports each as passed, failed or not run

**Independent Test**: Break one checked thing at a time in a copy of the repository. The command fails, names the check, and passes again when the change is undone

### Preparation for User Story 1

- [x] T007 [US1] Create `tools/verify.py` with only its header: Python from [research.md](research.md), section 3, and the five tools with the exact versions in New Dependencies in [plan.md](plan.md), the REUSE tool with `charset-normalizer`. Write `tools/verify.py.lock` with `uv lock --script tools/verify.py`. Add a second table to `THIRD-PARTY-NOTICES.md` for what we only run, with a row for each of the five tools

### Tests for User Story 1

> **Write these tests first and see them fail before the implementation.** They need no network ([research.md](research.md), section 8). Each case builds a small repository in a temporary folder whose path has a space and an accent, with the clean Git environment that `.githooks/test_leak_scan.py` uses.

- [x] T008 [US1] Test the report in `tools/test_verify.py`, against [contracts/verify-command.md](contracts/verify-command.md): all ten names in order, the last line with three counts, exit code 0 when checks are only passed or not run, exit code 1 when one failed. A check that raises an error counts as failed, with the error as its detail, and the others still run. Japanese text in a detail does not stop the output on a console that cannot show it. The command checks its own clone when it is started from another folder, and its own working tree when it is in a Git worktree
- [x] T009 [US1] Test checks 1 to 3 (format, release build, tests) in `tools/test_verify.py`: "not run" with a reason when there is neither a solution nor a project; failed when there is a project but no solution, in `src/` and at the root; a new file counts before it is added to Git, an ignored one does not; a format mistake, a compile error and a solution without a test project each fail their check; a code warning in a library that sets only `MSBuildTreatWarningsAsErrors` fails check 2 twice in a row, which shows that the build starts from scratch; a missing `dotnet` is failed, not "not run"; a correct library passes checks 1 and 2. The repository gets a copy of `global.json`
- [x] T010 [US1] Test checks 4 to 6 (licences, script quality, script tests) in `tools/test_verify.py`: a file without licence information fails; a script with a format, a lint and a type mistake fails, and the detail shows all three; a failing script test fails; a mistake and a failing test are found in `.githooks` and in `tools`, and a mistake in `.specify/scripts` is not; a correct repository passes each
- [x] T011 [US1] Test checks 7 to 10 (Git hooks, MCP servers, SpecKit skills, copied skills) in `tools/test_verify.py`: `core.hooksPath` not set, or set to another folder, fails; a full path, a relative path and a Git worktree pass; a missing server, a different address, an unlisted `speckit-*` folder, a missing copied file and a changed copied file each fail, and the detail says how to correct it. The repository has no `.git/info/leak-denylist`, and no check changes because of it
- [x] T012 [US1] Run `uvx --with-requirements tools/verify.py pytest -n auto tools` for `tools/test_verify.py`; expected: each test fails because the code for it does not exist yet, not because of a mistake in the test

### Implementation for User Story 1

- [x] T013 [US1] Add the result of a check, the report and the exit code in `tools/verify.py`. The fields follow [data-model.md](data-model.md): `Check.name`, `Check.result` and `Check.detail`. Read the output of other programs as UTF-8
- [x] T014 [US1] Add checks 1 to 3 in `tools/verify.py`, with the rule for "not run" in [research.md](research.md), section 4, and the three commands in section 5, one after the other. "Not run" is possible only here (`Check.result` in [data-model.md](data-model.md))
- [x] T015 [US1] Add checks 4 to 6 in `tools/verify.py`. Each tool starts as a separate program with the script's own interpreter ([research.md](research.md), section 1). Checks 5 and 6 cover `.githooks` and `tools`, not SpecKit's scripts
- [x] T016 [US1] Add checks 7 to 10 in `tools/verify.py`, with the hook rule in [research.md](research.md), section 7, and the files named in [data-model.md](data-model.md). Never open `.git/info/leak-denylist`
- [x] T017 [P] [US1] Write the skill `.agents/skills/build-and-test/SKILL.md` and its pass-through `.claude/skills/build-and-test/SKILL.md`, in the form of `spec-fact-check`: the command, how to read its report, how to run a single script test, and how to run a single test of the application once there is one. Check the options for a single xUnit v3 test in the official documentation
- [x] T018 [P] [US1] Change Commands in `AGENTS.md`: the command replaces the sentence that there is none, and the separate line for the hook tests goes

### Checks for User Story 1

- [x] T019 [US1] Check `tools/verify.py`: part A, step 1; expected: as written there (SC-004, time of the command). Do not write the measured time down
- [x] T020 [US1] Check `tools/test_verify.py`: part A, step 2; expected: all pass, and each of the ten checks has at least one test with a deliberate mistake
- [x] T021 [US1] Check `tools/verify.py.lock`: run `uv lock --script tools/verify.py --check`; expected: exit code 0
- [x] T022 [US1] Check the Git hooks: part A, step 3; expected: only `Git hooks` fails, and the line in the report turns the hooks on again
- [x] T023 [US1] Check `AGENTS.md` and the skill `build-and-test`: part A, step 4, in a new session of Claude Code and of Antigravity; expected: both name the command. Ask the owner for a session that cannot be started from here
- [x] T024 [US1] Verify: run `uv run tools/verify.py`; no check fails
- [x] T025 [US1] Review: the `phase-reviewer` agent reviews the diff of this phase once; mark each finding confirmed or refuted with file and line, fix the confirmed ones, and verify again
- [x] T026 [US1] Commit: stage the files of this phase and `specs/001-project-setup/tasks.md` by explicit path and write the message with `good-commit:guard`; do not push

**Checkpoint**: Every later phase is verified with this command. Two parts of acceptance scenario 3, a compiler warning and a failing test, need the shared build files and packages. T035 and T037 prove them

---

## Phase 4: User Story 2 - The first feature starts on proven build settings (Priority: P2)

**Goal**: The SDK, the target framework, the strictness of the build, the package source and the package versions each come from one shared file

**Independent Test**: A temporary solution outside the repository, with a library, a view and a test project, uses the shared files as they are. It is built, broken and tested, and not committed

### Tests for User Story 2

> **Write these tests first and see them fail before the implementation.**

- [x] T027 [US2] Test the shared build files in `tools/test_build_settings.py`. Each case copies them next to a small library that has no package and sets no target framework itself. An unused variable fails two runs of `dotnet build -c Release` in a row and is named, while `dotnet build` passes and shows it. A version in the project file fails with NU1008. With a second `nuget.config` in the folder above that adds another source, `dotnet nuget list source` shows only nuget.org
- [x] T028 [US2] Run `uvx --with-requirements tools/verify.py pytest -n auto tools/test_build_settings.py`; expected: each test fails because a shared file is missing

### Implementation for User Story 2

- [x] T029 [P] [US2] Add `nuget.config` with the content in [research.md](research.md), section 6
- [x] T030 [P] [US2] Add `Directory.Build.props` with the content in [research.md](research.md), section 6, with both properties for warnings and only in Release
- [x] T031 [P] [US2] Add `Directory.Packages.props` with only `ManagePackageVersionsCentrally`, and no package (FR-013, no package before a project uses it)

### Checks for User Story 2

- [x] T032 [US2] Run `uvx --with-requirements tools/verify.py pytest -n auto tools/test_build_settings.py`; expected: all pass
- [x] T033 [US2] Make the temporary clone of part B outside the repository. Copy the files of this phase into it, because they are not committed yet. Set `AVALONIA_TELEMETRY_OPTOUT=1` before the first build, and call `get_avalonia_expert_rules` before writing the view
- [x] T034 [US2] Check `global.json`, `Directory.Build.props` and `Directory.Packages.props` in the temporary clone: run the command; expected: `10 passed, 0 failed, 0 not run`, with only package versions added to the shared files
- [x] T035 [US2] Check warnings in the temporary clone: the three rows of part B about the unused variable and the obsolete property; expected: `release build` fails each time and names the warning, and the debug build passes and shows it
- [x] T036 [US2] Check packages in the temporary clone: the rows of part B about a version in a project file, a security notice and `dotnet nuget list source`; expected: NU1008, NU1903, and only nuget.org
- [x] T037 [US2] Check the tests in the temporary clone: make one test fail, then undo it and remove both tests, and run the command each time; expected: `tests` fails both times. The failing test is not in the table of part B, so add a row for it in [quickstart.md](quickstart.md)
- [x] T038 [US2] Delete the temporary clone. Compare the results with [research.md](research.md), sections 6 and 11, and correct what differs; expected: these sections name everything that the temporary solution could not prove (FR-014, settings tried before use)
- [x] T039 [US2] Verify: part A, step 1, again, because this phase added builds to `script tests`; expected: as written there (SC-004, time of the command)
- [x] T040 [US2] Review: the `phase-reviewer` agent reviews the diff of this phase once; mark each finding confirmed or refuted with file and line, fix the confirmed ones, and verify again
- [x] T041 [US2] Commit: stage the files of this phase and `specs/001-project-setup/tasks.md` by explicit path and write the message with `good-commit:guard`; do not push

**Checkpoint**: The first feature can add its projects without changing a shared setting

---

## Phase 5: User Story 3 - A new clone is set up from the guide alone (Priority: P3)

**Goal**: Someone who follows only `CONTRIBUTING.md` ends with a passing command and working leak checks, or knows how to report something

**Independent Test**: Follow only `CONTRIBUTING.md` in a new clone, in a folder outside the existing one

### Implementation for User Story 3

- [x] T042 [US3] Try the plugin commands for `CONTRIBUTING.md`, for the seven plugins in `.claude/settings.json`: `claude plugin install` for Claude Code, and `agy plugin validate` for Antigravity, which installs nothing. Then try `agy plugin install` with one plugin, and uninstall it again. Ask the owner before anything is installed. The guide gets the form that worked, for each plugin that `validate` accepts. If no form was tried or none worked, leave the Antigravity commands out and report FR-015 (content of the guide) as open
- [x] T043 [US3] Write `CONTRIBUTING.md` with `good-readme:guard`, with everything that FR-015 (content of the guide) and FR-016 (issues yes, pull requests not yet) name. The line that enables the hooks is the one in `AGENTS.md`. The private list may be empty but has to exist
- [x] T044 [US3] Write `.github/PULL_REQUEST_TEMPLATE.md`, which asks for what `CONTRIBUTING.md` requires and nothing else. Add no issue forms and no code owners file

### Checks for User Story 3

- [x] T045 [US3] Check `CONTRIBUTING.md` in a new clone: part C, step 1. Copy the two new files into the clone, because they are not committed yet. Use a fresh agent that gets only the guide; plugins that the computer already has count as installed. It sets the switch for usage data only for its session, and asks the owner before anything else on the computer changes; expected: the command passes, in less than 15 minutes without downloads (SC-005, time for a new clone)
- [x] T046 [US3] Check the leak check in that clone: part C, step 2; expected: the commit is blocked with an explanation. Delete the clone
- [x] T047 [US3] Check `CONTRIBUTING.md` and `.github/PULL_REQUEST_TEMPLATE.md` by reading: part C, steps 3 to 5; expected: as written there
- [x] T048 [US3] Verify: run `uv run tools/verify.py`; no check fails
- [x] T049 [US3] Review: the `phase-reviewer` agent reviews the diff of this phase once; mark each finding confirmed or refuted with file and line, fix the confirmed ones, and verify again
- [x] T050 [US3] Commit: stage the files of this phase and `specs/001-project-setup/tasks.md` by explicit path and write the message with `good-commit:guard`; do not push

**Checkpoint**: Another computer can be set up from the guide

---

## Phase 6: User Story 4 - Every pull request gets the same checks (Priority: P4)

**Goal**: A pull request shows on each platform whether the command passes, and updates arrive as pull requests

**Independent Test**: Before the push, the lockfile check on a local computer. After the owner's push, a pull request with one deliberate mistake

### Implementation for User Story 4

- [x] T051 [US4] Ask the owner whether the extension for `.github/workflows/actions.lock` may be installed, because it changes the computer and not the repository. Then run `gh extension install github/gh-actions-lock --pin v0.5.1`
- [x] T052 [US4] Write `.github/workflows/ci.yml` as in "The workflow" in [plan.md](plan.md), with the runner labels, the versions of the actions and the installation of uv in [research.md](research.md), section 9. The hooks are enabled with the line from `CONTRIBUTING.md`
- [x] T053 [P] [US4] Write `.github/dependabot.yml` with the content in [research.md](research.md), section 10
- [x] T054 [P] [US4] Add a row for each of the three actions in New Dependencies in [plan.md](plan.md) to the second table in `THIRD-PARTY-NOTICES.md`
- [x] T055 [US4] Write `.github/workflows/actions.lock` with `gh actions-lock` (depends on T051 and T052). Read what it changed in `ci.yml`, and do not edit the lockfile by hand

### Checks for User Story 4

- [x] T056 [US4] Check `.github/workflows/actions.lock`: the lockfile step of part D before the push; expected: `gh actions-lock --verify` ends with exit code 0, and with exit code 1 after the version of one action in `ci.yml` was changed. Undo the change
- [x] T057 [US4] Check `.github/workflows/ci.yml` by reading it against FR-019 to FR-021 (platforms, hooks and usage data, actions and access); expected: no filter on paths, three platforms for pull requests and macOS for `main`, `contents: read` and nothing more, only actions by GitHub, no `pull_request_target`, and no secret
- [x] T058 [US4] Check `.github/dependabot.yml` against [record 5](../../docs/adr/0005-xunit-v3.md) and the options reference; expected: three kinds of updates, weekly, each in one group, titles in the form that `AGENTS.md` asks for, and no major update of `xunit.v3*`
- [x] T059 [US4] Verify: run `uv run tools/verify.py`; no check fails
- [x] T060 [US4] Review: the `phase-reviewer` agent reviews the diff of this phase once; mark each finding confirmed or refuted with file and line, fix the confirmed ones, and verify again
- [x] T061 [US4] Commit: stage the files of this phase and `specs/001-project-setup/tasks.md` by explicit path and write the message with `good-commit:guard`; do not push

**Checkpoint**: The workflow is ready. Whether it works on GitHub stays open until the push

---

## Phase 7: User Story 5 - The public repository is safe to open (Priority: P5)

**Goal**: A vulnerability can be reported privately, and the settings on GitHub match the document before the first push

**Independent Test**: Read the settings from GitHub and compare them with "Settings" in `docs/project-setup.md`. The direct push and the private report can be tried only after the owner's push

### Implementation for User Story 5

- [x] T062 [US5] Write `SECURITY.md` with `good-readme:guard`: GitHub's private vulnerability reporting as the way to report, no released version yet, and an answer as soon as the owner can give one, without a fixed time (FR-023, content of the policy)

### Checks for User Story 5

- [x] T063 [US5] Check `SECURITY.md`: the last step of part D before the push; expected: as written there
- [x] T064 [US5] Add the setting that is on but missing from "Settings" in `docs/project-setup.md`, with `good-readme:guard`: under "Before the first push", only collaborators can open pull requests (`pull_request_creation_policy` is `collaborators_only`). Then check all settings for "before the first push" against the document, only by reading with `gh api`: `repos/{owner}/{repo}`, and below it `actions/permissions`, `actions/permissions/selected-actions`, `actions/permissions/workflow`, `actions/permissions/fork-pr-contributor-approval`, `private-vulnerability-reporting`, `vulnerability-alerts` and `automated-security-fixes`; expected: no difference. Report a difference to the owner and change nothing (FR-025, only the owner changes settings)
- [x] T065 [US5] Verify: run `uv run tools/verify.py`; no check fails
- [x] T066 [US5] Review: the `phase-reviewer` agent reviews the diff of this phase once; mark each finding confirmed or refuted with file and line, fix the confirmed ones, and verify again
- [x] T067 [US5] Commit: stage `SECURITY.md`, `docs/project-setup.md` and `specs/001-project-setup/tasks.md` by explicit path and write the message with `good-commit:guard`; do not push

**Checkpoint**: Nothing in the repository or its settings stands in the way of the first push

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: The documents describe what exists now

- [x] T068 [P] Correct `docs/project-setup.md` with `good-readme:guard`: every row of the table of conflicts at the end of [spec.md](spec.md), and the points for this file under "The documents" in [plan.md](plan.md). Steps 1, 4 and 5 stay in "Order of work"
- [x] T069 [P] Link `CONTRIBUTING.md` and `SECURITY.md` in `README.md`, with `good-readme:guard`
- [x] T070 Check `docs/project-setup.md`, `AGENTS.md` and `README.md`: part C, step 6; expected: none of the ten conflicts is left (SC-009, no conflict left)
- [x] T071 Check `THIRD-PARTY-NOTICES.md`: part C, step 7; expected: every entry in New Dependencies has its row
- [x] T072 Run parts A to C of [quickstart.md](quickstart.md) once more on the finished state, in new temporary clones, and delete these. Copy the files of this phase into each clone, because they are not committed yet, and enable the Git hooks before part A; expected: as written there
- [x] T073 Verify: run `uv run tools/verify.py`; no check fails
- [x] T074 Review: the `phase-reviewer` agent reviews the diff of this phase once; mark each finding confirmed or refuted with file and line, fix the confirmed ones, and verify again
- [x] T075 Commit: stage the files of this phase and `specs/001-project-setup/tasks.md` by explicit path and write the message with `good-commit:guard`; do not push

---

## Open after the last phase

These parts can be tried only after the owner has pushed. They have no task here, because agents do not push and do not change settings. The last column says what happened on 2027-01-01. The steps are in part D, "From the push on", and [research.md](research.md), section 11, has the details.

| What | Requirement | Who | Part D | Result |
|---|---|---|---|---|
| Push `main`, then this branch, and open the first pull request: four results | FR-019, FR-020, FR-021, SC-003, SC-007 | Owner | Step 1 | Done, all four passed |
| Add the rule for `main`, and see a direct push refused | FR-024 | Owner | Step 2 | Done, refused |
| A deliberate mistake fails on all three platforms | User Story 4, scenario 2 | Agent prepares the commits, owner pushes | Step 3 | Done in a pull request of its own, closed without merging |
| The command runs on macOS after the merge | FR-019, SC-003 | Owner merges, agent reads the run | Step 4 | Done, passed |
| A new pull request opens with the template | User Story 3, scenario 5 | Owner | Step 4 | Done, the third pull request opened with it |
| A visitor can open a private report | User Story 5, scenario 1 | Owner | Step 5 | Done, the page offers it to visitors. No report was sent |
| Turn on code scanning, and see the first scan end without an error | SC-008 | Owner | Step 2 | Done, no alerts |
| Compare the settings for "after the first push" with the document | SC-008 | Agent reads, owner applies | Step 2 | Done, no difference |
| The weekly updates run without an error | FR-022 | Agent reads the log | Step 6 | No error in the first runs. Open: a pull request for a newer version |

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: no dependencies
- **Foundational (Phase 2)**: after Setup; blocks all user stories
- **User Story 1**: after Foundational
- **User Story 2**: after User Story 1, because the command checks the temporary solution
- **User Story 3**: after User Story 1, because the guide ends with the command. After User Story 2, because the guide is tried on the finished build files
- **User Story 4**: after User Story 1, which it runs, and User Story 3, whose line enables the hooks
- **User Story 5**: after User Story 1, because T065 runs the command. T064 can be done at any time before the push
- **Polish (Phase 8)**: after all user stories

The stories run one after the other in this order, so that each phase can be verified, reviewed and committed alone.

### Within Each User Story

- Tests are written and fail before the implementation. Checks of documents, configuration files, workflows and settings come after it
- Verify, then Review, then Commit, before the next story

### Parallel Opportunities

Most tasks of User Story 1 change `tools/verify.py` or `tools/test_verify.py` and run one after the other. These can run in parallel:

```bash
# User Story 1, also while T013 to T016 are in progress:
Task: "T017 Write the skill build-and-test"
Task: "T018 Change Commands in AGENTS.md"

# User Story 2:
Task: "T029 Add nuget.config"
Task: "T030 Add Directory.Build.props"
Task: "T031 Add Directory.Packages.props"

# User Story 4, also while T052 is in progress:
Task: "T053 Write .github/dependabot.yml"
Task: "T054 Add the actions to THIRD-PARTY-NOTICES.md"

# Polish:
Task: "T068 Correct docs/project-setup.md"
Task: "T069 Link the two guides in README.md"
```

User Stories 3 and 5 have no parallel tasks.

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Phases 1 and 2: the documents and `global.json` are committed
2. Phase 3: the command works
3. **STOP and VALIDATE**: part A of the quickstart

The command is useful from then on, also if the other stories wait.

### Incremental Delivery

Each phase is verified, reviewed and committed, and works without the later ones. After Phase 8 the two mandatory reviews in `.specify/extensions.yml` read the whole change. The agent verifies the confirmed fixes and asks the owner before it commits them. Then the owner pushes and goes through "Open after the last phase".

---

## Notes

- One commit for each phase, made by its Commit task. T001 is the exception: it verifies, reviews and commits the documents that exist before the work starts
- A Commit task ticks its own box before it stages `tasks.md`
- Three tasks wait for the owner: T023 if a session cannot be started, T042 before a plugin is installed, and T051 before the extension is installed
- Measured times, local paths and names of computers do not go into a file or a commit message
