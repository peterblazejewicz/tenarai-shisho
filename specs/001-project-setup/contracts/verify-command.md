# Contract: the verification command

People, coding agents and the workflow on GitHub all use this command to check a change. The workflow also checks the lockfile of the actions, in a job of its own.

## Call

```shell
uv run tools/verify.py
```

- It works from any folder of the clone when the path to the script is right. It always checks the clone that contains the script.
- It has no options and reads no environment variable of its own.
- It changes no tracked file, except `tools/verify.py.lock` after a change in the script's header, which uv then updates. Build output goes to ignored folders.

## Output

One line for each check, in the order of the [data model](../data-model.md). Below a check that failed stands what the tool or the check reported.

```text
not run  C# format: there is no solution or project yet
not run  release build: there is no solution or project yet
not run  tests: there is no solution or project yet
passed   licences
passed   script quality
passed   script tests
failed   Git hooks
    Git does not use the hooks of this repository. Run:
    git config core.hooksPath "$(git rev-parse --show-toplevel)/.githooks"
passed   MCP servers
passed   SpecKit skills
passed   copied skills

6 passed, 1 failed, 3 not run
```

- The last line always has all three counts.
- A check that the command itself makes (7 to 10) says how to correct the mistake.

## Exit code

| Code | Meaning |
|---|---|
| 0 | No check failed. Checks that were not run do not change this, so read the last line |
| 1 | At least one check failed |

When uv cannot download Python or one of the tools, the command stops before the first check. It then prints uv's error instead of a report, and also ends with a code other than 0.
