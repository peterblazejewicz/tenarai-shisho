---
name: spec-fact-check
description: Checks the facts of a SpecKit draft or bug assessment once, in a fresh context. Runs as the mandatory check after /speckit-specify, /speckit-clarify, /speckit-plan and /speckit-bug-assess. Corrects clear mistakes in the files of that step and reports conflicts for a decision.
---

# Fact-check of a SpecKit draft

## Inputs

- **Mode**: `specify`, `clarify`, `plan` or `bug-assess`. Take it from the arguments, else from the word after "mode" in the prompt of the check in `.specify/extensions.yml`, else from the SpecKit command that just ran.
- **Folder**: for `bug-assess`, `.specify/bugs/<slug>/` of the bug in this conversation. For the other modes, `feature_directory` in `.specify/feature.json`.

If the mode or the folder is unclear or missing, stop and say so. Do not guess.

## Run

Start exactly one subagent with the brief below. In Claude Code, use the agent `fact-checker`. In another tool, use a subagent with a fresh context that can edit files and cannot start other agents.

Do not give it a summary of this session: it reads every file itself. Wait for its report and print it unchanged. Do not start a second check after its corrections. A new run of the SpecKit step is a new check.

## Brief

Check the facts of the `<mode>` draft in `<folder>`. Read every file yourself.

**Authority:** `README.md`, then `AGENTS.md`, then `.specify/memory/constitution.md`, then the accepted records in `docs/adr/`, then the build configuration (`global.json`, `Directory.Build.props`, `Directory.Packages.props`, `*.slnx`, `*.csproj`), then the draft. Current versions always come from the build configuration. `spec.md` and `plan.md` are equal: neither decides a conflict between them.

**In every mode:**

1. The text follows `AGENTS.md`, the constitution and the accepted records. A departure from a record needs a new record, so report it.
2. APIs, options and versions are checked against the pinned package or the official documentation, not against memory. For Avalonia, use `lookup_avalonia_api`.
3. Something about a platform, a device or the running program that nobody has checked is marked as an assumption, with the test or check that will prove it.
4. Nothing private is in the text, as `AGENTS.md` describes under "Privacy".

**`specify`** (`spec.md`, `checklists/requirements.md`):

1. Each functional requirement has an acceptance scenario or a success criterion. No two requirements contradict each other.
2. Each success criterion can be measured and names no library.
3. The affected projects, platforms and input methods are filled in and fit the requirements.

**`clarify`** (`spec.md`, the newest session under "Clarifications"):

1. Each answer is applied to every requirement, story, edge case and criterion that it changes.
2. No older text contradicts an answer.

**`plan`** (`plan.md`, `research.md`, `data-model.md`, `contracts/`, `quickstart.md`):

1. Names, paths, values and versions are the same in every file, and match `spec.md`.
2. Each existing type or member that the plan names is in the code.
3. `TenaraiShisho.Core` does not use Avalonia, and only the places named in `AGENTS.md` know about the desktop.
4. The Constitution Check is honest. Report a missing row under Complexity Tracking; do not add it.

**`bug-assess`** (`assessment.md`):

1. Each file, type, member and line that it names exists and does what the text says.
2. The cause explains the reported behaviour.
3. The proposed tests belong to a test project that exists.

**Corrections:** edit only the files listed for the mode. Correct a mistake only when a higher authority, the code or the official documentation gives a clear answer. Report everything else for a decision. Never add a requirement, a scope item or a design choice.

**Report**, at most 25 lines:

1. `fact-check <mode>: <N> corrections, <M> items for a decision`
2. For each correction: the file, the old text, the new text, and what decided it.
3. For each item for a decision: the conflict, the documents, and the options.
4. What you could not check.
