# 6. Apache 2.0, with GPL only in separate programs

Status: accepted, 2027-01-01

## Decision

Our own code has the Apache 2.0 licence from the first commit. Components must fit this table:

| Licence of a component | Allowed | Condition |
|---|---|---|
| MIT, BSD, Apache 2.0 | Yes | Ship the copyright notices and licence texts, and for Apache 2.0 the NOTICE file |
| MPL 2.0 | Yes | Its files stay under MPL. Tell users where to get their source, also when we did not change them |
| LGPL | Ask first | Users must be able to replace or relink the library. That is hard when we ship one native file, as with ahead-of-time compilation |
| GPL and AGPL | Ask first, and only as a separate program | Use a simple, documented interface between two processes, and never link it. If we ship the program, we also ship its source and licence |
| CC BY | Data, text, images and audio | Name the creator, the source and the licence with a link, and say what we changed |
| CC BY-SA | Data in its own files | As for CC BY. A database that we edit or merge becomes CC BY-SA as a whole |
| CC BY-NC and other non-commercial terms | No | Not open source |
| SIL Open Font License | Yes | Ship the copyright notice and licence text. A reduced or converted font needs a new name if the font reserves its name |

## Why

- Without a licence, nobody else may copy, change or distribute the code.
- Apache 2.0 lets everyone use the code, and includes a patent licence.
- The licence of our code and those of the components are separate questions, so the list of components does not have to be final first.
- Most of the usual sources for Japanese are CC BY-SA. Our code can keep its own licence as long as that data stays separate from it.

## Alternatives

- **GPL for the whole application.** Would allow GPL 3.0 libraries, but also bind everyone who builds on our code.
- **Decide later.** Nobody could use or contribute to the code until then.

## Consequences

- Third-party data stays in its own files and is never compiled into source code.
- An application that uses EDRDG's dictionary data must name the source on a screen such as "About", and must have a way to update the data.
- A component gets its row in `THIRD-PARTY-NOTICES.md` in the commit that adds it. `REUSE.toml` maps files to licences.
- Models and voices follow the same table. They are downloaded, not committed.
- We can publish later versions of our own code under other terms. Published versions stay Apache 2.0.
- Still open: releases through app stores. GPL programs, LGPL libraries and Creative Commons data may not be allowed there.
- **Confidence:** high for our own code, medium for the table. It is a technical reading, not legal advice. Decide again before the first store release.

## Facts, checked 2027-01-01

- Apache 2.0 code can go into a GPL 3.0 work, but not the other way round. [Apache on GPL compatibility](https://www.apache.org/licenses/GPL-compatibility.html)
- Two processes are normally separate programs, but not if they exchange complex internal data. [GPL FAQ, archived 2026-12-24](https://web.archive.org/web/20261224061503/https://www.gnu.org/licenses/gpl-faq.html#MereAggregation)
- MPL code can be linked into other software; its source must stay available. [MPL FAQ](https://www.mozilla.org/en-US/MPL/2.0/FAQ/)
- Creative Commons advises against its licences for software, and they do not allow copy protection on the material. [Creative Commons FAQ](https://creativecommons.org/faq/)
- The EDRDG dictionary files, KANJIDIC2 among them, are CC BY-SA 4.0, with the extra conditions above. [EDRDG licence](https://www.edrdg.org/edrdg/licence.html)
- The KanjiVG stroke data is CC BY-SA 3.0. [KanjiVG](https://kanjivg.tagaini.net/)
- Tatoeba sentences are CC BY 2.0 FR, and some also CC0. Each contributor chooses the licence of their audio; without one, it may not be reused. [Tatoeba](https://tatoeba.org/en/downloads)
- [SIL Open Font License](https://openfontlicense.org/open-font-license-official-text/), [REUSE](https://reuse.software/)
