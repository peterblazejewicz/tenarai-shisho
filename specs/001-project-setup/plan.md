# Implementation Plan: Project setup before the first application code

**Branch**: `feat/initial-setup` | **Date**: 2027-01-01 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `/specs/001-project-setup/spec.md`

## Summary

One Python script, `tools/verify.py`, runs the ten checks of the specification and reports each as passed, failed or not run. The shared .NET build files, the contributor guide, the workflow on GitHub and the security policy are added around it. No solution, project or package is added. The build files were already tried with a temporary solution, and the results are in [research.md](research.md).

## Technical Context

**Language/Version**: Python 3.14.2 for the script, named in its header. The build files set .NET SDK 11.0.101 and `net11.0` ([record 2](../../docs/adr/0002-dotnet-11.md)); `global.json` and `Directory.Build.props` do not exist before this feature

**Primary Dependencies**: uv, which every clone already needs, and the tools under New Dependencies. Avalonia, CommunityToolkit.Mvvm and xUnit are not added

**Storage**: N/A

**Testing**: pytest for the script. xUnit v3 and Avalonia's headless platform only in the temporary solution, which is not committed

**Target Platform**: Windows, macOS, Linux x64 and Linux arm64

**Project Type**: Tooling and documentation for the repository

**Performance Goals**: The command finishes in less than one minute without a solution (SC-004, time of the command)

**Constraints**: Only actions by GitHub. Tests need no network. The private list of the leak check is never opened. Agents do not push and do not change settings on GitHub

**Scale/Scope**: One script with its tests, four build files, one workflow, one skill, and the documents

### New Dependencies

None of these is shipped with the application or copied into the repository. They are started as separate programs, or run on GitHub. Each gets its row in `THIRD-PARTY-NOTICES.md` in the commit that adds it.

| Name and version | Why the existing ones are not enough | Licence | Checked at (official page, date) |
|------------------|--------------------------------------|---------|----------------------------------|
| Ruff 0.17.8 | Nothing checks format and lint of our scripts | MIT | [PyPI](https://pypi.org/project/ruff/0.17.8/), 2027-01-01 |
| ty 1.5.0 | Nothing checks the types of our scripts | MIT | [PyPI](https://pypi.org/project/ty/1.5.0/), 2027-01-01 |
| pytest 9.2.0 | Runs the hook tests today, but without a fixed version | MIT | [PyPI](https://pypi.org/project/pytest/9.2.0/), 2027-01-01 |
| pytest-xdist 3.9.0 | The same | MIT | [PyPI](https://pypi.org/project/pytest-xdist/3.9.0/), 2027-01-01 |
| REUSE tool 6.3.0 | Checks the licence information | Apache-2.0, CC0-1.0, CC-BY-SA-4.0 and GPL-3.0-or-later. Accepted in [record 14](../../docs/adr/0014-python-scripts-through-uv.md) as a separate program | [PyPI](https://pypi.org/project/reuse/6.3.0/), 2027-01-01 |
| `actions/checkout` v7.0.1 | The workflow needs the files | MIT | [Releases](https://github.com/actions/checkout/releases), 2027-01-01 |
| `actions/setup-dotnet` v6.1.0 | The runners have the right SDK today. An update pull request raises the version in `global.json`, and the runners may not have that one yet | MIT | [Releases](https://github.com/actions/setup-dotnet/releases), 2027-01-01 |
| `gh-actions-lock` v0.5.1 | Writes and checks the lockfile of [record 12](../../docs/adr/0012-lockfile-for-github-actions.md) | MIT | [README](https://github.com/github/gh-actions-lock), 2027-01-01 |

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Before research | After design |
|---|---|---|
| I. Simple First | Pass | Pass. One script without options or configuration files, one workflow file. No project or package before something uses it |
| II. Facts Are Checked | Pass | Pass. Versions come from the official pages, and the build settings were tried. What could not be checked is listed in [research.md](research.md), section 11, with what will show it |
| III. Tests First | Pass | Pass. The command and the build settings have tests, written first. User Stories 3 to 5 deliver documents, a workflow, configuration files and settings on GitHub. [quickstart.md](quickstart.md), parts C and D, says how each one is checked and what is expected |
| IV. Separate Domain, UI and Platform | Pass | Pass. No application code |
| V. Reviewed in Small Steps | Pass | Pass. Each phase below ends with the checks, one review and one commit |
| VI. Written for Readers | Pass | Pass. `CONTRIBUTING.md`, `SECURITY.md` and the setup document are written with `good-readme:guard` |
| VII. Safe to Publish | Pass | Pass. The command never opens the private list, and nothing measured on a computer is written down |
| VIII. Decisions Are Recorded | Pass | Pass. The plan follows records [2](../../docs/adr/0002-dotnet-11.md), [3](../../docs/adr/0003-avalonia-and-communitytoolkit-mvvm.md), [5](../../docs/adr/0005-xunit-v3.md), [6](../../docs/adr/0006-apache-2-licence.md), [7](../../docs/adr/0007-git-hooks-against-leaks.md), [8](../../docs/adr/0008-one-source-for-agent-instructions.md), [9](../../docs/adr/0009-official-documentation-servers.md), [11](../../docs/adr/0011-pull-requests-into-main.md), [12](../../docs/adr/0012-lockfile-for-github-actions.md) and [14](../../docs/adr/0014-python-scripts-through-uv.md). The choice of script tools needs no record; the owner decided that on 2027-01-01 |
| IX. Works Offline | Pass | Pass. It concerns the application, and there is none |

## Project Structure

### Documentation (this feature)

```text
specs/001-project-setup/
├── spec.md
├── plan.md                    # this file
├── research.md                # what was decided and tried
├── data-model.md              # the ten checks and their results
├── contracts/
│   └── verify-command.md      # call, output and exit code
├── quickstart.md              # how to prove that the setup works
├── checklists/requirements.md
└── tasks.md                   # written by /speckit-tasks
```

### Source Code (repository root)

```text
tools/
├── verify.py                  # new: the command
├── verify.py.lock             # new: written by uv
├── test_verify.py             # new: its tests
└── test_build_settings.py     # new: tests of the shared build files

global.json                    # new
nuget.config                   # new
Directory.Build.props          # new
Directory.Packages.props       # new, without packages

CONTRIBUTING.md                # new
SECURITY.md                    # new
.github/
├── PULL_REQUEST_TEMPLATE.md   # new
├── dependabot.yml             # new
└── workflows/
    ├── ci.yml                 # new
    └── actions.lock           # new: written by gh actions-lock

.agents/skills/build-and-test/SKILL.md   # new
.claude/skills/build-and-test/SKILL.md   # new: pass-through

AGENTS.md                      # changed: Commands
README.md                      # changed: links to the two guides
THIRD-PARTY-NOTICES.md         # changed: the tools and actions that we only run
docs/project-setup.md          # changed: see below
```

**Structure Decision**: The script and its tests are in `tools/`, as the setup document plans. Tests stand next to the script, as in `.githooks/`. `src/` and `tests/` are not created.

## Design

### The command

- `tools/verify.py` has one function for each check. Each takes the root folder and returns a result with its detail, so a test can call it for a small temporary repository.
- The main part runs them in the order of the [data model](data-model.md), prints the report of the [contract](contracts/verify-command.md) and sets the exit code.
- A check that raises an error because a program is missing or a file cannot be read counts as failed, with the error as its detail.
- The release build always starts from scratch. Without that, a warning in the markup of a view fails only the first build ([research.md](research.md), section 5).

### The build settings

`tools/test_build_settings.py` copies the shared files next to a small library without packages and checks what needs no network: a warning fails every release build and no debug build, also when it does not come from the compiler, a version in a project file fails, and only one package source is left. Warnings in markup and view tests need packages, so the temporary solution in [quickstart.md](quickstart.md) proves those.

### The workflow

- It starts for every pull request, without a filter on paths, and for each push to `main`.
- It has `contents: read` and nothing else, and sets `AVALONIA_TELEMETRY_OPTOUT=1` for all jobs. It also sets `UV_LOCKED=1`, so that an outdated `tools/verify.py.lock` fails instead of being updated on the runner.
- The job `verify` gets the files, the SDK and uv, enables the hooks with the line from `CONTRIBUTING.md`, and runs the command. One failed platform does not stop the others.
- The job `lockfile` fails when an action is missing from the lockfile.

### The documents

- **`AGENTS.md`**, Commands: the verification command replaces the sentence that there is none. The separate line for the hook tests goes, because the command runs them.
- **`docs/project-setup.md`**: the conflicts listed in the specification are corrected. It also says that the release build starts from scratch, what `nuget.config` is for, and that issue forms come with the first usable version and a code owners file when a second maintainer joins. Steps 1, 4 and 5 stay in "Order of work".
- **`THIRD-PARTY-NOTICES.md`**: a second, short table for what we only run: the five tools with User Story 1, the three actions with User Story 4.
- **`CONTRIBUTING.md`**: the plugin commands for both agents are tried before they are written down. For Antigravity, `agy plugin validate` reads each plugin without installing it, and one plugin is installed, if the owner agrees, to prove the install command.

### Phases

| Phase | Content | Can be proved before the push |
|---|---|---|
| Setup and Foundational | `global.json`, because the tests of the command and User Story 2 both need it | Yes |
| User Story 1, the command | `tools/`, the skill, `AGENTS.md`, `THIRD-PARTY-NOTICES.md` | Yes, on Windows and Linux x64 |
| User Story 2, build settings | `tools/test_build_settings.py`, `nuget.config`, `Directory.Build.props`, `Directory.Packages.props`, and the temporary solution | Yes, on Windows and Linux x64 |
| User Story 3, contributor guide | `CONTRIBUTING.md`, the pull request template | Yes, except that GitHub uses the template |
| User Story 4, checks on GitHub | `ci.yml`, `actions.lock`, `dependabot.yml` | Only the lockfile |
| User Story 5, security and settings | `SECURITY.md`, and a comparison of the settings | `SECURITY.md`. The settings before the first push were read from GitHub on 2027-01-01, and all match |
| Polish | `docs/project-setup.md`, `README.md`, parts A to C of the quickstart | Yes |

What is left after the last phase needs the owner: the push, the first pull request, the rule for `main` and code scanning. Part D of the quickstart has the order.

`gh actions-lock` is an extension of the GitHub command line. Installing it changes the user's computer and not the repository, so the agent asks first.

## Complexity Tracking

No violation and no new project.
