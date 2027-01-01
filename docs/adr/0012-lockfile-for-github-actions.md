# 12. A lockfile for GitHub Actions

Status: accepted, 2027-01-01

## Decision

Workflows pin their actions through GitHub's lockfile, `.github/workflows/actions.lock`. It is generated with `gh actions-lock`, an extension of the GitHub command line, and never edited by hand.

## Why

A version tag of an action can be moved to other code. For each workflow that was added to it, the lockfile records the exact commit of every action, also of the actions that an action uses itself. GitHub checks it when the workflow runs.

## Alternatives

- **Commit hashes in the workflow files.** The older advice. It is harder to read and does not cover the actions that an action uses.
- **Version tags only.** Easiest to read, but the code behind a tag can change without notice.

## Consequences

- Adding a workflow or changing an action means running `gh actions-lock`. It also writes the full version into the workflow file. Dependabot can do the updates.
- A workflow that nobody added to the lockfile runs without this protection. CI runs `gh actions-lock --verify` to find it.
- The lockfile does not cover reusable workflows from other repositories, container images or local actions. A reusable workflow gets its full commit hash in the workflow file, and an image its digest.
- **Confidence:** high, although the feature is new and we have not run it yet. Decide again if it gets in the way of Dependabot.

## Facts, checked 2027-01-01

- GitHub calls the lockfile the strongest protection available, ahead of commit hashes in workflow files. [Secure use](https://docs.github.com/en/actions/reference/security/secure-use)
- A workflow in the lockfile also meets the setting "Require actions to be pinned to a full-length commit SHA". [Workflow dependency lockfiles](https://docs.github.com/en/actions/concepts/security/workflow-dependency-lockfiles)
- The commands and limits are in the README of [gh-actions-lock](https://github.com/github/gh-actions-lock).
