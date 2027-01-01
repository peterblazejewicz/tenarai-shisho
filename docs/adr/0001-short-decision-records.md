# 1. Short decision records

Status: accepted, 2027-01-01

## Decision

A decision that shapes the project gets one file in `docs/adr/`. It is about a page at most: the decision first, then the reason, the alternatives, the consequences, and the facts it rests on. An accepted record is not changed. A new record supersedes it.

Write one when a decision is expensive to undo, affects more than one feature, or picks between real alternatives. Examples are a platform, a framework, a licence, the project structure or a way of working.

Do not write one for a later version update, for a choice that concerns one feature (that stays in its plan), or when there is no reason or rejected alternative to record.

## Why

- The code shows what was decided, but not why, or what was rejected.
- A document that describes the present must be kept true, and facts such as "the newest version" go stale in it. A dated record says what was true on that day, and stays right.
- Records are short because long ones are not read, and every extra sentence is one more that can be wrong.

## Form

- The file name is a number and the decision: `0002-dotnet-11.md`. Numbers are not reused.
- The status is `proposed`, `accepted`, or `superseded by` with a link. After acceptance, only this line changes.
- "Why" includes the problem that made the decision necessary.
- "Consequences" includes the bad ones. It ends with how sure we are, and what would make us decide again.
- Each fact has a link to its source or says how we tested it. The facts section gives the date.
- Say so when no alternative was compared, or when something was not tested.
- Other documents link to a record and do not repeat it. A record may name the version that was chosen on its date. Current versions are in the build files.

## Alternatives

- **One setup document for everything.** We had this for a day. It mixed decisions, reasons, facts and instructions, and each had a different lifetime.
- **A longer template with rated options.** More complete, but slower to write and to read.

## Consequences

- Someone has to notice that a decision was made, and write it down.
- The history of one decision can be spread over several records.
- **Confidence:** high. Decide again if records are not written, or not read.

## References

- [Architecture Decision Record](https://martinfowler.com/bliki/ArchitectureDecisionRecord.html), Martin Fowler, 2026
- [Documenting Architecture Decisions](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions), Michael Nygard, 2011
