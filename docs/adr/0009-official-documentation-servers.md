# 9. Facts from official documentation servers

Status: accepted, 2027-01-01

## Decision

Agents check APIs, options and versions with three MCP servers that are configured in the repository: Microsoft Learn for .NET, Avalonia's own documentation server, and Context7 for other libraries.

We write our own Avalonia skills only together with the first features, when there is code to describe.

## Why

- Agents remember older versions, and Avalonia 12 and .NET 11 are newer than much of what they learned.
- When the servers are configured in the repository, everyone gets the same addresses.
- A skill written before the code would be a guess about our own style.

## Alternatives

- **Avalonia's DevTools server.** It inspects and controls the running application, but needs a paid licence. Anyone who has one can add it to their own settings.
- **Our own Avalonia skills from the start.** They would repeat the documentation and go stale.

## Consequences

- The servers are listed twice, in `.mcp.json` for Claude Code and in a file under `.agents/` for Antigravity. The verification command compares them.
- Each user still has to approve the servers.
- No key is written to these files. Context7 allows only few requests without a key.
- When a server is not available or refuses more requests, agents read the official website or the pinned package. When that fails too, they say what they could not check.
- **Confidence:** high. Decide again if a server needs a key, or is often unavailable.

## Facts, checked 2027-01-01

- All three servers answered without a key: `https://learn.microsoft.com/api/mcp`, `https://docs-mcp.avaloniaui.net/mcp` and `https://mcp.context7.com/mcp`.
- Without a key, Context7 has low limits and answers with error 429 above them. [Context7 API](https://context7.com/docs/api-guide)
- Avalonia's server offers documentation, an API lookup and expert rules. [Build MCP](https://docs.avaloniaui.net/tools/ai-tools/build-mcp)
- The DevTools server needs Avalonia Plus. [DevTools MCP](https://docs.avaloniaui.net/tools/developer-tools/mcp)
- Claude Code reads project servers from `.mcp.json`. [Claude Code MCP](https://code.claude.com/docs/en/mcp)
- Antigravity reads them from `.agents/mcp_config.json`. [Antigravity MCP](https://antigravity.google/docs/mcp). The documentation inside CLI 1.6.7 names only the user's own file and plugins. Not tested.
