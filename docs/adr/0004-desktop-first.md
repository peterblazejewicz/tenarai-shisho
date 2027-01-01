# 4. Desktop first, ready for other platforms

Status: accepted, 2027-01-01. Boards without a desktop session: superseded by [record 13](0013-boards-without-a-desktop.md)

## Decision

We build only the desktop application at first, for Windows, macOS and Linux. Linux arm64 boards are included when they run a desktop session. A board without one is not supported yet.

The code is split so that Android, iOS, iPadOS and the browser can be added later:

- `TenaraiShisho.Core` holds the domain. It never references Avalonia.
- `TenaraiShisho.App` holds the application class, views, view models and the main window, as in Avalonia's cross-platform template. Only `App.axaml.cs` and the main window know about the desktop.
- `TenaraiShisho.Desktop` is only the entry point. Each later platform gets an entry point next to it.

## Why

The application is used on a workstation and on boards first. Mobile and browser support is likely later, and a few rules now cost far less than a rewrite then.

## Alternatives

- **Desktop only.** Simpler, but file access and windows would spread through the views.
- **All platforms from the start.** A build of the whole solution would need the Android, iOS and WebAssembly workloads, and a Mac for iOS, for applications that nobody uses yet.
- **Boards without a desktop session.** Avalonia can draw directly to the screen there, but without windows, file dialogs or a Japanese input method. We would need our own on-screen keyboard.

## Consequences

- **Views.** The main view is a `UserControl`, and the desktop window only hosts it. Mobile and browser applications have a single view. Android can create it more than once, so a view and its view model must allow that.
- **Layout.** Layouts work with touch and pen as well as a mouse, and at tablet size. Nothing depends only on hovering or a right click.
- **Platform services.** File dialogs, the clipboard and links go through Avalonia's own services. `App` does not use file paths, processes or audio directly. The first feature that needs one puts it behind an interface that the entry point fills in.
- **Early warnings.** `Core` and `App` are marked as compatible with ahead-of-time compilation, and list the browser, Android and iOS as supported platforms. The compiler then warns about some C# code, but not about file access or XAML. Only a trimmed publish finds problems in XAML. We do not use the template's `ViewLocator`, which relies on reflection.
- **Japanese text.** `InvariantGlobalization` stays off, and the application checks at start that normalization works, because an environment variable can override the project setting. Without normalization, equal Japanese texts can compare as different, and no error appears.
- **Font.** A font with Japanese characters ships with `App`, and every entry point registers it. Otherwise Avalonia uses a system font, which may be missing or show Chinese forms.
- **Solution.** All projects are in one solution. When the first mobile or browser project is added, a solution filter keeps the desktop build free of its workloads.
- Not tested: a trimmed publish, and Japanese text input on a board.
- **Confidence:** high for the split, medium for the details of platforms we have not built for. Decide again when the first of them is added, or when a board has to work without a desktop session.

## Facts, checked 2027-01-01

- iOS and the browser have a single view. Android asks for a new one for each activity. [Application lifetimes](https://docs.avaloniaui.net/docs/fundamentals/application-lifetimes)
- On Linux without a desktop there is no window manager, only a single view. [Embedded Linux](https://docs.avaloniaui.net/docs/platform-specific-guides/embedded-linux)
- In invariant mode, .NET does not normalize Japanese text. We tested this with SDK 11.0.101: か followed by a combining voiced mark stayed two characters, and `DOTNET_SYSTEM_GLOBALIZATION_INVARIANT` overrode the project setting. [.NET design document](https://github.com/dotnet/runtime/blob/main/docs/design/features/globalization-invariant-mode.md)
- A font file must be included as an `AvaloniaResource`. [Custom fonts](https://docs.avaloniaui.net/docs/styling/custom-fonts)
- Native ahead-of-time compilation limits what code can do at run time. [Native AOT](https://learn.microsoft.com/dotnet/core/deploying/native-aot/)
- A solution filter for a `.slnx` file built only the listed project in our test.
