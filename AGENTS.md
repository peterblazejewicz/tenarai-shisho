# Tenarai Shisho: rules for agents

An offline coach for Japanese handwriting, built with .NET, C# and Avalonia. The repository is public. There is no application code yet.

These rules always apply. When documents disagree, [README.md](README.md) comes first, then this file, then the constitution, then the accepted decision records, then the build configuration, then the feature documents. Current versions always come from the build configuration.

## Where things are

- [docs/adr/](docs/adr/): what was decided and why, one short record each. Read the matching record before you change something it decides.
- [docs/project-setup.md](docs/project-setup.md): layout, configuration files and GitHub settings, also those that do not exist yet.
- [.specify/memory/constitution.md](.specify/memory/constitution.md): the principles for features, and what is settled about the product.
- `specs/`: one folder per feature, written by SpecKit.

## Commands

- Verify before every commit. There is no single verification command yet; until there is, say which checks you ran.
- Test the Git hooks after every change in `.githooks/`: `uvx --with pytest-xdist pytest -n auto .githooks`
- Enable the Git hooks once in each clone: `git config core.hooksPath "$(git rev-parse --show-toplevel)/.githooks"`
- Write our own scripts in Python and run them through uv. Install nothing into the system Python.

## Git

- Commit only when the user asks for it or the task list has a Commit task.
- Stage files by explicit path. Never use `git add -A`, `git add .` or `git commit -a`.
- Commit and pull request titles follow [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/): `type(scope): change`. Types: `feat`, `fix`, `docs`, `test`, `refactor`, `perf`, `build`, `ci`, `chore`.
- The scope is optional. It names a part of the project, such as `core`, `app` or `desktop`, never a task or specification number. A breaking change gets a `!` before the colon.
- Use `good-commit:guard` before every commit.
- Never skip the hooks with `--no-verify`.
- Never push. The owner pushes.

## Decisions

- Write a record in `docs/adr/` when a decision is expensive to undo, affects more than one feature, or picks between real alternatives. The code does not show the reason or what was rejected.
- Do not write one for a later version update, for a choice inside one feature, or when there is no reason or rejected alternative to record.
- Keep it to about a page: decision, reason, alternatives, consequences with how sure we are, and facts. Short records are read, and little in them can be wrong. [Record 1](docs/adr/0001-short-decision-records.md) has the form.
- Give each fact a link and the date it was checked. Say what was not compared or not tested.
- Propose a record; the owner accepts it. Never change an accepted one except for its status. Write a new record that supersedes it.
- Put facts and reasons in the record only. Other documents link to it.

## Privacy

- Nothing private goes into a file, a commit message, a branch or tag name, or text sent to GitHub with `gh`. Private means full local paths, names of machines, networks and private projects, network addresses, the exact hardware someone owns, how many devices, measurements taken on them, mail addresses, and keys.
- Write in general terms instead: "a Linux arm64 board", or a path relative to the repository.
- When a hook blocks a commit, change the text. Do not weaken a pattern to get past it.
- Never open, print or copy `.git/info/leak-denylist`. It holds the private names.
- The hooks do not see text sent with `gh`, what a picture shows, or what a sentence gives away. Check those yourself.
- Commits made by a rebase, cherry-pick or revert are checked only at the push.

## Facts

- Check APIs, options and versions in the official documentation or the pinned package, not from memory. Use the Microsoft Learn, Avalonia and Context7 servers. If one is unavailable or refuses more requests, use the official website.
- Before you write Avalonia code, call `get_avalonia_expert_rules`. Check Avalonia APIs with `lookup_avalonia_api`.
- Say what you could not check.

## Code

- Use `cupid:guard` before the first edit. Build the smallest design that meets the request.
- Write the failing test first.
- `TenaraiShisho.Core` never references Avalonia. In `TenaraiShisho.App`, only `App.axaml.cs` and the main window know about the desktop.
- A new dependency needs a reason, a licence that [record 6](docs/adr/0006-apache-2-licence.md) allows, and a row in `THIRD-PARTY-NOTICES.md` in the same commit. Ask before you add a GPL, AGPL or LGPL component.
- Comments explain behaviour. They do not cite planning identifiers such as `FR-001`, `US1` or `T001`.

## Documents and agent files

- Use `good-readme:guard` before you write or change a document for people, such as `README.md`. Update it in the same change as the behaviour it describes.
- Build features through the `/speckit-*` skills, and run the hooks registered in `.specify/extensions.yml`. Until the first feature is finished, do this only in Claude Code, because the review agents exist only there.
- Change SpecKit templates only in `.specify/templates/overrides/`. Leave the stock templates and the `speckit-*` skills as SpecKit installed them.
- Write project skills in `.agents/skills/`. Do not change the copied ones, which are listed in `.agents/vendored-skills.json`.
- Keep all rules in this file. Antigravity does not read an `AGENTS.md` in a subfolder.
- Do not add a `CLAUDE.md` or `CLAUDE.local.md`. It can stop Claude Code from reading this file.
