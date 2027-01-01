# 3. Avalonia with CommunityToolkit.Mvvm

Status: accepted, 2027-01-01

## Decision

The user interface is built with Avalonia 12.2 or newer. View models use CommunityToolkit.Mvvm.

## Why

- We need one user interface for Windows, macOS and Linux, also on arm64 boards, and later for phones, tablets and the browser. Avalonia has packages for all of them.
- The toolkit generates the repetitive code of view models at compile time.

## Alternatives

None were compared. Both were the owner's choice at the start of the project.

## Consequences

- Avalonia fully supports only some systems. On Linux arm64 these are Ubuntu 25.x and Debian 13. Older versions get best effort, and other distributions only commercial support.
- Avalonia limits other choices, such as the version of the test framework ([record 5](0005-xunit-v3.md)).
- Avalonia's build package collects usage data in each build. The documented switch is the environment variable `AVALONIA_TELEMETRY_OPTOUT=1`, which no file in the repository can set for everyone. CI sets it, and the setup instructions tell contributors how. Avalonia ignores it when every Avalonia licence on the computer is a Community or trial licence.
- Our `.editorconfig` starts from Microsoft's default template and adds rules from [Avalonia](https://github.com/AvaloniaUI/Avalonia/blob/12.2.2/.editorconfig) and [CommunityToolkit](https://github.com/CommunityToolkit/dotnet/blob/v8.4.2/.editorconfig) that are useful for our project. We do not take over their files as they are.
- `Xaml.Behaviors.Avalonia`, a community package, is added only when a view needs it.
- **Confidence:** medium, because nothing was compared. Decide again if a platform we need is not supported.

## Facts, checked 2027-01-01

- [Avalonia 12.2.2](https://www.nuget.org/packages/Avalonia/12.2.2) is the newest stable version. It has the MIT licence and contains builds for `net8.0` and `net10.0`. Projects for `net11.0` use the second one.
- The same version exists for [Android](https://www.nuget.org/packages/Avalonia.Android/12.2.2), [iOS](https://www.nuget.org/packages/Avalonia.iOS/12.2.2) and the [browser](https://www.nuget.org/packages/Avalonia.Browser/12.2.2).
- Avalonia sorts systems into three support tiers. [Supported platforms](https://docs.avaloniaui.net/docs/supported-platforms)
- The usage data and its switch are described in the README of [Avalonia.BuildServices 12.0.0](https://www.nuget.org/packages/Avalonia.BuildServices/12.0.0).
- [CommunityToolkit.Mvvm 8.4.2](https://www.nuget.org/packages/CommunityToolkit.Mvvm/8.4.2) is the newest stable version. It has the MIT licence.
