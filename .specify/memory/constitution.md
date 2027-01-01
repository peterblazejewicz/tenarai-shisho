# Tenarai Shisho Constitution

These are the values and rules we work by, and what is settled about the product so far.

The base decisions are the accepted records in [docs/adr/](../../docs/adr/). This document links to
them and does not copy them.

## Core Principles

### I. Simple First

- We build the smallest design that meets the request.
- A new project, layer, interface or dependency MUST have a reason in the plan: a need that exists
  now, not one that may come later.
- `cupid:guard` is loaded before the first edit, and `cupid:review` checks the finished change.

**Why:** everything we add has to be understood, tested and updated for as long as it exists.

### II. Facts Are Checked

- APIs, options and versions MUST be checked against the pinned package or the official
  documentation, not against memory. [Record 9](../../docs/adr/0009-official-documentation-servers.md)
  names the sources.
- Each SpecKit draft MUST get one fact-check in a fresh context.
- What could not be checked MUST be named. A claim about a device or the running program that nobody
  has tested is marked as an assumption, with the check that will prove it.

**Why:** people and agents remember older versions, and a wrong fact in a specification spreads into
the plan, the tasks and the code.

### III. Tests First

- What a test can show MUST be described by a failing test before it is implemented. This means:
  - source code: the application, libraries and our own scripts
  - views: what they do, and how they look where a picture can be compared with an earlier one
  - results and metrics that can be counted
- A user story that delivers any of these MUST have tests for it, also when the specification does
  not ask for them or a SpecKit command calls them optional.
- Documents, configuration files, workflows and settings on GitHub do not need automated tests. The
  plan MUST say how each one is checked instead, by a command or by hand, and what the expected
  result is.
- A test MUST NOT depend on real time, the network, or the order in which tests run.

**Why:** a test that never failed has not shown that it can find the mistake. A test that looks for
words in a document or a configuration file repeats its text and does not show that it works.

### IV. Separate Domain, UI and Platform

- The domain MUST NOT know the UI, and the UI MUST NOT know the platform it runs on.
- [Record 4](../../docs/adr/0004-desktop-first.md) names the project for each part, and the few
  places that may know about the desktop.

**Why:** other platforms are likely later, and this separation costs far less now than a rewrite then.

### V. Reviewed in Small Steps

- Each phase MUST pass the checks named under Commands in [AGENTS.md](../../AGENTS.md), and one
  independent review, before its commit.
- Each finding MUST be marked confirmed or refuted, with file and line, before anyone acts on it.

**Why:** the author of a change misses what the author misunderstood, and a problem is cheapest to fix
in the phase that made it.

### VI. Written for Readers

- Commit messages follow `good-commit`, and documents for people follow `good-readme`.
- Code comments explain behaviour. They MUST NOT cite planning identifiers.

**Why:** the next reader has the code and the history, but not the conversation that led to them.

### VII. Safe to Publish

- A tracked file or commit message MUST NOT contain secrets, personal data, machine names or local
  paths. Privacy in [AGENTS.md](../../AGENTS.md) has the full list, and says what to write instead.
- A photograph MUST be looked at before it is committed, because the Git hooks cannot see what a
  picture shows. [Record 7](../../docs/adr/0007-git-hooks-against-leaks.md) lists their other limits.

**Why:** the repository is public. What is pushed once can be copied, even if it is deleted later.

### VIII. Decisions Are Recorded

- A decision that is expensive to undo, affects more than one feature, or picks between real
  alternatives MUST get a record in `docs/adr/`.
  [Record 1](../../docs/adr/0001-short-decision-records.md) has the form.
- A record is about a page long.
- An accepted record MUST NOT be changed, except for its status. A new record supersedes it.
- A plan follows the accepted records and links the ones it touches. To depart from one, the new
  record is written and accepted first.

**Why:** the code does not show the reason. Short records are read, and little in them can be wrong.

### IX. Works Offline

- Every feature of the application MUST work without a network connection. Reading a page, finding
  what to improve and redrawing the sentences all happen on the device.
- The application MUST NOT send photographs or results over a network.
- A step that needs a network, such as an installation or an update of data, MUST be separate from
  these features, and they MUST NOT wait for it.

**Why:** working offline is part of what the product is, and a dependency on an online service is
expensive to remove later.

## Product Scope

This is the outline of 2027-01-01. It will grow when the product is described in detail.

- **What it does:** Tenarai Shisho is an offline handwriting coach. A camera photographs a full page
  of handwritten sentences. The application reads the page, shows what to improve, and redraws the
  sentences as a model to copy.
- **Language:** Japanese first, at the JLPT levels N5 and N4, written with a brush pen or a pen.
  Polish may follow later. Nothing is built for it until a specification asks for it.
- **Where it runs:** on a Linux arm64 board, without a desktop session
  ([record 13](../../docs/adr/0013-boards-without-a-desktop.md)).
  [Record 4](../../docs/adr/0004-desktop-first.md) decides the other platforms.

What this outline does not say is open. It MUST be asked and then written in a specification, not
assumed.

## Development Workflow

- Features go through SpecKit: specification, plan, tasks, implementation.
  [Record 10](../../docs/adr/0010-speckit-with-project-templates.md) lists the checks at each step.
- A change that adds a component MUST meet
  [record 6](../../docs/adr/0006-apache-2-licence.md), which decides the allowed licences. This
  includes models, fonts and data.
- A document is updated in the same change as the behaviour it describes.
- Changes reach `main` as [record 11](../../docs/adr/0011-pull-requests-into-main.md) describes.
  Agents never push.

## Governance

**Authority.** When documents disagree, the first one in this list wins:

1. [README.md](../../README.md), which tells people what the project is
2. [AGENTS.md](../../AGENTS.md)
3. This constitution
4. The accepted records in `docs/adr/`
5. The build configuration
6. The feature documents in `specs/`

Current versions always come from the build configuration.

**Amendments.** Anyone can propose a change, and `/speckit-constitution` writes it. The repository
owner accepts it. The proposal says what changes, why, and which open features it affects.

**Versions.** The version has three numbers:

- MAJOR: a principle is removed, or changed so that work that followed it no longer does.
- MINOR: a principle or section is added, or its rules grow.
- PATCH: the wording is clearer, and the rules are the same.

**Compliance.** Each plan is compared with these principles in its Constitution Check, before the
research and again after the design. A plan that cannot meet one says so under Complexity Tracking,
with the reason and the simpler alternative that was rejected, and the repository owner decides. The
review at the end of each phase compares the change with this document.

**Version**: 1.1.0 | **Ratified**: 2027-01-01 | **Last Amended**: 2027-01-01
