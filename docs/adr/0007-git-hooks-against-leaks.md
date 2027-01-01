# 7. Git hooks against leaks

Status: accepted, 2027-01-01

## Decision

Git hooks in `.githooks/` check each `git commit`, each merge that creates a commit, and each push for private information. They use two lists:

- **Public patterns** in the repository describe kinds of values: local paths, private addresses, mail addresses, keys.
- **A private list** in `.git/info/leak-denylist` holds the real names of machines, networks, hardware and projects. Git never tracks it.

When a hook runs but cannot check, for example because the private list is missing, it blocks.

## Why

- The repository is public. What is pushed once can be copied, even if it is deleted later.
- The private names cannot be in a public file, because that file would be the leak.
- The check before a push reads every new commit, so it also finds a leak that a later commit removed.

## Alternatives

- **gitleaks, betterleaks or TruffleHog.** They find keys and tokens. The private names would still need our own rules, kept outside the repository. Not tested.
- **Only GitHub's push protection.** It knows keys and tokens, but not our names. It stays on as a second check.
- **A check in CI.** It runs after the push, when it is too late. It could know the private names only if we stored them on GitHub.

## Consequences

- Each clone has to enable the hooks and get its own private list. Git does neither by itself. The hooks are a Python script, so each clone also needs uv, which runs it.
- The hook files must be committed as executable, or Linux and macOS skip them.
- Commits made by a rebase, cherry-pick, revert, `git am` or fast-forward merge are checked only at the push.
- Nothing is checked when Git does not run the hooks: with `--no-verify`, in a clone that did not enable them, or on a branch without `.githooks/`.
- A report shows the file and line, but never a value from the private list. In the name of a file, branch or tag it shows `***` instead.
- The hooks do not see text that is typed on GitHub or sent with `gh`, the content of archives, PDF and Office files, encoded text, the names of authors, or what a picture shows.
- **Confidence:** medium. The hooks catch mistakes, not intent. Decide again if a leak gets through, or if GitHub offers private patterns for personal repositories.

## Facts, checked 2027-01-01

- Git runs hooks from the folder in `core.hooksPath`, and a clone does not get this setting. Git ignores a hook that is not executable. [Git hooks](https://git-scm.com/docs/githooks), [git config](https://git-scm.com/docs/git-config)
- Push protection looks for secrets such as keys and tokens. [Push protection](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection)
- The tests in `.githooks/` run the real hooks with invented names. We tested the gaps for cherry-picks, fast-forward merges and branches without the folder in scratch repositories.
