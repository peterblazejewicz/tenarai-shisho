"""Runs the verification command, or one of its checks, in small throwaway repositories.

Run with: uvx --python 3.14 --with-requirements tools/verify.py pytest -n auto tools
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
from hashlib import sha256
from pathlib import Path

import pytest
import verify

ROOT = Path(__file__).parents[1]
ENABLE_HOOKS = 'git config core.hooksPath "$(git rev-parse --show-toplevel)/.githooks"'
NAMES = [
    "C# format",
    "release build",
    "tests",
    "licences",
    "script quality",
    "script tests",
    "Git hooks",
    "MCP servers",
    "SpecKit skills",
    "copied skills",
]
PASSED = ("passed", "")

SERVERS = {"docs": {"url": "https://docs.example/mcp"}}
SKILL = "Read the change.\n"
FILES = {
    ".githooks/test_hook.py": "def test_hook():\n    assert True\n",
    "tools/test_tool.py": "def test_tool():\n    assert True\n",
    ".mcp.json": {"mcpServers": SERVERS},
    ".agents/mcp_config.json": {"mcpServers": SERVERS},
    ".agents/skills.json": {
        "entries": [
            {"path": ".claude/skills", "include_only": ["speckit-plan"]},
            {"path": "other", "include_only": ["speckit-new"]},
        ]
    },
    ".claude/skills/speckit-plan/SKILL.md": "Plan.\n",
    ".claude/skills/other/SKILL.md": "Not from SpecKit.\n",
    ".agents/skills/review/SKILL.md": SKILL,
    ".agents/vendored-skills.json": {
        "review": {
            "files": {"skills/review/SKILL.md": sha256(SKILL.encode()).hexdigest()}
        }
    },
    "LICENSES/MIT.txt": "MIT\n",
    "REUSE.toml": """version = 1

[[annotations]]
path = [".*", ".*/**", "tools/**", "global.json"]
SPDX-FileCopyrightText = "2027 Test"
SPDX-License-Identifier = "MIT"
""",
}

PROJECT = """<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <TargetFramework>net11.0</TargetFramework>
    {settings}
  </PropertyGroup>
</Project>
"""
SOLUTION = '<Solution><Project Path="src/Small/Small.csproj" /></Solution>\n'
CODE = """namespace Small;

public class Counter
{{
    public int Next(int value)
    {{
        {line}
        return value + 1;
    }}
}}
"""


@pytest.fixture(autouse=True)
def clean_environment(monkeypatch):
    for name in list(os.environ):
        if name.startswith(("GIT_", "PYTHON")):
            monkeypatch.delenv(name)
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", os.devnull)
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    monkeypatch.setenv("DOTNET_CLI_UI_LANGUAGE", "en")
    monkeypatch.setenv("PYTEST_XDIST_AUTO_NUM_WORKERS", "1")


@pytest.fixture
def repo(tmp_path):
    path = tmp_path / "small dépôt"
    for name, content in FILES.items():
        write(path, name, content)
    shutil.copy(ROOT / "global.json", path)
    git(path, "init", "-q", "-b", "main")
    git(path, "config", "user.name", "Test")
    git(path, "config", "user.email", "test@users.noreply.github.com")
    git(path, "config", "core.hooksPath", (path / ".githooks").as_posix())
    return path


def write(repo, name, content):
    path = repo / name
    path.parent.mkdir(parents=True, exist_ok=True)
    text = content if isinstance(content, str) else json.dumps(content)
    path.write_text(text, encoding="utf-8", newline="\n")


def git(repo, *args):
    subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True)


def add_library(repo, line="value++;", settings=""):
    write(repo, "Small.slnx", SOLUTION)
    write(repo, "src/Small/Small.csproj", PROJECT.format(settings=settings))
    write(repo, "src/Small/Counter.cs", CODE.format(line=line))


def run_command(repo, **env):
    """Copy the command into the repository and start it from the folder above."""
    shutil.copy(ROOT / "tools/verify.py", repo / "tools")
    return subprocess.run(
        [sys.executable, repo / "tools/verify.py"],
        cwd=repo.parent,
        env=os.environ | env,
        capture_output=True,
        encoding="utf-8",
        errors="backslashreplace",
        check=False,
    )


def assert_failed(outcome, *expected):
    result, detail = outcome
    assert result == "failed"
    for text in expected:
        assert text in detail


# The report


def test_correct_repository(repo):
    result = run_command(repo)
    reason = ": there is no solution or project yet"
    assert result.stdout.splitlines() == [
        *(f"not run  {name}{reason}" for name in NAMES[:3]),
        *(f"passed   {name}" for name in NAMES[3:]),
        "",
        "7 passed, 0 failed, 3 not run",
    ]
    assert result.returncode == 0


def test_check_that_fails_does_not_stop_the_others(monkeypatch, capsys):
    def broken(root):
        raise ValueError("the list cannot be read")

    checks = {
        "one": lambda root: ("not run", "nothing to check"),
        "two": broken,
        "three": lambda root: ("failed", "first line\nsecond line"),
        "four": lambda root: ("passed", ""),
    }
    monkeypatch.setattr(verify, "CHECKS", checks)
    assert verify.main() == 1
    assert capsys.readouterr().out == (
        "not run  one: nothing to check\n"
        "failed   two\n"
        "    ValueError: the list cannot be read\n"
        "failed   three\n"
        "    first line\n"
        "    second line\n"
        "passed   four\n"
        "\n"
        "1 passed, 2 failed, 1 not run\n"
    )


def test_console_that_cannot_show_japanese(repo):
    write(repo, ".mcp.json", {"mcpServers": SERVERS | {"日本語": {"url": "x"}}})
    result = run_command(repo, PYTHONIOENCODING="ascii")
    assert "failed   MCP servers\n" in result.stdout
    assert result.stdout.endswith("\n6 passed, 1 failed, 3 not run\n")
    assert result.returncode == 1


def test_worktree_checks_its_own_files(repo):
    git(repo, "add", ".")
    git(repo, "commit", "-m", "Add files")
    git(repo, "worktree", "add", "../other")
    other = repo.parent / "other"
    write(other, ".mcp.json", {"mcpServers": {}})
    result = run_command(other)
    assert "failed   MCP servers\n" in result.stdout
    assert result.stdout.endswith("\n6 passed, 1 failed, 3 not run\n")


# C# format, release build, tests


@pytest.fixture(params=["csharp_format", "release_build", "application_tests"])
def dotnet_check(request):
    return getattr(verify, request.param)


def test_ignored_project_does_not_count(repo, dotnet_check):
    write(repo, ".gitignore", "src/\n")
    write(repo, "src/Small/Small.csproj", PROJECT)
    assert dotnet_check(repo) == ("not run", "there is no solution or project yet")


@pytest.mark.parametrize("name", ["src/Small/Small.csproj", "Small.csproj"])
def test_new_project_without_a_solution(repo, dotnet_check, name):
    write(repo, name, PROJECT.format(settings=""))
    assert_failed(dotnet_check(repo), "no solution")


def test_git_that_fails_is_not_an_empty_repository(tmp_path, dotnet_check):
    with pytest.raises(RuntimeError, match="^git ls-files .*not a git repository"):
        dotnet_check(tmp_path)


def test_committed_solution_without_a_project(repo, dotnet_check):
    write(repo, "Small.sln", "")
    git(repo, "add", ".")
    result, _ = dotnet_check(repo)
    assert result != "not run"


def test_missing_dotnet(repo, dotnet_check, monkeypatch):
    run = subprocess.run

    def run_without_dotnet(command, **options):
        if command[0] == "dotnet":
            command = ["dotnet-that-is-not-there", *command[1:]]
        return run(command, **options)

    add_library(repo)
    monkeypatch.setattr(subprocess, "run", run_without_dotnet)
    assert_failed(dotnet_check(repo), "dotnet")


def test_correct_library(repo):
    add_library(repo)
    assert verify.csharp_format(repo) == PASSED
    assert verify.release_build(repo) == PASSED


def test_format_mistake(repo):
    add_library(repo, line="    value++;")
    assert_failed(verify.csharp_format(repo), "Counter.cs", "WHITESPACE")


def test_compile_error(repo):
    add_library(repo, line='value = "one";')
    assert_failed(verify.release_build(repo), "Counter.cs", "CS0029")


def test_release_build_starts_from_scratch(repo):
    # With this setting alone, a second build of unchanged code skips the compiler and passes.
    setting = """<MSBuildTreatWarningsAsErrors Condition="'$(Configuration)' == 'Release'">
      true</MSBuildTreatWarningsAsErrors>"""
    add_library(repo, line="int unused = 1;", settings=setting)
    assert_failed(verify.release_build(repo), "CS0219")
    assert_failed(verify.release_build(repo), "CS0219")


def test_solution_without_tests(repo):
    add_library(repo)
    assert_failed(
        verify.application_tests(repo),
        "dotnet test -c Release: ",
        "No test projects were found",
    )


# Licences, script quality, script tests


def test_file_without_licence(repo):
    write(repo, "メモ.txt", "x\n")
    assert_failed(verify.licences(repo), "メモ.txt")


SCRIPT_MISTAKES = "import os\n\nvalue: int = 'one'\n"
FOLDER_TEST = """def test_folder(tmp_path):
    with open("folders.txt", "a", encoding="utf-8") as file:
        file.write(f"{tmp_path}\\n")
"""
FAILING_TEST = "def test_wrong():\n    assert 1 == 2\n"


@pytest.mark.parametrize("folder", [".githooks", "tools"])
def test_script_with_mistakes(repo, folder):
    write(repo, f"{folder}/wrong.py", SCRIPT_MISTAKES)
    assert_failed(
        verify.script_quality(repo),
        "would be reformatted",
        "F401",
        "invalid-assignment",
    )


@pytest.mark.parametrize("folder", [".githooks", "tools"])
def test_failing_script_test(repo, folder):
    write(repo, f"{folder}/test_wrong.py", FAILING_TEST)
    assert_failed(verify.script_tests(repo), "test_wrong")


def test_script_tests_do_not_share_their_temporary_folder(repo):
    write(repo, "tools/test_folder.py", FOLDER_TEST)
    assert verify.script_tests(repo) == PASSED
    assert verify.script_tests(repo) == PASSED
    first, second = (repo / "folders.txt").read_text(encoding="utf-8").splitlines()
    assert first != second
    assert "pytest-of-" not in first


def test_file_in_use_after_the_script_tests(repo, tmp_path, monkeypatch):
    """A build server can keep running after a test. Windows does not delete its files."""
    monkeypatch.setattr(tempfile, "tempdir", str(tmp_path))
    used = []

    def run(root, *command, start):
        folder = next(tmp_path.glob("tmp*"))
        used.append((folder / "used.txt").open("w"))
        return []

    monkeypatch.setattr(verify, "run", run)
    assert verify.script_tests(repo) == PASSED
    used[0].close()


def test_speckit_scripts_are_left_out(repo):
    write(repo, ".specify/scripts/wrong.py", SCRIPT_MISTAKES)
    write(repo, ".specify/scripts/test_wrong.py", FAILING_TEST)
    assert verify.script_quality(repo) == PASSED
    assert verify.script_tests(repo) == PASSED


# Git hooks


def test_hooks_not_enabled(repo):
    git(repo, "config", "--unset", "core.hooksPath")
    assert_failed(verify.git_hooks(repo), ENABLE_HOOKS)


def test_hooks_of_another_folder(repo):
    (repo / "other/.githooks").mkdir(parents=True)
    git(repo, "config", "core.hooksPath", (repo / "other/.githooks").as_posix())
    assert_failed(verify.git_hooks(repo), ENABLE_HOOKS)


def test_hooks_folder_is_missing(repo):
    shutil.rmtree(repo / ".githooks")
    assert_failed(verify.git_hooks(repo), ENABLE_HOOKS)


@pytest.mark.parametrize("path", [None, ".githooks"])
def test_hooks_enabled(repo, path):
    if path:
        git(repo, "config", "core.hooksPath", path)
    git(repo, "add", ".")
    git(repo, "commit", "-m", "Add files")
    git(repo, "worktree", "add", "../other")
    assert verify.git_hooks(repo) == PASSED
    assert verify.git_hooks(repo.parent / "other") == PASSED


# MCP servers, SpecKit skills, copied skills


@pytest.mark.parametrize("name", [".mcp.json", ".agents/mcp_config.json"])
def test_missing_server(repo, name):
    write(repo, name, {"mcpServers": {}})
    assert_failed(verify.mcp_servers(repo), "docs", f"missing in {name}")


def test_server_with_different_addresses(repo):
    write(repo, ".mcp.json", {"mcpServers": {"docs": {"url": "https://old.example"}}})
    assert_failed(
        verify.mcp_servers(repo),
        "docs",
        "https://old.example in .mcp.json",
        "https://docs.example/mcp in .agents/mcp_config.json",
    )


def test_file_that_is_not_json(repo):
    write(repo, ".mcp.json", "{")
    with pytest.raises(ValueError, match=r"^\.mcp\.json: "):
        verify.mcp_servers(repo)


def test_speckit_skill_that_is_not_listed(repo):
    write(repo, ".claude/skills/speckit-new/SKILL.md", "New.\n")
    assert_failed(verify.speckit_skills(repo), "speckit-new", ".agents/skills.json")


def test_missing_copied_file(repo):
    (repo / ".agents/skills/review/SKILL.md").unlink()
    assert_failed(
        verify.copied_skills(repo),
        ".agents/skills/review/SKILL.md is missing",
        ".agents/vendored-skills.json",
    )


def test_changed_copied_file(repo):
    write(repo, ".agents/skills/review/SKILL.md", SKILL + "More.\n")
    assert_failed(
        verify.copied_skills(repo),
        ".agents/skills/review/SKILL.md was changed",
        ".agents/vendored-skills.json",
    )
