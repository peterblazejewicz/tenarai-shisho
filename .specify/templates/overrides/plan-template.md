# Implementation Plan: [FEATURE]

**Branch**: `[###-feature-name]` | **Date**: [DATE] | **Spec**: [link]

**Input**: Feature specification from `/specs/[###-feature-name]/spec.md`

**Note**: This template is filled in by the `/speckit-plan` command; its definition describes the execution workflow.

## Summary

[Extract from feature spec: primary requirement + technical approach from research]

## Technical Context

<!--
  ACTION REQUIRED: Fill in the brackets. The text outside brackets follows the accepted
  records in docs/adr/. To depart from one, write the new record first. Take versions from the
  named files, never from memory.
-->

**Language/Version**: C# on .NET [SDK from `global.json`, target framework from `Directory.Build.props`]

**Primary Dependencies**: Avalonia, CommunityToolkit.Mvvm, [other packages this feature uses] [versions from `Directory.Packages.props`]

**Storage**: [if applicable, e.g., files, SQLite or N/A]

**Testing**: xUnit v3 on Microsoft.Testing.Platform; Avalonia headless platform for views. Documents, configuration files, workflows and settings on GitHub: [how each one is checked and what is expected, or N/A]

**Target Platform**: [the platforms named in the spec]

**Project Type**: Desktop application; `Core` and `App` stay usable on mobile and in the browser

**Performance Goals**: [e.g., response to a pen stroke, start-up time on an arm64 board, or NEEDS CLARIFICATION]

**Constraints**: [e.g., memory on an arm64 board, offline use, or NEEDS CLARIFICATION]

**Scale/Scope**: [e.g., number of screens, characters or exercises, or NEEDS CLARIFICATION]

### New Dependencies

[Every package, tool, model, font or other asset that the project does not use yet, or "None"]

| Name and version | Why the existing ones are not enough | Licence | Checked at (official page, date) |
|------------------|--------------------------------------|---------|----------------------------------|
| [name, version] | [reason] | [SPDX identifier, and its conditions from docs/adr/0006-apache-2-licence.md] | [link, date] |

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

[Gates determined based on constitution file]

## Project Structure

### Documentation (this feature)

```text
specs/[###-feature]/
├── plan.md              # This file (/speckit-plan command output)
├── research.md          # Phase 0 output (/speckit-plan command)
├── data-model.md        # Phase 1 output (/speckit-plan command)
├── quickstart.md        # Phase 1 output (/speckit-plan command)
├── contracts/           # Phase 1 output (/speckit-plan command)
└── tasks.md             # Phase 2 output (/speckit-tasks command - NOT created by /speckit-plan)
```

### Source Code (repository root)
<!--
  ACTION REQUIRED: Keep only the folders this feature changes and expand them with real paths.
  A new project needs a row in Complexity Tracking.
-->

```text
src/
├── TenaraiShisho.Core/        # domain, no reference to Avalonia
├── TenaraiShisho.App/         # application class, main window, views and view models
└── TenaraiShisho.Desktop/     # entry point only

tests/
├── TenaraiShisho.Core.Tests/
└── TenaraiShisho.App.Tests/

tools/                         # scripts for building and checking
```

**Structure Decision**: [Document the selected structure and reference the real
directories captured above]

## Complexity Tracking

> **Fill ONLY for a violation in the Constitution Check or a new project**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., new project] | [current need] | [why the existing projects are insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |
