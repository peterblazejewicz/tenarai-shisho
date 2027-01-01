# Research: Project setup before the first application code

Checked 2027-01-01. "Tested" means in scratch folders on Windows with SDK 11.0.101, unless it says otherwise. The command, its tests and the temporary solution also passed on Linux x64 (Ubuntu 24.04). Section 11 says what the first runs on GitHub showed.

## 1. The form of the verification command

- **Decision:** one Python script, `tools/verify.py`, started with `uv run tools/verify.py`. Its header names Python and the five tools with exact versions. `uv lock --script tools/verify.py` writes `tools/verify.py.lock`, which also fixes the packages that the tools need. The script starts each tool as a separate program with its own interpreter (`python -m ruff` and so on).
- **Rationale:** [record 14](../../docs/adr/0014-python-scripts-through-uv.md) asks for the header. The lockfile makes a new computer get the same packages later, and holds a hash for each. Tested: `uv run` used the locked versions and left the file alone. When the header changed, `uv run` rewrote the lockfile, so the change shows in `git diff`.
- **Alternatives considered:** `uvx tool@version` for each tool fixes the tool, but not the packages it needs. A `pyproject.toml` would be a second project in the repository for one script.

## 2. The tools for our scripts

- **Decision:** Ruff for format and lint, ty for types, pytest with pytest-xdist for tests, and the REUSE tool for licences. Each with its default rules, for `.githooks` and `tools`.

| Tool | Version | Licence |
|---|---|---|
| [Ruff](https://pypi.org/project/ruff/0.17.8/) | 0.17.8 | MIT |
| [ty](https://pypi.org/project/ty/1.5.0/) | 1.5.0 | MIT |
| [pytest](https://pypi.org/project/pytest/9.2.0/) | 9.2.0 | MIT |
| [pytest-xdist](https://pypi.org/project/pytest-xdist/3.9.0/) | 3.9.0 | MIT |
| [REUSE tool](https://pypi.org/project/reuse/6.3.0/) | 6.3.0, with `charset-normalizer` | Apache-2.0, CC0-1.0, CC-BY-SA-4.0 and GPL-3.0-or-later |

- **Rationale:** all are stable releases. All five pass on the files that exist today without a configuration file. The setup document already names Ruff and ty, and the REUSE tool was accepted in record 14. No new record is needed: the owner decided that on 2027-01-01.
- **Alternatives considered:** Black, Flake8 and mypy do the same with three tools instead of two. Not compared further.

## 3. Python version

- **Decision:** `requires-python = "==3.14.2"` in the header of `tools/verify.py`. The hooks keep their own rule, 3.11 or newer.
- **Rationale:** uv downloads Python when it is missing, so FR-007 (exact versions of what the command downloads) applies to it too.
- 3.14.11 is the newest version. uv offers only the versions that it knew when it was released itself, so an older uv cannot download it. 3.14.2 works with uv 0.11.19 (tested) and 0.14.0.
- **Alternatives considered:** `==3.14.*` needs fewer downloads, but two computers can then have different versions.

## 4. When the .NET checks are "not run"

- **Decision:** `git ls-files --cached --others --exclude-standard -- "*.slnx" "*.sln" "*.csproj"` decides. Nothing found means "not run". A project without a solution means "failed". Otherwise the three commands run at the root.
- **Rationale:** it sees new files before they are added to Git, and no ignored ones. The command has to look for the solution itself, because `dotnet` also accepts a project file at the root. Tested without a solution: with a project in `src/`, all three commands end with exit code 1, but with one at the root the format check and the build pass.
- **Alternatives considered:** a switch or an environment variable. FR-001 (one command without options) forbids it, because a check could stay switched off.

## 5. The .NET commands

- **Decision:**
  1. `dotnet format --verify-no-changes`
  2. `dotnet build -c Release --no-incremental`
  3. `dotnet test -c Release`
- **Rationale:** `--no-incremental` is necessary. Tested: a warning in the markup of a view fails the first release build, but a second build of the same files passes, because the build does not compile the unchanged view again. With `--no-incremental` every build failed.
- `dotnet test` already fails when it finds no test project ("No test projects were found.") or no test (exit code 8). When one of two test projects is empty, it passes. The specification accepts that.
- The commands run one after the other, because they write to the same folders.

## 6. Shared build files

- **Decision:** the values below. Each was tested with a temporary solution: a library, a view and a test project with one plain test and one view test.

| File | Content |
|---|---|
| `global.json` | SDK `11.0.101`, `rollForward` `latestFeature`, test runner `Microsoft.Testing.Platform` |
| `nuget.config` | `<clear />`, then only `https://api.nuget.org/v3/index.json`. A second `<clear />` for disabled sources |
| `Directory.Build.props` | `TargetFramework` `net11.0`, `Nullable`, `ImplicitUsings`, `AnalysisLevel` `latest-recommended`, `Deterministic`. In Release: `TreatWarningsAsErrors` and `MSBuildTreatWarningsAsErrors` |
| `Directory.Packages.props` | only `ManagePackageVersionsCentrally` |

- **Both properties for warnings are needed**, as the setup document says:

| In Release | Warning in code | Warning in markup |
|---|---|---|
| Only `TreatWarningsAsErrors` | fails, also when built again | stays a warning |
| Only `MSBuildTreatWarningsAsErrors` | fails, but passes when built again | fails, but passes when built again |
| Both | fails, also when built again | fails, but passes when built again (see 5) |

- **`nuget.config`:** without `<clear />`, sources from the user's own settings are added. Tested: one source with it, two without. The user's settings can also disable nuget.org, and then no source is left. The second `<clear />` prevents that. Tested.
- **A version in a project file** fails with NU1008, also in Debug. Tested.
- **A package with a known security notice** fails the release build with NU1903, also when built again, and the message names the package. A debug build only warns. Tested with Newtonsoft.Json 12.0.1.
- **A view test without a screen** passed on Windows and on Linux x64 without a display, together with `xunit.v3.mtp-v2` 3.2.2 and `Avalonia.Headless.XUnit` 12.2.2. macOS and arm64 stay unproven until the first feature.
- **Names count too.** `latest-recommended` includes naming rules, so a release build fails on a test method with underscores in its name (CA1707) and on a namespace that is a keyword in another .NET language (CA1716). Tested. The first feature either follows these rules or changes them for its test projects.
- **A single test:** `dotnet test --project <folder> --filter-method <full name>` ran exactly one test. Tested with the same packages.

## 7. Are the hooks enabled?

- **Decision:** `git rev-parse --git-path hooks` has to point to the `.githooks` folder of this working tree, or of another working tree of the same repository (`git worktree list --porcelain`).
- **Rationale:** the command in `AGENTS.md` stores a full path, so a Git worktree uses the hooks of the clone it came from. Tested with a worktree and with a path that has spaces and an accent.
- **Alternatives considered:** comparing the text of `core.hooksPath`. It fails for a relative path and for links in the path.

## 8. Tests of the command

- **Decision:** `tools/test_verify.py` builds a small repository in a temporary folder for each case and calls the check for it. The .NET cases use a small library without packages.
- **Rationale:** principle III of the constitution forbids tests that need a network. Tested: with an address that does not answer as the only package source, the library still builds and the format check runs. A solution whose tests pass needs packages, so that case is in [quickstart.md](quickstart.md) and not in the tests.
- `tools/test_build_settings.py` does the same for the shared build files. Tested without a network: a code warning failed two release builds in a row and no debug build, and a version in the project file failed with NU1008.
- The tests run alone with `uvx --python 3.14 --with-requirements tools/verify.py pytest -n auto tools`. uv reads the tools from the header of the script, but not the Python version, so the call names it. Tested: Ruff, ty and the REUSE tool were found. This call does not use the lockfile, so only the tools themselves have fixed versions.
- When uv cannot download a tool, it ends with an error before the script starts, so the tests do not cover this. Tested once by hand, offline and with an empty cache.
- Output is read as UTF-8 and printed without failing on a console that cannot show Japanese.

## 9. The workflow

- **Decision:** one file, `.github/workflows/ci.yml`, with two jobs:
  - `verify`, for pull requests on `ubuntu-26.04`, `ubuntu-26.04-arm` and `windows-2025`, and for `main` on `macos-26`
  - `lockfile`, which runs `github/gh-actions-lock@verify/v0.5.1`
- **The SDK:** all four images have 11.0.101 today. `setup-dotnet` is there for the day when an update raises `global.json` before the images have the new version. Because of `rollForward`, it installs the newest 11.0 SDK, which can be newer than the one in `global.json`. [Record 2](../../docs/adr/0002-dotnet-11.md) accepts that.
- **Actions:** [`actions/checkout`](https://github.com/actions/checkout/releases) v7.0.1 without stored credentials, [`actions/setup-dotnet`](https://github.com/actions/setup-dotnet/releases) v6.1.0, which reads `global.json`, and the [lockfile check](https://github.com/github/gh-actions-lock). All three are by GitHub.
- **Labels with a version**, because the ruleset names the jobs, and GitHub's own pages disagree today about the version behind `ubuntu-latest`. There is no `-latest` label for Ubuntu on arm64.
- **uv:** `pipx install uv==0.14.0`. uv is not on the [runner images](https://github.com/actions/runner-images), but pipx is. The action from the makers of uv is not by GitHub, so the repository setting blocks it.
- **Alternatives considered:** the install script of uv works too, but runs a downloaded script. A second workflow file for macOS would repeat all steps.

## 10. Updates

- **Decision:** `.github/dependabot.yml` with `dotnet-sdk`, `github-actions` and `nuget`, weekly, each with one group. Titles start with `build` for the SDK and packages and `ci` for actions, as `AGENTS.md` asks. `nuget` ignores major updates of `xunit.v3*` ([record 5](../../docs/adr/0005-xunit-v3.md)).
- **Rationale:** the names and options are in the [options reference](https://docs.github.com/en/code-security/reference/supply-chain-security/dependabot-options-reference). New versions wait three days by default. Dependabot also [updates the lockfile](https://docs.github.com/en/actions/how-tos/secure-your-work/lock-workflow-dependencies).
- **`nuget` before there is a package:** no pull request and no error, as Dependabot's source suggested. The first run showed it.
- **Pull requests only from collaborators** is switched on for the repository. People report in a [GitHub discussion](https://github.com/orgs/community/discussions/187038) that Dependabot can still open pull requests. The documentation does not say so. Not shown yet, because the first runs found nothing to update.
- The five tools of the command, uv and the runner labels are updated by hand.

## 11. What the first runs on GitHub showed

Checked 2027-01-01, with the first two pull requests and the first run on `main`.

| What | Result |
|---|---|
| uv is found after `pipx install` on each runner | Yes, on all four |
| The command and the hook tests pass on Linux arm64, on macOS, and on the runners for Linux x64 and Windows | Yes. The three checks of the application were not run, because there is no solution |
| The lockfile check works with the read-only token | Yes |
| The rule for `main` works as [record 11](../../docs/adr/0011-pull-requests-into-main.md) says | Yes. A direct push was refused, and a pull request with a format mistake could not be merged without the owner's exception |
| Code scanning works while actions have to be pinned | Yes, for Python. The workflow files were not scanned yet |
| Dependabot reports no error for `nuget`, and reads the tag `verify/v0.5.1` as version 0.5.1 | Yes |
| Dependabot can open pull requests | Open. Everything was up to date |
