# 5. xUnit v3, below package version 4

Status: accepted, 2027-01-01

## Decision

Tests use xUnit v3 on Microsoft.Testing.Platform. Tests of views use Avalonia's headless platform. We reference the package `xunit.v3.mtp-v2` 3.2.2, and stay below version 4 until Avalonia accepts it.

## Why

- Views need tests that run without a screen, also in CI. Avalonia's headless platform does this, and its xUnit package sets the upper limit for the version.
- In version 3.2.2, the plain package `xunit.v3` brings version 1 of Microsoft.Testing.Platform, which xUnit dropped in 4.0. `xunit.v3.mtp-v2` brings version 2. Avalonia uses it for its own tests.

## Alternatives

- **Version 4 of the xUnit packages.** Newer, but Avalonia's package does not accept it.
- **NUnit.** Avalonia has a headless package for it too. Not compared.

## Consequences

- An automatic update of the `xunit.v3` packages to version 4 must be declined until the limit is gone.
- `global.json` selects Microsoft.Testing.Platform as the runner for `dotnet test`.
- Not tested: headless tests on Linux without a display, and on arm64.
- **Confidence:** high. Look at the limit again with each Avalonia update.

## Facts, checked 2027-01-01

- [Avalonia.Headless.XUnit 12.2.2](https://www.nuget.org/packages/Avalonia.Headless.XUnit/12.2.2) requires `xunit.v3.extensibility.core` from 3.2.2 to below 4.0.0. The newest `xunit.v3` is 4.0.4.
- xUnit has one package for each version of the platform. [xUnit and Microsoft.Testing.Platform](https://xunit.net/docs/getting-started/v3/microsoft-testing-platform)
- Avalonia's own tests use [`xunit.v3.mtp-v2`](https://github.com/AvaloniaUI/Avalonia/blob/12.2.2/build/XUnit.props). In our test on Windows with SDK 11.0.101, it ran together with Avalonia's headless package.
- The headless platform needs no display. [Headless platform](https://docs.avaloniaui.net/docs/concepts/headless/)
- The runner is selected in `global.json`. [dotnet test](https://learn.microsoft.com/dotnet/core/tools/dotnet-test)
- xUnit v3 has the Apache 2.0 licence.
