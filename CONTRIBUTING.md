# Contributing

Tenarai Shisho, an offline coach for Japanese handwriting, is just starting. There is no application to try yet.

## Report a problem or an idea

[Issues](https://github.com/peterblazejewicz/tenarai-shisho/issues) are welcome, for problems and for ideas. Everyone can read them, so please report a vulnerability privately, as [SECURITY.md](SECURITY.md) describes.

## Send a change

Pull requests from other people are not accepted until there is a first version. Until then, GitHub lets only collaborators open one. If you want to change something, please open an issue and describe it.

The rest of this page is for collaborators, and for anyone who wants to run the checks in a clone. If you only want to run the checks, install the tools, run the first command of step 1, and go to step 4.

## Set up a clone

You need:

- [Git](https://git-scm.com/)
- [uv](https://docs.astral.sh/uv/getting-started/installation/) 0.11.19 or newer, which runs our Python scripts. It downloads Python and the tools they need. An older uv may not know the Python version we use.
- [.NET 11 SDK](https://dotnet.microsoft.com/download/dotnet/11.0), in the version that [global.json](global.json) names or a newer 11.0 version

Clone the repository, and run the commands below in its folder.

### 1. Enable the Git hooks

```shell
git config core.hooksPath "$(git rev-parse --show-toplevel)/.githooks"
```

This repository is public. The hooks stop a commit or a push that contains something private, such as a local path, a private network address, a mail address or a key. Git does not enable them by itself, so every clone needs this once.

Your own mail address counts too, because every commit shows it. Use the no-reply address that [GitHub gives you](https://docs.github.com/en/account-and-profile/reference/email-addresses-reference#your-noreply-email-address) instead. You find it on GitHub under Settings, Emails. Set it for this clone:

```shell
git config user.email "ID+USERNAME@users.noreply.github.com"
```

### 2. Create your private list

The hooks also look for names that only you know are private, such as the names of your computers, networks and other projects. They read them from a file that Git never tracks. The file may be empty, but it has to exist, or the hooks block every commit.

On Linux and macOS, and in Git Bash:

```shell
touch .git/info/leak-denylist
```

In PowerShell:

```powershell
New-Item .git/info/leak-denylist
```

Write one name on each line. Each line is a Python regular expression, upper and lower case do not matter, and a line that starts with `#` is a comment. Put `\b` around a short name, as in `\bnas\b`, or it also matches inside other words. Save the file as UTF-8.

### 3. Switch off usage data

[Avalonia](https://avaloniaui.net/), the framework for our user interface, collects usage data when a project that uses it is built. To switch this off, set an environment variable once on your computer, before the first build:

- Windows: run `setx AVALONIA_TELEMETRY_OPTOUT 1`, then open a new terminal.
- Linux and macOS: add `export AVALONIA_TELEMETRY_OPTOUT=1` to the profile of your shell, then open a new terminal.

You do not need an Avalonia licence. If the only ones on your computer are Community or trial licences, Avalonia ignores this variable.

### 4. Check that everything works

```shell
uv run tools/verify.py
```

The first run downloads the tools. The last line has to say `0 failed`. Three checks are not run, because there is no application yet. If a check fails, the lines below its name say what is wrong. The command also checks that the hooks are enabled, but not your mail address or steps 2 and 3.

### 5. Install the plugins for Claude Code

Skip this step if you do not use [Claude Code](https://code.claude.com/docs). The rules for coding agents are in [AGENTS.md](AGENTS.md), and the plugins help an agent to follow them.

Start `claude` once in the folder and confirm that you trust it. This tells Claude Code where the plugins come from, and lets it use the three documentation servers in [.mcp.json](.mcp.json). Leave Claude Code with `/exit`, and run:

```shell
claude plugin install cupid@blazejewicz --scope project
claude plugin install good-commit@blazejewicz --scope project
claude plugin install good-readme@blazejewicz --scope project
claude plugin install dotnet@dotnet-agent-skills --scope project
claude plugin install dotnet11@dotnet-agent-skills --scope project
claude plugin install dotnet-test@dotnet-agent-skills --scope project
claude plugin install microsoft-docs@claude-plugins-official --scope project
```

Antigravity, another coding agent, reads the same rules, but its plugins are not set up for this project yet.

## Make a change

1. Create a branch. Changes reach `main` only through a pull request.
2. Run `uv run tools/verify.py` before every commit. No check may fail.
3. Write the titles of commits and pull requests as [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/): `type(scope): change`, for example `docs: explain the private list`.
   - The types are `feat`, `fix`, `docs`, `test`, `refactor`, `perf`, `build`, `ci` and `chore`.
   - The scope is optional and names a part of the project, such as `core` or `app`.
   - A breaking change gets a `!` before the colon.
4. In the pull request, say what changes and why, and which checks were not run.
5. Check your text and pictures for private details before you send them. The hooks see neither what you type on GitHub nor what a picture shows.
