# Quickstart: prove that the setup works

Run these after the implementation. What the command prints is described in [contracts/verify-command.md](contracts/verify-command.md).

**Needed:** Git, uv, and the .NET SDK that `global.json` names. Part D also needs the GitHub command line and the owner's push.

## A. The command (User Story 1)

1. Run `uv run tools/verify.py` twice. Expected: `7 passed, 0 failed, 3 not run` and exit code 0 both times. The second run, with the tools already downloaded, takes less than one minute.
2. Run the tests alone: `uvx --python 3.14 --with-requirements tools/verify.py pytest -n auto tools`. Expected: they pass. There is at least one test with a deliberate mistake for each of the ten checks.
3. Turn the hooks off with `git config --unset core.hooksPath` and run the command again. Expected: only `Git hooks` fails, exit code 1. Turn them on again with the line that the report shows.
4. In a new agent session, ask how to verify a change. Expected: it names the command, from `AGENTS.md` or the skill `build-and-test`.

## B. The build settings (User Story 2)

Make a temporary clone outside the repository and enable the Git hooks in it. Set `AVALONIA_TELEMETRY_OPTOUT=1` before the first build. Add a solution there with a library, a view and a test project that has one plain test and one view test. Add the package versions of [record 3](../../docs/adr/0003-avalonia-and-communitytoolkit-mvvm.md) and [record 5](../../docs/adr/0005-xunit-v3.md) to its `Directory.Packages.props`. Commit nothing.

| Do this in the temporary clone | Expected |
|---|---|
| Run the command | `10 passed, 0 failed, 0 not run` |
| Add an unused variable, run the command | `release build` fails and names it |
| Use an obsolete property in the view, run the command twice | `release build` fails both times |
| Build the same with `dotnet build` | succeeds and shows the warning |
| Write a version into a project file, build | fails with NU1008 |
| Use a package with a known security notice, such as Newtonsoft.Json 12.0.1, run the command | `release build` fails with NU1903 and names the package |
| Make one test fail, run the command | `tests` fails and names the test |
| Remove both tests, run the command | `tests` fails |
| Run `dotnet nuget list source` | only nuget.org |

Delete the temporary clone.

## C. A new clone and the documents (User Story 3)

1. Clone the repository into a new folder and follow only `CONTRIBUTING.md`. Expected: the command passes.
2. Commit a file with a local path in it. Expected: the commit is blocked.
3. Read the guide as someone who wants to send a change. Expected: it says that issues are welcome and that pull requests from other people are not accepted yet.
4. Read its step about the private list. Expected: it says that the list may be empty but has to exist.
5. Compare `.github/PULL_REQUEST_TEMPLATE.md` with the guide. Expected: it asks for what the guide requires, and nothing else.
6. Go through the table of conflicts at the end of [spec.md](spec.md). Expected: none of them is left in `docs/project-setup.md`, `AGENTS.md` or `README.md`.
7. Compare `THIRD-PARTY-NOTICES.md` with New Dependencies in [plan.md](plan.md). Expected: every one has its row.

## D. On GitHub (User Stories 4 and 5)

Before the push, on a local computer:

- Read the settings for "before the first push" with `gh api` and compare them with the section "Settings" in `docs/project-setup.md`. Expected: no difference.
- Run `gh actions-lock --verify`. Expected: exit code 0. Change the version of one action in `ci.yml` and run it again. Expected: exit code 1. Undo the change.
- Compare `.github/dependabot.yml` with [record 5](../../docs/adr/0005-xunit-v3.md). Expected: major updates of the test framework are ignored.
- Read `SECURITY.md`. Expected: it names the private way to report, says that there is no released version yet, and says what answer to expect.

From the push on:

1. The owner pushes `main`, then this branch, and opens the first pull request. Expected: four results, `verify` on three platforms and `lockfile`.
2. The owner adds the rule for `main` and turns on code scanning. Expected: a direct push is refused, and the first scan ends without an error. Then read the settings for "after the first push" with `gh api` and compare them with the section "Settings" in `docs/project-setup.md`. Expected: no difference.
3. Push a deliberate format mistake in `tools/`. Expected: `verify` fails on all three platforms, the log names `script quality`, and only the owner's exception could merge the pull request. Undo it.
4. Merge. Expected: `verify` runs on macOS, and the next pull request opens with the template. GitHub uses it only [from the default branch](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/about-issue-and-pull-request-templates).
5. Open the "Security and quality" page as a visitor. Expected: "Report a vulnerability" is there.
6. After a week, look at Dependabot's log. Expected: no error for any of the three kinds of updates, and a pull request if there is a newer version that is at least three days old.
