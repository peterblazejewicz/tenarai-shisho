# 14. Scripts in Python, run through uv

Status: accepted, 2027-01-01

## Decision

Our own scripts for building and checking are written in Python and run through uv. The first one is the verification command. A script names the Python version and the packages it needs in its own header.

This is about tools for the repository. The application stays on .NET ([record 2](0002-dotnet-11.md)).

## Why

- Every clone already needs uv, because the Git hooks are a Python script ([record 7](0007-git-hooks-against-leaks.md)). There is nothing new to install.
- A Python script also runs when the .NET build is broken, and then a check is needed most.
- The checker for our licence information, the REUSE tool, is a Python program that uv can run.

## Alternatives

- **C# single-file programs**, started with `dotnet run --file`. The same language as the application, and `dotnet format` covers them. But they depend on the .NET setup that they check, and the hooks would stay in Python.
- **PowerShell or shell scripts.** Not compared.

## Consequences

- Someone who knows only C# has to read Python to change a check.
- uv keeps the packages of each script apart, and nothing goes into the system Python. The first run may download Python and packages.
- The REUSE tool is partly under GPL 3.0. We only start it as a separate program. We do not ship it, import it or copy its code. This fits [record 6](0006-apache-2-licence.md).
- SpecKit's scripts stay as SpecKit installed them.
- Still open: whether our scripts get a formatter and a type checker. Decide this with the verification command.
- **Confidence:** high. Decide again if a check needs something that only .NET offers.

## Facts, checked 2027-01-01

- uv reads the Python version and the packages from the header of a script, and runs it in its own environment. [Running scripts](https://docs.astral.sh/uv/guides/scripts/)
- .NET 11 runs and formats single C# files without a project. [File-based apps](https://learn.microsoft.com/dotnet/core/sdk/file-based-apps)
- [REUSE tool 6.3.0](https://pypi.org/project/reuse/) names GPL 3.0 or later among its licences. In our test on Windows, `uvx --from 'reuse[charset-normalizer]' reuse lint` passed for this repository. Without the addition in brackets, it did not start there.
