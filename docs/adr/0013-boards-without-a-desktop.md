# 13. Boards without a desktop session

Status: accepted, 2027-01-01

## Decision

On a Linux arm64 board, the application runs without a desktop session, and Avalonia draws directly to the screen. Windows, macOS and Linux workstations keep the desktop version.

This replaces one point of [record 4](0004-desktop-first.md): that a board without a desktop session is not supported yet. The rest of record 4 stays.

## Why

- The board is where the product is meant to run, and nothing in the product outline needs a desktop there.
- A desktop session takes memory that the application can use.

## Alternatives

- **A desktop session on the board.** Avalonia supports this better, but it costs the memory.
- **Decide with the first feature for a board.** Until then, no specification could say how the board runs.

## Consequences

- Avalonia supports this less than the desktop version.
- View tests run without a screen, so they do not show whether a board draws correctly. That needs a run on a board.
- Not tested: .NET 11 on a board without a desktop session.
- **Confidence:** medium, because there is no application yet. Decide again if a specification needs something that only a desktop session offers.

## Facts, checked 2027-01-01

- Avalonia can run without a desktop session. [Embedded Linux](https://docs.avaloniaui.net/docs/platform-specific-guides/embedded-linux)
- Avalonia describes its support for each system. [Supported platforms](https://docs.avaloniaui.net/docs/supported-platforms)
- In our tests on a Linux arm64 board, Avalonia 12.2.2 with .NET 10 drew to the screen this way. Starting the board without a desktop session left more memory free.
