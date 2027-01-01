# Third-party notices

Tenarai Shisho has the [Apache License 2.0](LICENSE). The parts below come from other projects and keep their own licences.

| Component | Where | Licence | Copyright |
|---|---|---|---|
| Editor settings: the template of the [.NET SDK](https://github.com/dotnet/sdk), with rules from [Avalonia](https://github.com/AvaloniaUI/Avalonia) and [CommunityToolkit](https://github.com/CommunityToolkit/dotnet) | `.editorconfig` | [MIT](LICENSES/MIT.txt) | Copyright (c) .NET Foundation and Contributors; Copyright (c) AvaloniaUI OÜ |
| Git ignore template of the [.NET SDK](https://github.com/dotnet/sdk), with our changes | `.gitignore` | [MIT](LICENSES/MIT.txt) | Copyright (c) .NET Foundation and Contributors |
| [SpecKit](https://github.com/github/spec-kit), with our changes in `extensions.yml`, `memory/constitution.md` and `templates/overrides/` | `.specify/`, `.claude/skills/speckit-*/` | [MIT](LICENSES/MIT.txt) | Copyright GitHub, Inc. |
| Code review skill from [agent-skills](https://github.com/addyosmani/agent-skills) | `.agents/skills/code-review-and-quality/` | [MIT](LICENSES/MIT.txt) | Copyright (c) 2025 Addy Osmani |

We only run the tools below, to check the repository. They are not part of Tenarai Shisho, and no code of theirs is in the repository.

| Tool | Used in | Licence |
|---|---|---|
| [pytest](https://github.com/pytest-dev/pytest) | `tools/verify.py` | MIT |
| [pytest-xdist](https://github.com/pytest-dev/pytest-xdist) | `tools/verify.py` | MIT |
| [REUSE tool](https://codeberg.org/fsfe/reuse-tool) | `tools/verify.py` | Apache-2.0, CC0-1.0, CC-BY-SA-4.0 and GPL-3.0-or-later |
| [Ruff](https://github.com/astral-sh/ruff) | `tools/verify.py` | MIT |
| [ty](https://github.com/astral-sh/ty) | `tools/verify.py` | MIT |
| [actions/checkout](https://github.com/actions/checkout) | `.github/workflows/ci.yml` | MIT |
| [actions/setup-dotnet](https://github.com/actions/setup-dotnet) | `.github/workflows/ci.yml` | MIT |
| [gh-actions-lock](https://github.com/github/gh-actions-lock) | `.github/workflows/ci.yml`, and to write `actions.lock` | MIT |
