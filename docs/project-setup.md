# Project setup

This document describes how the Tenarai Shisho repository is laid out, and how to set up the parts that do not exist yet. It contains no application code and no product requirements.

## Decisions

What we decided, and why, is in [docs/adr/](adr/), one short file for each decision. This document links to them and does not repeat them.

- **Why we write them:** the code shows what was decided, but not the reason or what was rejected.
- **When:** a decision is expensive to undo, affects more than one feature, or picks between real alternatives.
- **Why they are short:** people read one page, and less text means less that can be wrong. Facts have a source and a date, so they do not go stale.

The form and the rules are in [record 1](adr/0001-short-decision-records.md).

### Not decided yet

- The website: whether there is one, what it shows, and how it is built and published. The GitHub Pages settings wait for this.
- Releases through app stores, and what their rules mean for the licences of our components. See [record 6](adr/0006-apache-2-licence.md).
- How Antigravity runs the independent reviews. The agents that do them are written for Claude Code. Until the first feature is finished, features are built in Claude Code only. Decide after that.

## Where versions are

| What | File | Decision |
|---|---|---|
| .NET SDK, test runner | `global.json` | [2](adr/0002-dotnet-11.md), [5](adr/0005-xunit-v3.md) |
| Target framework | `Directory.Build.props` | [2](adr/0002-dotnet-11.md) |
| NuGet packages | `Directory.Packages.props` | [3](adr/0003-avalonia-and-communitytoolkit-mvvm.md), [5](adr/0005-xunit-v3.md) |
| Node.js | `.nvmrc`, added when something first needs Node.js | None yet |
| SpecKit | `.specify/init-options.json` | [10](adr/0010-speckit-with-project-templates.md) |

Each file starts with the version that its record names. After that, the file is right and the record is history.

## Repository layout

```text
tenarai-shisho/
  AGENTS.md                  rules for every agent and contributor
  README.md  CONTRIBUTING.md  SECURITY.md
  LICENSE  LICENSES/         our licence, and the texts of all licences in use
  REUSE.toml  THIRD-PARTY-NOTICES.md
  TenaraiShisho.slnx
  global.json  nuget.config
  Directory.Build.props      shared build settings
  Directory.Packages.props   all package versions
  .editorconfig  .gitattributes  .gitignore
  .mcp.json                  MCP servers for Claude Code
  .agents/                   agent setup shared by all tools
  .claude/                   Claude Code settings, agents, skill pass-throughs
  .specify/  specs/          SpecKit and its feature documents
  .githooks/  .github/
  docs/                      adr/ (decisions), experiments/ (logs, never committed), this document
  src/                       TenaraiShisho.Core, .App, .Desktop; later .Android, .iOS, .Browser
  tests/                     TenaraiShisho.Core.Tests, .App.Tests
  tools/                     Python scripts for building and checking
```

[Record 4](adr/0004-desktop-first.md) says what belongs in each project under `src/`, and [record 13](adr/0013-boards-without-a-desktop.md) how the application runs on a board. A folder is created when it gets its first file.

## Build configuration

- `.editorconfig` is our own selection of rules from three sources:
  - Microsoft's default template, from `dotnet new editorconfig`
  - [Avalonia](https://github.com/AvaloniaUI/Avalonia/blob/12.2.2/.editorconfig), rules that are useful for our project
  - [CommunityToolkit](https://github.com/CommunityToolkit/dotnet/blob/v8.4.2/.editorconfig), rules that are useful for our project
- `.gitattributes` gives every clone LF line endings, also on Windows, whatever Git is set to there. Only `.bat` and `.cmd` files get CRLF.
- `Directory.Build.props` sets `Nullable`, `ImplicitUsings`, `AnalysisLevel` `latest-recommended`, and a deterministic build. Warnings are errors in Release and in CI, so Hot Reload still works in Debug. This needs both `TreatWarningsAsErrors` and `MSBuildTreatWarningsAsErrors`, because the first one does not cover warnings from XAML.
- `Core` and `App` set `IsAotCompatible` and list `browser`, `android` and `ios` as `SupportedPlatform`. [Record 4](adr/0004-desktop-first.md) says what these warnings find and what they miss.
- Views use compiled bindings with `x:DataType`. View models use the CommunityToolkit.Mvvm source generators on partial properties.
- One verification command, a Python script ([record 14](adr/0014-python-scripts-through-uv.md)), is the same on every computer and in CI. It runs the format check, the Release build, the tests and the licence check. Our Python scripts are checked with Ruff and ty. It also fails when the Git hooks are not enabled, when the two MCP files list different servers, when `.agents/skills.json` misses a `speckit-*` skill, or when a copied skill does not match its hash.

Avalonia's build package collects usage data. To switch this off, set an environment variable once on each computer ([record 3](adr/0003-avalonia-and-communitytoolkit-mvvm.md) says when it has no effect):

- Windows: run `setx AVALONIA_TELEMETRY_OPTOUT 1`, then open a new terminal.
- Linux and macOS: add `export AVALONIA_TELEMETRY_OPTOUT=1` to the profile of your shell.

## Agent setup

[Record 8](adr/0008-one-source-for-agent-instructions.md) explains why there is one source for all agents. [AGENTS.md](../AGENTS.md) holds the rules that always apply. Agents read it automatically, but not this document, so a rule goes there. It is the only `AGENTS.md` in the repository.

### Skills

A skill is written in `.agents/skills/<name>/`. Its pass-through file `.claude/skills/<name>/SKILL.md` has the same name and description, and one instruction to read and follow the original.

`.agents/skills.json` makes SpecKit's skills visible to Antigravity. The real file lists every `speckit-*` skill:

```json
{
  "entries": [
    { "path": ".claude/skills", "include_only": ["speckit-specify", "speckit-clarify", "speckit-plan"] }
  ]
}
```

| Project skill | Purpose |
|---|---|
| `spec-fact-check` | Checks a SpecKit draft once, in a fresh context, against the documents above it and the official documentation |
| `build-and-test` | The verification command and how to run single tests |
| `code-review-and-quality` | The required code review. An unchanged copy from [agent-skills](https://github.com/addyosmani/agent-skills), without the two checklists for web applications that it links to |

`.agents/vendored-skills.json` lists each copied skill with its source, tag, commit, licence and a SHA-256 hash for each file. The paths are the same as in the source. To update a copy, take the files from a newer tag, read what changed, and write the new tag, commit and hashes.

### Plugins

| Plugin | Marketplace | Used for |
|---|---|---|
| `cupid`, `good-commit`, `good-readme` | `peterblazejewicz/blazejewicz-plugins` | Simple code, readable commits, readable documents |
| `dotnet`, `dotnet11`, `dotnet-test` | `dotnet/skills` | C#, .NET 11 APIs, tests |
| `microsoft-docs` | `claude-plugins-official` | Looking up Microsoft documentation |

`.claude/settings.json` names the marketplaces and enables the plugins. That does not install them: each clone needs `claude plugin install <name>@<marketplace> --scope project` once, unless the plugin is already installed for the user.

Antigravity cannot read a project's plugin list or add third-party marketplaces. Its plugins are set up and tried when SpecKit moves there.

### MCP servers

[Record 9](adr/0009-official-documentation-servers.md) names the servers and their addresses.

- **Claude Code** reads `.mcp.json` at the root. `enabledMcpjsonServers` in `.claude/settings.json` approves them once the folder is trusted. These entries win over a user's own entry with the same name and over duplicates from plugins.
- **Antigravity** reads `.agents/mcp_config.json` and adds these servers to the user's own. Checked with CLI 1.6.7.

### SpecKit

[Record 10](adr/0010-speckit-with-project-templates.md) lists the checks and explains the templates.

- The checks are registered in `.specify/extensions.yml`. The `bug` extension handles defects.
- Two Claude Code agents do the independent checks: `fact-checker`, which may edit only the draft it checks, and `phase-reviewer`, which is read-only. Every finding is marked confirmed or refuted, with file and line, before anyone acts on it.
- `.claude/settings.json` denies the commands that `AGENTS.md` forbids.
- The files in `.specify/templates/` stay as SpecKit installed them. After a SpecKit upgrade, `git diff .specify/templates` shows what changed there. Carry it over to `.specify/templates/overrides/` by hand.

## Leak check in a new clone

[Record 7](adr/0007-git-hooks-against-leaks.md) explains what the hooks check and what they cannot see. They need [uv](https://docs.astral.sh/uv/). Each clone needs this once:

```shell
git config core.hooksPath "$(git rev-parse --show-toplevel)/.githooks"
```

Then create the private list `.git/info/leak-denylist`. It has one Python regular expression per line, without regard to upper and lower case. Use `\b` around short names, or they match inside other words.

## GitHub

### Files

- `workflows/ci.yml`: the verification command on Ubuntu (x64 and arm64) and Windows for each pull request, and on macOS for `main`. It has no path filters, sets `AVALONIA_TELEMETRY_OPTOUT=1`, and runs `gh actions-lock --verify`.
- `workflows/actions.lock`: the lockfile of [record 12](adr/0012-lockfile-for-github-actions.md).
- `dependabot.yml`: weekly and grouped, for `nuget`, `dotnet-sdk` and `github-actions`. New versions wait three days by default.
- `ISSUE_TEMPLATE/*.yml`, `PULL_REQUEST_TEMPLATE.md`, `CODEOWNERS`.

### Settings

Before the first push:

| Page | Setting |
|---|---|
| General, Features | Turn off Projects and Wikis. Discussions is already off. Let only collaborators open pull requests |
| General, Pull Requests | Turn off merge commits, keep squash and rebase. Delete head branches automatically |
| Actions, General | Require actions to be pinned to a full-length commit SHA. Allow only actions by GitHub. Require approval for all external contributors |
| Advanced Security | Turn on private vulnerability reporting, Dependabot alerts and Dependabot security updates |

Already correct: secret scanning, push protection, and the read-only workflow token.

After the first push:

- Push `main` first, so that it becomes the default branch.
- After the first CI run, add the ruleset of [record 11](adr/0011-pull-requests-into-main.md) for `main`, with the pull request jobs of `ci.yml` as required checks. Also require linear history, and forbid force pushes and deletion. Put the repository administrator role on the bypass list, with the mode "For pull requests only".
- Turn on code scanning with GitHub's default setup. It needs code to detect the languages.

Workflows never use `pull_request_target`. A job that needs more than read access asks for it itself.

Background: [best practices for repositories](https://docs.github.com/en/repositories/creating-and-managing-repositories/best-practices-for-repositories), [secure use of Actions](https://docs.github.com/en/actions/reference/security/secure-use), [Dependabot options](https://docs.github.com/en/code-security/reference/supply-chain-security/dependabot-options-reference), [plans](https://docs.github.com/en/get-started/learning-about-github/githubs-plans).

## Order of work

A file is written as soon as its content is true, and not before. Visitors see whatever is pushed first.

1. Apply the repository settings for "before the first push".
2. Add `.githooks/`, `LICENSE`, `LICENSES/`, `THIRD-PARTY-NOTICES.md`, `REUSE.toml`, `.gitignore`, `.gitattributes`, `.editorconfig`, `AGENTS.md`, `docs/adr/`, a short `README.md` that says what the project is and that there is nothing to run yet, and this document. First commit, on `main`. The hooks are part of it, so that every later branch has them, and `.gitattributes` keeps their line endings as LF. Stage the four hook files with `git add --chmod=+x`, because Linux and macOS skip hooks that are not executable.
3. Add the agent setup: `.mcp.json`, `.claude/`, `.agents/`, the SpecKit `bug` extension, the hooks and the template overrides. Check in a new session of each tool that the skills and servers are listed.
4. Add `global.json`, the build files and the verification command. Add `CONTRIBUTING.md`, because the commands it describes now exist: setting up a clone, the hooks and the private list, the switch for Avalonia's usage data, the plugins, the verification command, and the titles of commits and pull requests.
5. Add `.github/` and `SECURITY.md`. After the first push, apply the remaining repository settings.
6. Write the constitution with `/speckit-constitution`. Update it in the same way when the product is described in detail.
7. Describe the product and run `/speckit-specify` for the first feature, which creates the solution and the first projects. It also adds to `README.md` how to build and start the application. Every later feature updates the documents whose content it changes; the tasks template has a step for that.
8. Add `CHANGELOG.md` with the first release.
