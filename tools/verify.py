# /// script
# requires-python = "==3.14.2"
# dependencies = [
#     "pytest==9.2.0",
#     "pytest-xdist==3.9.0",
#     "reuse[charset-normalizer]==6.3.0",
#     "ruff==0.17.8",
#     "ty==1.5.0",
# ]
# ///
"""Checks the whole repository and reports each check as passed, failed or not run.

Run with: uv run tools/verify.py

It has no options, so that no check can be left out. The tools in the header above are started as
separate programs. After a change there, uv updates verify.py.lock.
"""

import json
import os
import subprocess
import sys
from collections import Counter
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = [".githooks", "tools"]
PYTHON_TOOL = [sys.executable, "-m"]
ENABLE_HOOKS = 'git config core.hooksPath "$(git rev-parse --show-toplevel)/.githooks"'


def outcome(problems):
    return ("failed", "\n".join(problems)) if problems else ("passed", "")


def run(root, *command, start=()):
    """Run a program. Return what it printed if it failed, else nothing."""
    shown = " ".join(command)
    try:
        done = subprocess.run(
            [*start, *command],
            cwd=root,
            env=os.environ | {"PYTHONIOENCODING": "utf-8"},
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            encoding="utf-8",
            errors="replace",
            check=False,
        )
    except OSError as error:
        return [f"{shown}: {error}"]
    if done.returncode == 0:
        return []
    return [f"{shown}: exit code {done.returncode}", done.stdout.strip()]


def git(root, *args):
    done = subprocess.run(
        ["git", *args], cwd=root, capture_output=True, encoding="utf-8", check=False
    )
    if done.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)}: {done.stderr.strip()}")
    return done.stdout


def read_json(root, name):
    try:
        return json.loads((root / name).read_text("utf-8"))
    except ValueError as error:
        raise ValueError(f"{name}: {error}") from error


def dotnet(root, *args):
    # New files count before they are added to Git, and ignored ones do not.
    options = ["-z", "--cached", "--others", "--exclude-standard"]
    patterns = ["*.slnx", "*.sln", "*.csproj"]
    files = git(root, "ls-files", *options, "--", *patterns).split("\0")[:-1]
    if not files:
        return "not run", "there is no solution or project yet"
    if all(name.endswith(".csproj") for name in files):
        # Without this, dotnet would accept a project in the root folder.
        return "failed", f"there is no solution for {', '.join(files)}"
    return outcome(run(root, "dotnet", *args))


def csharp_format(root):
    return dotnet(root, "format", "--verify-no-changes")


def release_build(root):
    # A build that skips unchanged code also skips the warnings in the markup of a view.
    return dotnet(root, "build", "-c", "Release", "--no-incremental")


def application_tests(root):
    return dotnet(root, "test", "-c", "Release")


def licences(root):
    return outcome(run(root, "reuse", "lint", start=PYTHON_TOOL))


def script_quality(root):
    return outcome(
        run(root, "ruff", "format", "--check", *SCRIPTS, start=PYTHON_TOOL)
        + run(root, "ruff", "check", *SCRIPTS, start=PYTHON_TOOL)
        + run(root, "ty", "check", *SCRIPTS, start=PYTHON_TOOL)
    )


def script_tests(root):
    """By default all pytest runs share a folder. On Windows, cleaning it up can then fail."""
    with TemporaryDirectory(ignore_cleanup_errors=True) as folder:
        pytest = ["pytest", "-n", "auto", f"--basetemp={folder}/pytest"]
        return outcome(run(root, *pytest, *SCRIPTS, start=PYTHON_TOOL))


def git_hooks(root):
    """A Git worktree may use the hooks of the clone that it belongs to."""
    enabled = (root / git(root, "rev-parse", "--git-path", "hooks").strip()).resolve()
    worktrees = [
        Path(line.removeprefix("worktree "))
        for line in git(root, "worktree", "list", "--porcelain").splitlines()
        if line.startswith("worktree ")
    ]
    ours = [(path / ".githooks").resolve() for path in worktrees]
    if enabled in ours and enabled.is_dir():
        return outcome([])
    return outcome(
        ["Git does not use the hooks of this repository. Run:", ENABLE_HOOKS]
    )


def mcp_servers(root):
    first, second = ".mcp.json", ".agents/mcp_config.json"
    claude = read_json(root, first)["mcpServers"]
    antigravity = read_json(root, second)["mcpServers"]
    problems = []
    for name in sorted({*claude, *antigravity}):
        one = claude[name]["url"] if name in claude else "missing"
        other = antigravity[name]["url"] if name in antigravity else "missing"
        if one != other:
            problems.append(
                f"{name}: {one} in {first}, {other} in {second}. Make them the same."
            )
    return outcome(problems)


def speckit_skills(root):
    folder, file = ".claude/skills", ".agents/skills.json"
    listed = {
        name
        for entry in read_json(root, file)["entries"]
        if entry["path"] == folder
        for name in entry["include_only"]
    }
    skills = {path.name for path in (root / folder).glob("speckit-*")}
    return outcome(
        [f"Add {name} to include_only in {file}." for name in sorted(skills - listed)]
    )


def copied_skills(root):
    file = ".agents/vendored-skills.json"
    problems = []
    for skill in read_json(root, file).values():
        for name, recorded in skill["files"].items():
            path = root / ".agents" / name
            if not path.is_file():
                problem = "is missing"
            elif sha256(path.read_bytes()).hexdigest() != recorded:
                problem = "was changed"
            else:
                continue
            problems.append(
                f".agents/{name} {problem}. Restore it with Git, or after an update "
                f"write its new SHA-256 hash to {file}."
            )
    return outcome(problems)


CHECKS = {
    "C# format": csharp_format,
    "release build": release_build,
    "tests": application_tests,
    "licences": licences,
    "script quality": script_quality,
    "script tests": script_tests,
    "Git hooks": git_hooks,
    "MCP servers": mcp_servers,
    "SpecKit skills": speckit_skills,
    "copied skills": copied_skills,
}


def main():
    counts = Counter()
    for name, check in CHECKS.items():
        try:
            result, detail = check(ROOT)
        except Exception as error:  # noqa: BLE001 - whatever stops a check fails it
            result, detail = "failed", f"{type(error).__name__}: {error}"
        counts[result] += 1
        if result == "not run":
            print(f"{result:<8} {name}: {detail}", flush=True)
        else:
            print(f"{result:<8} {name}", flush=True)
            for line in detail.splitlines():
                print(f"    {line}")
    print(
        f"\n{counts['passed']} passed, {counts['failed']} failed, "
        f"{counts['not run']} not run"
    )
    return 1 if counts["failed"] else 0


if __name__ == "__main__":
    # A console that cannot show a character gets an escape sequence instead of an error.
    sys.stdout.reconfigure(errors="backslashreplace")  # ty: ignore[missing-union-attribute]
    sys.exit(main())
