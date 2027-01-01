"""Stops a commit or a push that would publish private information.

Git runs this file through the hooks in this folder. Two lists say what is private:

  leak-patterns.txt         public: kinds of values, such as a private IP address
  .git/info/leak-denylist   private: the real names and addresses; Git never tracks it

Both hold one case-insensitive Python regular expression per line; lines that start with "#"
are comments. A report names the file and line, never the private value. Anything that goes
wrong, such as a missing list, blocks the commit or push.
"""

import re
import subprocess
import sys
from itertools import islice
from pathlib import Path

PATTERNS = Path(__file__).with_name("leak-patterns.txt")
# The tests hold an example of every pattern, so only the private list applies to them.
TESTS = ".githooks/test_leak_scan.py"
# SpecKit lists addresses in these files that an agent must not open.
ADDRESS_EXAMPLES = {
    ".claude/skills/speckit-bug-assess/SKILL.md",
    ".specify/extensions/bug/commands/speckit.bug.assess.md",
}
ADDRESS_PATTERNS = {"private IP address", "network name"}
# Local files of tools. They hold private data and must not be added, not even with "git add -f".
LOCAL_FILES = re.compile(
    r"(^|/)(\.remember|\.idea)/|(^|/)\.env$|(^|/)settings\.local\.json$|^\.specify/workflows/runs/"
)
PATCH = ["-p", "-U0", "--text", "--no-renames", "--no-color", "--no-ext-diff", "--no-textconv", "--full-index",
         "--diff-filter=ACMRT", "--src-prefix=a/", "--dst-prefix=b/"]  # fmt: skip


def git(*args, stdin=None):
    command = ["git", "-c", "core.quotePath=false", *args]
    return subprocess.run(
        command, input=stdin, stdout=subprocess.PIPE, check=True
    ).stdout


def decode(data):
    return data.decode("utf-8", "replace")


def load(path, name=None):
    """Read a list. Without a name, a pattern is reported under the comment above it."""
    patterns, title = [], name
    for number, line in enumerate(path.read_text("utf-8-sig").splitlines(), 1):
        line = line.strip()
        if line.startswith("#"):
            title = name or line.lstrip("# ")
        elif line:
            try:
                # grep accepts these, but Python reads them as something else and finds nothing.
                if re.search(r"\[\[:|\\[<>]", line):
                    raise re.error("grep syntax")
                patterns.append((title, re.compile(line, re.IGNORECASE | re.MULTILINE)))
            except re.error:
                sys.exit(
                    f"{path.name}, line {number}: not a valid Python regular expression"
                )
    return patterns


def load_private():
    path = Path(
        decode(git("rev-parse", "--git-common-dir")).strip(), "info", "leak-denylist"
    )
    if not path.is_file():
        sys.exit(
            f"Blocked: the private list {path.as_posix()} is missing.\n"
            "Create it with one regular expression per line for each private name or address.\n"
            "It may be empty if you have nothing to protect."
        )
    return load(path, "value from the private list")


def mail_of(ident):
    return ident.partition("<")[2].partition(">")[0]


def path_of(line):
    """Read the path from a "diff --git a/x b/x" line. Both halves name the same file."""
    names = line.removeprefix(b"diff --git ")
    name = names[len(names) // 2 + 1 :]
    if name.startswith(b'"'):  # Git quotes a name with a quote or a control character.
        name = name[1:-1].decode("unicode_escape").encode("latin-1")
    return decode(name[2:])


def split_patch(patch):
    """Yield (commit, path, blob, [(first line, added bytes)]) for each file of a patch."""
    commit, path, blob, hunks, in_hunk = "", None, None, [], False
    for line in patch.split(b"\n"):
        if in_hunk and line[:1] in (b"+", b"-", b"\\"):
            if line[:1] == b"+":
                hunks[-1][1].append(line[1:])
            continue
        in_hunk = False
        if line.startswith(b"@@ "):
            in_hunk = True
            start = line.partition(b"+")[2].replace(b",", b" ").split()[0]
            hunks.append((int(start), []))
        elif line.startswith(b"index "):
            blob = decode(line.partition(b"..")[2].split()[0])
        elif line.startswith(b"diff --git ") or re.match(
            rb"[0-9a-f]{40,64}( |$)", line
        ):
            if path is not None:
                yield (
                    commit,
                    path,
                    blob,
                    [(first, b"\n".join(added)) for first, added in hunks],
                )
            path, hunks = None, []
            if line.startswith(b"diff "):
                path = path_of(line)
            else:
                commit = decode(line[:10]) + " "
    if path is not None:
        yield commit, path, blob, [(first, b"\n".join(added)) for first, added in hunks]


class Scan:
    def __init__(self):
        self.public = load(PATTERNS)
        self.private = load_private()
        self.findings = []

    def hide(self, name):
        """Show the name of a file, branch or tag without the private part."""
        for _, pattern in self.private:
            name = pattern.sub("***", name)
        return name

    def text(self, label, text, patterns, first_line=None):
        for title, pattern in patterns:
            for match in islice(pattern.finditer(text), 10):
                line = (
                    ""
                    if first_line is None
                    else first_line + text.count("\n", 0, match.start())
                )
                self.findings.append(f"{label}{line and f':{line}'}: {title}")

    def patch(self, patch):
        for commit, path, blob, hunks in split_patch(patch):
            label = commit + self.hide(path)
            if LOCAL_FILES.search(path):
                self.findings.append(
                    f"{label}: local file of a tool, must not be tracked"
                )
            self.text(f"{label} (file name)", path, self.public + self.private)
            binary = any(b"\0" in data for _, data in hunks)
            if binary:
                content = git("cat-file", "blob", blob)
                if content[:2] in (b"\xff\xfe", b"\xfe\xff"):
                    # A part of a UTF-16 file cannot be decoded alone, so check all of it.
                    hunks = [(1, content.decode("utf-16", "replace").encode())]
                    binary = False
            for first_line, data in hunks:
                patterns = self.private if path == TESTS else self.public + self.private
                if path in ADDRESS_EXAMPLES:
                    patterns = [p for p in patterns if p[0] not in ADDRESS_PATTERNS]
                if binary:
                    # Random bytes match the short public patterns, so only the private list applies.
                    text, patterns = decode(data.replace(b"\0", b"")), self.private
                else:
                    text = decode(data)
                self.text(label, text, patterns, first_line)

    def finish(self):
        if self.findings:
            print(*dict.fromkeys(self.findings), sep="\n", file=sys.stderr)
            sys.exit(
                "Blocked: private information found. Change these places; do not use --no-verify."
            )


def pre_commit(scan):
    for who in ("AUTHOR", "COMMITTER"):
        # Names are public in a commit. A mail address other than GitHub's no-reply one is not.
        scan.text(
            f"{who.lower()} of the commit",
            mail_of(decode(git("var", f"GIT_{who}_IDENT"))),
            scan.public + scan.private,
        )
    scan.patch(git("diff", "--cached", *PATCH))


def commit_msg(scan, file):
    # "git commit -v" puts the diff below this line and removes it again.
    message = (
        Path(file)
        .read_text("utf-8", "replace")
        .split(" ------------------------ >8 ---")[0]
    )
    scan.text("commit message, line", message, scan.public + scan.private, 1)


def pre_push(scan, remote, *_):
    pushed = []
    for line in sys.stdin.read().splitlines():
        _, object_id, remote_ref, _ = line.split()
        if not object_id.strip("0"):  # a deletion sends nothing
            continue
        pushed.append(object_id)
        shown = scan.hide(remote_ref)
        scan.text(f"name of {shown}", remote_ref, scan.public + scan.private)
        if git("cat-file", "-t", object_id).strip() == b"tag":
            tagger, _, message = decode(git("cat-file", "tag", object_id)).partition(
                "\n\n"
            )
            scan.text(f"tagger of {shown}", mail_of(tagger), scan.public + scan.private)
            scan.text(f"message of {shown}", message, scan.public + scan.private)
    if not pushed:
        return
    commits = git("rev-list", *pushed, "--not", f"--remotes={remote}")
    if not commits:
        return
    scan.patch(git("diff-tree", "--stdin", "-m", "-r", "--root", *PATCH, stdin=commits))
    log = git(
        "log", "--stdin", "--no-walk", "--format=%h%x00%ae %ce%x00%B%x00", stdin=commits
    )
    fields = decode(log).split("\0")
    for commit, mail, message in zip(fields[0::3], fields[1::3], fields[2::3]):
        scan.text(
            f"{commit.strip()} author or committer", mail, scan.public + scan.private
        )
        scan.text(
            f"{commit.strip()} message, line", message, scan.public + scan.private, 1
        )


if __name__ == "__main__":
    hooks = {"pre-commit": pre_commit, "commit-msg": commit_msg, "pre-push": pre_push}
    scan = Scan()
    hooks[sys.argv[1]](scan, *sys.argv[2:])
    scan.finish()
