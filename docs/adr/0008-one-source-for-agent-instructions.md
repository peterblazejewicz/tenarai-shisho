# 8. One source of instructions for all coding agents

Status: accepted, 2027-01-01

## Decision

We work with Claude Code and Antigravity. Both read the same instructions:

- All rules are in the `AGENTS.md` at the root. There is no `AGENTS.md` in other folders, and no `CLAUDE.md`.
- Project skills are written in `.agents/skills/`. Each one has a small pass-through file in `.claude/skills/` that tells Claude Code to read the original.
- SpecKit's skills stay where SpecKit puts them, in `.claude/skills/`. Antigravity finds them through `.agents/skills.json`.

## Why

- Two copies of a rule drift apart, and then the result depends on which agent did the work.
- Antigravity does not read an `AGENTS.md` in a folder below the one it was started in. A rule in `src/AGENTS.md` would reach only Claude Code.

## Alternatives

- **An `AGENTS.md` for each folder.** Shorter files, but Antigravity misses them. It has its own rule files for that, which Claude Code does not read.
- **A `CLAUDE.md` that only imports `AGENTS.md`.** Also works for older versions of Claude Code and below a folder that has a `CLAUDE.md`. It is one more file to explain, so we add it only if someone needs it.
- **Symbolic links instead of pass-through files.** Git on Windows checks them out as plain text files unless they are switched on.
- **SpecKit's own Antigravity integration next to the Claude one.** SpecKit installs both only when forced, and then reports the error `unsafe-multi-install`. In a test, its `bug` extension reached only the Claude folder.
- **Claude Code only, Antigravity later.** Adding the second agent later would mean moving rules and skills.

## Consequences

- A new SpecKit skill has to be added to `.agents/skills.json` by name.
- The root `AGENTS.md` stays below 20 KB, so it has room only for rules that matter.
- If a folder above the clone has a `CLAUDE.md`, Claude Code reads that one instead. Each user then has to set **Project instructions** to `claude-md-and-agents-md` in `/config`. The same applies to a `CLAUDE.local.md`.
- Not tested: a full session in Antigravity with these files.
- **Confidence:** high for one source, medium for the details, because both tools change often. Decide again when the root file gets too long, or when both tools read rules for single folders in the same way.

## Facts, checked 2027-01-01

- Claude Code reads `AGENTS.md` from version 2.1.277, but by default not when a `CLAUDE.md` exists in the working directory or above it. [Memory](https://code.claude.com/docs/en/memory)
- Claude Code reads skills from `.claude/skills/`, not from `.agents/skills/`. [Skills](https://code.claude.com/docs/en/skills)
- Antigravity does not load rules from folders below the workspace folder. [Rules](https://antigravity.google/docs/rules)
- Antigravity cuts a rule file at 24,000 bytes, and `skills.json` has no wildcards. Source: the documentation in Antigravity CLI 1.6.7.
- Git for Windows needs Developer Mode or administrator rights for symbolic links. [Git for Windows](https://gitforwindows.org/symbolic-links)
