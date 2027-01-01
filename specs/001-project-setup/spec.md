# Feature Specification: Project setup before the first application code

**Feature Branch**: `feat/initial-setup`

**Created**: 2027-01-01

**Status**: Draft

**Affected Projects**: Tooling, Documentation

**Platforms**: Windows, macOS, Linux x64 and Linux arm64, for the checks. Nothing in this feature runs on a board.

**Input Methods**: N/A

**Input**: The owner asked for a review of [docs/project-setup.md](../../docs/project-setup.md), which describes what should be in place before application code is added. This specification covers the parts of its "Order of work" that are still open: step 1 (repository settings), step 4 (build files, verification command, contributor guide) and step 5 (GitHub files and security policy).

## User Scenarios & Testing *(mandatory)*

The users are the repository owner, the coding agents that work for the owner, people who report a problem or an idea, and people who find a vulnerability.

### User Story 1 - One command says whether a change is good (Priority: P1)

The owner or a coding agent changes something, runs one command in the clone, and reads for each check whether it passed, failed or was not run. Today each check has to be remembered and started by hand.

**Why this priority**: every later story uses this command, and so does every later feature, before each commit.

**Independent Test**: break one checked thing at a time in a copy of the repository. The command fails each time and names the check. It passes again when the change is undone.

**Acceptance Scenarios**:

1. **Given** a clone that is set up, and neither a solution nor a project in the repository, **When** the command runs, **Then** the format check, the build and the tests of the application are reported as "not run" with the reason, every other check passes, and the last lines count the passed, failed and not run checks.
2. **Given** one broken thing from the list in FR-002, **When** the command runs, **Then** that check fails and says what is wrong and where, the other checks still run, and the command as a whole fails.
3. **Given** a solution with a format mistake, a compiler warning or a failing test, **When** the command runs, **Then** the check for it fails.
4. **Given** a solution in which no test is found, **When** the command runs, **Then** the test check fails.
5. **Given** a clone without the private list, **When** the command runs, **Then** no check fails or changes because of it.
6. **Given** newer versions of the tools that the command downloads, **When** it runs on a computer that never ran it before, **Then** it uses the versions fixed in the repository.
7. **Given** a new session of a coding agent, **When** it has to verify a change, **Then** it finds the command in `AGENTS.md`, and a project skill explains the command and how to run a single test.

---

### User Story 2 - The first feature starts on proven build settings (Priority: P2)

Whoever builds the first feature adds projects and gets the SDK, the target framework, the strictness of the build and the package versions from shared files. These settings have already been tried with a temporary project, so the first feature does not have to debug them together with its own code.

**Why this priority**: mistakes in shared settings are cheapest to find while nothing depends on them.

**Independent Test**: outside the repository, create a temporary solution with a library, a view and a test project that uses copies of the shared files. Build it, break it and test it. It is not committed.

**Acceptance Scenarios**:

1. **Given** the temporary solution with a warning in code or in a view's markup, **When** it is built for release, **Then** the build fails and names the warning.
2. **Given** the same warning, **When** it is built for debugging, **Then** the build succeeds and shows the warning.
3. **Given** the temporary test project with one test of plain code and one test of a view, **When** the tests run without a screen, **Then** both are found and pass.
4. **Given** a temporary project that sets the version of a package itself, **When** it is built, **Then** the build fails.
5. **Given** a computer on which other package sources are configured, **When** the temporary solution gets its packages, **Then** it uses only the source that the repository names.

---

### User Story 3 - A new clone is set up from the guide alone (Priority: P3)

Someone clones the project on a computer where it has never been, follows the contributor guide, and ends with a passing command and working leak checks. Someone who only wants to report something reads in the same guide how to do that.

**Why this priority**: Git does not enable the hooks in a new clone, so a missed step means that nothing protects against a leak. The owner needs this on every further computer.

**Independent Test**: follow only `CONTRIBUTING.md` in a new clone, in a folder outside the existing one.

**Acceptance Scenarios**:

1. **Given** a new clone and a computer with the tools that the guide names as required, **When** the person follows the guide and nothing else, **Then** the command of User Story 1 passes.
2. **Given** that clone, **When** the person commits a file with a local path in it, **Then** the commit is blocked with an explanation.
3. **Given** a person with no private names to protect, **When** they reach the step about the private list, **Then** the guide says that the list may be empty but has to exist.
4. **Given** a person who wants to report a problem, suggest an idea or send a change, **When** they read the guide, **Then** they know that issues are welcome and that pull requests from other people are not accepted until there is a first version.
5. **Given** the owner or an agent who opens a pull request, **When** the page opens on GitHub, **Then** the template asks for what the guide requires.

---

### User Story 4 - Every pull request gets the same checks (Priority: P4)

A pull request shows on each platform whether the command passes, before anything reaches `main`. Updates of the SDK and the actions arrive as pull requests too.

**Why this priority**: it protects `main` from a change that works only on the author's computer. It needs the command first.

**Independent Test**: before the push, the workflow files are checked against the lockfile on a local computer. After the owner's push, open a pull request with one deliberate mistake, then correct it.

**Acceptance Scenarios**:

1. **Given** a pull request with any change, **When** it is opened or updated, **Then** the command runs on Linux x64, Linux arm64 and Windows, and each shows its own result.
2. **Given** a pull request that breaks one check, **When** the command has run, **Then** the pull request is marked as failed, and the log names the check.
3. **Given** a change that has reached `main`, **When** the workflow runs, **Then** the command also runs on macOS.
4. **Given** a workflow with an action that is not in the lockfile, **When** the checks of a pull request run, **Then** the lockfile check fails.
5. **Given** a newer version of the SDK or of an action, **When** the weekly check has run and the waiting time is over, **Then** there is a pull request with the update.
6. **Given** the update settings, **When** they are compared with [record 5](../../docs/adr/0005-xunit-v3.md), **Then** they exclude the major version of the test framework that the record rules out.

---

### User Story 5 - The public repository is safe to open (Priority: P5)

The owner applies the repository settings. Someone who finds a vulnerability can report it privately, and nobody can change `main` without a pull request.

**Why this priority**: it needs the checks of User Story 4. The settings for "before the first push" do not, and the owner can apply them at any time before the push.

**Independent Test**: read the settings from GitHub and compare them with the section "Settings" in `docs/project-setup.md`. Try to push directly to `main`, and try to open a private report.

**Acceptance Scenarios**:

1. **Given** someone who found a vulnerability, **When** they open `SECURITY.md` or the "Security and quality" page of the repository, **Then** they find a private way to report it and what answer they can expect.
2. **Given** the settings for "before the first push", **When** they are read from GitHub before that push, **Then** each one matches the document.
3. **Given** a first pull request whose checks have passed, **When** the owner adds the rule for `main`, **Then** a direct push to `main` is refused, and a pull request with a failed check can be merged only by the owner's exception in [record 11](../../docs/adr/0011-pull-requests-into-main.md).

---

### Edge Cases

- **A check cannot start**, for example because the .NET SDK is missing: it counts as failed, not as "not run".
- **The tools of the command cannot be downloaded**: the command fails as a whole before the first check, and says why.
- **A project exists but no solution**: the checks of the application fail. "Not run" is only for a repository with neither.
- **One of several test projects has no tests**: the run still passes, because other tests were found. This limit is accepted.
- **The clone is a Git worktree, or its path contains spaces or non-English characters**: the command works as in any other clone.
- **A security notice is published for a package in use**: the release build starts to fail although nobody changed the code. This is wanted, and the message names the package.
- **The private list is missing**: the hooks block the commit, as they do today. The command does not look for the list.
- **Someone else wants to open a pull request**: GitHub refuses it, because only collaborators can open one. The guide says why.

## Requirements *(mandatory)*

### Functional Requirements

**The verification command (User Story 1)**

- **FR-001**: One command MUST run all checks. It is the same on every platform named above and on GitHub, and it has no option or environment variable that leaves a check out.
- **FR-002**: The command MUST check that:
  1. the C# code is formatted
  2. the release build succeeds
  3. the tests of the solution pass
  4. every file has licence information
  5. our own scripts pass a format, lint and type check
  6. the tests of our own scripts pass, and those of the Git hooks
  7. the Git hooks are enabled in this clone
  8. the two lists of documentation servers name the same servers
  9. every SpecKit skill is listed for Antigravity
  10. every copied skill matches its recorded hash
- **FR-003**: Each check MUST run also when another one failed, and MUST report "passed", "failed", or "not run" with a reason. The last lines MUST count all three.
- **FR-004**: The command as a whole MUST fail when at least one check failed.
- **FR-005**: Checks 1 to 3 MUST be "not run" when the repository has neither a solution nor a project, and only then. No other check may be "not run".
- **FR-006**: When a solution exists and no test is found in it, check 3 MUST fail.
- **FR-007**: The exact version of every tool that the command downloads MUST be fixed in the repository.
- **FR-008**: The command MUST NOT open the private list of the leak check.
- **FR-009**: `AGENTS.md` MUST name the command, and the project skill `build-and-test` MUST explain it and how to run a single test, for both coding agents.

**The build settings (User Story 2)**

- **FR-010**: The SDK version, the test runner, the target framework and the package versions MUST each be set in one place, in the files that `docs/project-setup.md` names, and every project MUST get them from there. Only a published library sets its own target frameworks ([record 2](../../docs/adr/0002-dotnet-11.md)).
- **FR-011**: A release build MUST treat every warning as an error, including warnings from the markup of views. A debug build MUST NOT.
- **FR-012**: Packages MUST come only from the public package registry, whatever other sources a computer has configured.
- **FR-013**: The shared files MUST NOT name a package before a project uses it. This feature MUST NOT add a solution or a project.
- **FR-014**: The settings MUST be tried with a temporary solution that is not committed. What this cannot prove MUST be named in the documents of this feature.

**The contributor guide (User Story 3)**

- **FR-015**: `CONTRIBUTING.md` MUST cover the required tools, enabling the hooks, the private list, the switch for the usage data that the UI framework collects, the plugins for both coding agents, the command, and the titles of commits and pull requests.
- **FR-016**: `CONTRIBUTING.md` MUST say that issues with problems and ideas are welcome, and that pull requests from other people are not accepted until there is a first version.
- **FR-017**: The repository MUST have a pull request template. It MUST NOT have issue forms or a code owners file yet, and `docs/project-setup.md` MUST say when they are added: issue forms with the first usable version, and code owners when a second maintainer joins.
- **FR-018**: `docs/project-setup.md`, `AGENTS.md` and `README.md` MUST describe what exists when this feature is finished, and every conflict listed under Assumptions MUST be gone.

**Checks on GitHub (User Story 4)**

- **FR-019**: The command MUST run for every pull request on Linux x64, Linux arm64 and Windows, without a filter on paths, and on macOS when a change reaches `main`.
- **FR-020**: Before the command runs there, the hooks MUST be enabled with the same instruction that `CONTRIBUTING.md` gives, and the UI framework's collection of usage data MUST be switched off.
- **FR-021**: Workflows MUST use only actions by GitHub, pinned through the lockfile of [record 12](../../docs/adr/0012-lockfile-for-github-actions.md), and the checks of a pull request MUST fail when an action is missing from it. Workflows MUST have read-only access unless a job asks for more itself.
- **FR-022**: Updates of the SDK and the actions MUST be proposed weekly and grouped, and updates of packages as soon as a project uses one. The major version of the test framework that [record 5](../../docs/adr/0005-xunit-v3.md) rules out MUST NOT be proposed.

**Repository settings and security (User Story 5)**

- **FR-023**: `SECURITY.md` MUST name the private way to report a vulnerability, say that there is no released version yet, and say what answer a reporter can expect.
- **FR-024**: The settings for "before the first push" MUST be in place before anything is pushed. The rule for `main` MUST be added after the checks have passed on a first pull request.
- **FR-025**: The owner pushes and applies the settings. Agents MUST NOT do either. They read the settings and report each difference from the document.

### Key Entities

- **Check**: one thing that the command looks at. It has a name, a result (passed, failed or not run) and, unless it passed, a reason.
- **Shared build file**: a file at the root that sets a value for all projects. `docs/project-setup.md` lists them with the decision behind each.
- **Repository setting**: a setting on GitHub with its page, its wanted value, and whether it belongs before or after the first push.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: For each of the 10 checks in FR-002, one deliberate mistake makes the command fail and name that check.
- **SC-002**: With neither a solution nor a project, the command reports exactly 3 checks as not run. With the temporary solution, it reports none.
- **SC-003**: For the same files, every check has the same result on Windows, macOS, Linux x64 and Linux arm64.
- **SC-004**: With neither a solution nor a project, and with its tools already downloaded, the command finishes in less than one minute on a developer's computer.
- **SC-005**: A person who follows only `CONTRIBUTING.md` gets from a new clone to a passing command in less than 15 minutes, without the time for downloads.
- **SC-006**: The temporary solution builds and passes its tests with the shared files as they are. Only package versions are added.
- **SC-007**: Every pull request shows one result for each of its 3 platforms.
- **SC-008**: Every setting in the section "Settings" of `docs/project-setup.md` has the wanted value when it is read from GitHub.
- **SC-009**: None of the conflicts listed below is left in the documents.

## Assumptions

- **No application yet.** As in step 7 of "Order of work", the first feature creates the solution and the first projects. Until then checks 1 to 3 have nothing to check, and a green pull request says nothing about them.
- **Some things stay unproven until the first feature.** Tests of views on macOS and on arm64 are not tried here ([record 5](../../docs/adr/0005-xunit-v3.md)). On Linux x64, one passed without a display ([research.md](research.md), section 6). The first pull request with a test of a view will show it, and for macOS the run after its merge.
- **Parts of User Stories 3, 4 and 5 can be tested only after the owner has pushed.** Until then they count as open, not as done. For User Story 3 this is scenario 5: GitHub uses a pull request template only when it is on the default branch.
- **The tools that the command downloads are updated by hand.** FR-022 does not cover them.
- **The licence check looks only at the files in the repository.** Whether the licence of a new package fits [record 6](../../docs/adr/0006-apache-2-licence.md) is still checked by a person.
- **A vulnerability report gets an answer as soon as the owner can give one.** `SECURITY.md` promises no fixed time.
- **The guide covers the plugins for Claude Code only.** FR-015 asks for both coding agents. The owner decided on 2027-01-01 to set up and try the plugins for Antigravity when SpecKit moves there, so that part stays open.
- **SpecKit's own scripts are not ours.** They stay as installed, and check 5 leaves them out ([record 14](../../docs/adr/0014-python-scripts-through-uv.md)).
- **Out of scope:** the product and anything that describes it, the website, releases and a changelog, issue forms, a code owners file, and how Antigravity runs the independent reviews.

### Conflicts found in docs/project-setup.md

The review on 2027-01-01 compared the document with the records, the repository and the official documentation.

| What the document says | The problem | Settled by |
|---|---|---|
| Step 4 adds a command that builds and tests | The solution comes in step 7. Without one, the format check, the build and the tests all fail | FR-005 |
| The command fails when the hooks are not enabled, and is the same in CI | A fresh checkout on GitHub has no hooks enabled | FR-020 |
| Names the tools that check our scripts | Record 14 leaves this open until the command is written | FR-002; the plan chooses the tools, and no new record is needed |
| Lists the skill `build-and-test` | The skill does not exist, and no step creates it | FR-009 |
| Lists what the command runs | The tests of the hooks are missing, although `AGENTS.md` asks for them after every change in `.githooks/` | FR-002 |
| Has `nuget.config` in the layout | Nothing says what it is for | FR-012 |
| Adds the rule for `main` after the first CI run | The first run on `main` is only for macOS. The checks to require appear with the first pull request | FR-024 |
| Lists issue forms and a code owners file | There is no application to ask about, and no approval is required. The owner decided on 2027-01-01 to add them later | FR-017 |
| Turns on code scanning later, because it needs code | The repository already has scripts in a language that it supports, so it can be turned on as soon as `main` is pushed | FR-018 |
| Applies the "before the first push" settings as step 1 | They were not applied at the time of the review, although later steps were done | FR-024. The owner applied them later that day, and all match |
