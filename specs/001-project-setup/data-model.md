# Data model: Project setup before the first application code

Nothing is stored. These are the things that the verification command works with.

## Check

| Field | Values | Rule |
|---|---|---|
| name | one of the ten below | Fixed. The report always lists all ten, in this order |
| result | `passed`, `failed`, `not run` | `not run` only for 1 to 3 |
| detail | text | Required for `failed` and `not run`. For a failed tool, its own output |

| # | Name | Passes when |
|---|---|---|
| 1 | `C# format` | no C# file would change |
| 2 | `release build` | the solution builds from scratch without a warning |
| 3 | `tests` | at least one test was found, and all pass |
| 4 | `licences` | every file has licence information, and each licence text is there |
| 5 | `script quality` | format, lint and types of `.githooks` and `tools` are right. All three run, also when one fails |
| 6 | `script tests` | the tests in `.githooks` and `tools` pass |
| 7 | `Git hooks` | Git uses the `.githooks` folder of this repository |
| 8 | `MCP servers` | `.mcp.json` and `.agents/mcp_config.json` have the same names with the same addresses |
| 9 | `SpecKit skills` | every folder `.claude/skills/speckit-*` is listed in `.agents/skills.json` |
| 10 | `copied skills` | every file in `.agents/vendored-skills.json` exists and has the recorded SHA-256 hash |

The result of one check never changes another one:

```text
neither solution nor project  →  not run   (1 to 3 only)
a project but no solution  →  failed   (1 to 3 only)
could not start, or found a mistake  →  failed
otherwise  →  passed
```

## Report

The list of the ten checks and a count for each result. The command succeeds when the count of `failed` is zero. Its form is in [contracts/verify-command.md](contracts/verify-command.md).

## Files that the command reads

| File | Read for |
|---|---|
| `.mcp.json`, `.agents/mcp_config.json` | 8: `mcpServers`, each name with its `url` |
| `.agents/skills.json` | 9: `entries[].include_only` where `path` is `.claude/skills` |
| `.agents/vendored-skills.json` | 10: `files`, each path below `.agents/` with its hash |

It never opens `.git/info/leak-denylist`.
