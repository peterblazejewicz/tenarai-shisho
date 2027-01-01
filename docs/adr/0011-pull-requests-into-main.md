# 11. Changes to main through pull requests

Status: accepted, 2027-01-01

## Decision

Changes reach `main` through a pull request, and CI must pass. No approval is required. The repository owner can merge a pull request without waiting for CI, but cannot push to `main` directly. Agents never push.

## Why

- A pull request runs CI before the change is on `main`, and keeps the discussion with the change.
- The project has one maintainer, and GitHub does not let authors approve their own pull requests.
- A right to push to `main` would belong to the owner's login, so an agent that uses this login would have it too.

## Alternatives

- **Direct commits to `main`.** Faster, but a broken build is found only afterwards.
- **A bypass that also allows direct pushes.** Saves a pull request for small fixes, but nothing would stop an accidental push.
- **A required approval.** With one maintainer, every pull request would need the bypass.

## Consequences

- The repository administrator role is on the bypass list, with the mode "For pull requests only".
- The rule names the CI jobs that must pass. They run on every pull request, without path filters. Otherwise a pull request waits for a check that never starts.
- The rule is added after the first push and the first CI run, when these jobs exist.
- Even a small fix needs a pull request.
- Not tested on GitHub yet.
- **Confidence:** high. Require an approval when a second maintainer joins.

## Facts, checked 2027-01-01

- A ruleset can require pull requests and passing checks. It works in public repositories on the free plan. [Rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets)
- With "For pull requests only", a role has to open a pull request, and can then merge it without meeting the other rules. [Creating rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository)
- Authors cannot approve their own pull requests. [Approving a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/approving-a-pull-request-with-required-reviews)
