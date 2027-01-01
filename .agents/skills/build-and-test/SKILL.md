---
name: build-and-test
description: Explains the verification command of this repository, how to read its report, and how to run a single test. Use when a change has to be built, tested or verified, before a commit, or when one of the checks fails.
---

# Build and test

## Verify a change

```shell
uv run tools/verify.py
```

It runs all checks: format, release build and tests of the application, licences, our own scripts and their tests, the Git hooks, and the setup for agents. It has no options. Run it before every commit.

## Read the report

- There is one line for each check: `passed`, `failed` or `not run`. Every check runs, also after another one failed.
- Below a failed check stands what the tool printed, or how to correct the mistake.
- The last line counts all three. The exit code is 1 when a check failed.
- `not run` appears only for the checks of the application, while there is neither a solution nor a project. It does not fail the command, but it also says nothing about the application. Say so when you report the result.
- An error from uv instead of a report means that it could not download Python or a tool.

The release build treats warnings as errors and starts from scratch each time. Use `dotnet build` while you work: it is faster and only shows warnings.

## Run a single test

A test of our scripts, by a part of its name:

```shell
uvx --python 3.14 --with-requirements tools/verify.py pytest tools -k test_format_mistake
```

Use `.githooks` instead of `tools` for the tests of the Git hooks.

A test of the application, once there is a test project. Give the full name with namespace and class:

```shell
dotnet test --project tests/TenaraiShisho.Core.Tests --filter-method "TenaraiShisho.Core.Tests.PageTests.ReadsOneLine"
```

`--filter-class` runs all tests of a class. `--filter` belongs to another test runner and does not work here.
