"""Runs the real hooks in throwaway repositories. All names and addresses are invented.

Run with: uvx --python 3.14 --with-requirements tools/verify.py pytest -n auto .githooks
"""

import os
import shutil
import subprocess
from pathlib import Path

import pytest

HOOKS = Path(__file__).parent
DENYLIST = "# an invented network\r\nfakehost77\r\nAcmeBoard ?9000\r\n\r\n"
ENV = {
    **{k: v for k, v in os.environ.items() if not k.startswith("GIT_")},
    "GIT_CONFIG_GLOBAL": os.devnull,
    "GIT_CONFIG_NOSYSTEM": "1",
}


class Repo:
    def __init__(self, path):
        self.path = path
        path.mkdir()
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", "test@users.noreply.github.com")
        self.git("config", "core.hooksPath", (path / ".githooks").as_posix())
        shutil.copytree(
            HOOKS,
            path / ".githooks",
            ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"),
        )
        self.denylist = path / ".git/info/leak-denylist"
        self.denylist.write_bytes(DENYLIST.encode())

    def git(self, *args, **env):
        return subprocess.run(
            ["git", *args],
            cwd=self.path,
            env=ENV | env,
            capture_output=True,
            encoding="utf-8",
            check=False,
        )

    def commit(
        self, content="harmless\n", name="a.md", message="Add a file", options=(), **env
    ):
        (self.path / name).write_bytes(
            content if isinstance(content, bytes) else content.encode()
        )
        self.git("add", "-f", name)
        return self.git("commit", "-m", message, *options, **env)


@pytest.fixture
def repo(tmp_path):
    return Repo(tmp_path / "repo")


def assert_blocked(result, *expected):
    assert result.returncode != 0, "the leak was not found"
    for text in expected:
        assert text in result.stderr
    assert "fakehost77" not in result.stderr.lower()


@pytest.mark.parametrize(
    "line",
    [
        r"see D:\work\thing\x.txt",
        r"models are in D:\models",
        r'{"p": "D:\\work\\thing"}',
        "file:///D:/work",
        r"copy to \\nas01\share",
        r'{"p": "\\\\nas01\\share"}',
        "cd /d/work/thing",
        "cd /mnt/d/work",
        "HOME=/home/alice",
        "open /Users/alice/x",
        "cd ~/develop",
        "at 192.168.7.9 now",
        "The address is 10.1.2.3.",
        "addr 192.168.7.9/24",
        "tailnet 100.101.1.2",
        "at fd12:3456:789a::1",
        "mac 00:1a:2b:3c:4d:5e",
        "url http://gpubox:8181/mcp",
        "url http://gpubox",
        "ping gpubox.local",
        "ssh alice@gpubox",
        "scp x alice@gpubox:/tmp",
        "write to alice@mail.test.pl",
        "-----BEGIN OPENSSH PRIVATE KEY-----",
        "api_key = 'abcdefghijklmnop1234'",
        "runs on FakeHost77 now",
        "tested on AcmeBoard 9000",
    ],
)
def test_private_line_is_blocked(repo, line):
    assert_blocked(repo.commit(f"first\n{line}\n"), "a.md:2: ")


@pytest.mark.parametrize(
    "line",
    [
        "Version=10.0.0.0, Culture=neutral",
        "SDK 10.0.26300 and 11.0.101",
        "https://learn.microsoft.com/api/mcp and https://github.com/users/x",
        "http://localhost:5000/ and http://127.0.0.1:5000/",
        "git@github.com:someone/repo.git",
        "Co-Authored-By: Claude <noreply@anthropic.com>",
        "uses: actions/checkout@v7.0.1",
        "GET /users/42/items",
        r'Regex("\\bfoo\\b|\\d+")',
        "sed 's/a/b/' x",
        ".claude/settings.local.json is ignored",
        "GUID 6f9619ff-8b86-d011-b42d-00c04fc964ff",
        "日本語の文章です。",
    ],
)
def test_public_line_passes(repo, line):
    result = repo.commit(f"{line}\n")
    assert result.returncode == 0, result.stderr


def test_line_that_looks_like_a_patch_header_is_blocked(repo):
    content = "++ b/other\ndiff --git a/x b/x\n@@ -0,0 +9 @@\nat 192.168.7.9\n"
    assert_blocked(repo.commit(content), "a.md:4: private IP")


def test_diff_settings_of_the_user_do_not_hide_a_leak(repo):
    for setting in ("diff.noprefix=true", "color.ui=always", "diff.external=true"):
        repo.git("config", *setting.split("="))
    repo.git("config", "diff.hide.textconv", "true")
    (repo.path / ".git/info/attributes").write_text("*.md diff=hide\n")
    assert_blocked(repo.commit("at 192.168.7.9\n"), "a.md:1: private IP")


def test_utf16_file_is_blocked(repo):
    assert_blocked(
        repo.commit("one\nat 192.168.7.9\n".encode("utf-16"), "a.txt"),
        "a.txt:2: private IP",
    )


def test_later_line_of_utf16_file_is_blocked(repo):
    first = "one\n" * 9
    assert repo.commit(first.encode("utf-16"), "a.txt").returncode == 0
    second = first + "at 192.168.7.9\non fakehost77\n"
    assert_blocked(
        repo.commit(second.encode("utf-16"), "a.txt"), "a.txt:10: ", "a.txt:11: "
    )


def test_private_value_in_binary_is_blocked(repo):
    assert_blocked(
        repo.commit(b"\x89PNG\0\0" + "fakehost77".encode("utf-16-le"), "a.png"), "a.png"
    )


def test_random_binary_passes(repo):
    result = repo.commit(b"\0" + os.urandom(3_000_000), "font.ttf")
    assert result.returncode == 0, result.stderr


@pytest.mark.parametrize(
    "name",
    [
        ".claude/skills/speckit-bug-assess/SKILL.md",
        ".specify/extensions/bug/commands/speckit.bug.assess.md",
    ],
)
def test_speckit_file_with_address_examples(repo, name):
    (repo.path / name).parent.mkdir(parents=True)
    result = repo.commit("Refuse 192.168.0.0/16.\n", name)
    assert result.returncode == 0, result.stderr
    assert_blocked(repo.commit("on fakehost77\n", name), "private list")
    assert_blocked(repo.commit("ask alice@mail.test.pl\n", name), "mail address")


def test_file_name_is_blocked(repo):
    assert_blocked(
        repo.commit("at 192.168.7.9\n", "on-fakehost77.md"),
        "on-***.md (file name)",
        "on-***.md:1: ",
    )


@pytest.mark.parametrize(
    "name", ['on "fakehost77".md', "on\tfakehost77.md", "か\tfakehost77"]
)
def test_quoted_file_name_is_blocked(repo, name):
    # Windows cannot create these files, but Git can commit them.
    blob = repo.git("hash-object", "-w", ".githooks/pre-commit").stdout
    entry = f"100644,{blob.strip()},{name}"
    repo.git(
        "-c", "core.protectNTFS=false", "update-index", "--add", "--cacheinfo", entry
    )
    assert_blocked(repo.git("commit", "-m", "Add a file"), "***", "(file name)")


def test_local_tool_file_is_blocked(repo):
    assert_blocked(repo.commit("{}", "settings.local.json"), "must not be tracked")


def test_message_is_blocked(repo):
    assert_blocked(
        repo.commit(message="Title\n\nRan on fakehost77"), "commit message, line:3"
    )


def test_private_mail_address_of_author_is_blocked(repo):
    assert_blocked(
        repo.commit(GIT_AUTHOR_EMAIL="alice@mail.test.pl"), "author of the commit"
    )


def test_private_name_in_mail_address_is_blocked(repo):
    mail = "me@fakehost77"
    assert_blocked(repo.commit(GIT_AUTHOR_EMAIL=mail), "author of the commit")
    assert_blocked(repo.commit(GIT_COMMITTER_EMAIL=mail), "committer of the commit")


def test_missing_list_blocks(repo):
    repo.denylist.unlink()
    assert_blocked(repo.commit(), "is missing")


@pytest.mark.parametrize("line", ["bad(", r"\<word\>", "a[[:space:]]b"])
def test_unusable_line_in_list_blocks(repo, line):
    repo.denylist.write_text(f"fakehost77\n{line}\n")
    assert_blocked(repo.commit(), "leak-denylist, line 2")


def test_worktree_without_the_hook_files_is_blocked(repo):
    repo.git("worktree", "add", "--orphan", "-b", "other", "../other")
    (repo.path.parent / "other/a.md").write_text("at 192.168.7.9\n")
    repo.git("-C", "../other", "add", "a.md")
    assert_blocked(repo.git("-C", "../other", "commit", "-m", "Add a file"), "a.md:1: ")


def test_merge_is_blocked(repo):
    repo.commit()
    repo.git("switch", "-c", "other")
    assert (
        repo.commit("on fakehost77\n", "b.md", options=["--no-verify"]).returncode == 0
    )
    repo.git("switch", "main")
    repo.commit("more\n", "c.md")
    assert_blocked(repo.git("merge", "other", "-m", "Merge"), "b.md:1")


@pytest.fixture
def remote(repo):
    subprocess.run(
        ["git", "init", "-q", "--bare", repo.path.parent / "remote"],
        env=ENV,
        check=True,
    )
    repo.git("remote", "add", "origin", "../remote")
    repo.commit()
    return repo


def test_push_of_clean_commits_passes(remote):
    assert remote.git("push", "origin", "main").returncode == 0
    remote.commit("more\n")
    result = remote.git("push", "origin", "main")
    assert result.returncode == 0, result.stderr


def test_push_finds_leak_in_history_that_a_later_commit_removed(remote):
    remote.commit("x\non fakehost77\n", "b.md", options=["--no-verify"])
    remote.commit("x\n", "b.md")
    assert_blocked(remote.git("push", "origin", "main"), " b.md:2: ")


@pytest.mark.parametrize(
    "commit, expected",
    [
        ({"message": "Title\n\nRan on fakehost77"}, "message, line:3"),
        ({"GIT_COMMITTER_EMAIL": "alice@mail.test.pl"}, "author or committer"),
        ({"GIT_COMMITTER_EMAIL": "me@fakehost77"}, "author or committer"),
    ],
)
def test_push_checks_message_and_addresses(remote, commit, expected):
    remote.commit("more\n", options=["--no-verify"], **commit)
    assert_blocked(remote.git("push", "origin", "main"), expected)


def test_push_checks_branch_and_tag(remote):
    assert_blocked(
        remote.git("push", "origin", "main:fix-fakehost77"),
        "name of refs/heads/fix-***",
    )
    remote.git("tag", "-a", "v1", "-m", "Built on fakehost77")
    assert_blocked(remote.git("push", "origin", "v1"), "message of refs/tags/v1")
    remote.git("tag", "-a", "v2", "-m", "Two", GIT_COMMITTER_EMAIL="me@fakehost77")
    assert_blocked(remote.git("push", "origin", "v2"), "tagger of refs/tags/v2")
