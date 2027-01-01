# 10. SpecKit with our own templates and reviews

Status: accepted, 2027-01-01

## Decision

Features are built with SpecKit: specification, plan, tasks, implementation. We replace three of its templates and add fixed checks.

| When | Always | Offered |
|---|---|---|
| After a specification, clarification, plan or bug assessment | Fact-check in a fresh context | |
| Before the first edit | `cupid:guard` | |
| At the end of each phase | Verification, one independent review, one commit | |
| After the implementation or bug fix | Code review, then `cupid:review` | `good-readme:review`, `good-commit:review` |

The specification template asks for projects, platforms and input methods. The plan template contains our tools and folders. The tasks template makes tests mandatory. Setup and Foundational count as one phase.

## Why

- SpecKit's templates are general. Their examples are Python, web and mobile projects, and they treat tests as optional.
- Its hooks run only before and after a whole command, so nothing runs between the phases of an implementation. Problems are cheaper to fix at the end of each phase.
- A review by the agent that wrote the code misses what that agent misunderstood.

## Alternatives

- **The stock templates, with all rules in the constitution.** Works for the choice of libraries, but nothing would run a review at the end of each phase.
- **A SpecKit preset.** Can add to a stock template and replace commands, but needs its own package and manifest for three files.

## Consequences

- SpecKit's `speckit-tasks` skill still says that tests are optional, which contradicts our template. The constitution must require tests, and has to be written before the first feature.
- Each of our templates is a full copy. After a SpecKit update, changes to the stock template have to be carried over by hand.
- The templates name tools but no versions.
- User stories are built one after the other, so that each can be reviewed and committed alone.
- The specification names the affected projects. SpecKit's checklist may call that a technical detail. We keep it, because it shows early whether the domain or only the interface changes.
- The review agents are written for Claude Code. How Antigravity runs the same reviews is still open.
- Not tested yet: a complete run on a real feature.
- **Confidence:** medium until that run. Decide again after the first feature, or if carrying over template changes becomes a burden.

## Facts, checked 2027-01-01

- We use [SpecKit](https://github.com/github/spec-kit) 1.5.0. [Version 1.5.1](https://github.com/github/spec-kit/releases) is available and changes the header of the stock plan template.
- SpecKit looks for a template in `.specify/templates/overrides/` first. Confirmed for all three in a scratch copy.
- SpecKit's own checklist rejects technical details in a specification, so that template names no libraries.
