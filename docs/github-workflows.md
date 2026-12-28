# GitHub workflows

Four workflows run in this repository: validate, release, dependency review, and scorecard. Validate and release both run the same gate, `just ci`.[^1] For the gate steps, see [quality gates](./quality-gates.md).

## Workflows

| Workflow | Trigger | Job |
| --- | --- | --- |
| validate | Pull request (opened, reopened, synchronize, edited), merge group, push to main.[^2] | Runs the gate. On pull requests, checks that the PR title follows Conventional Commits.[^3] |
| release | Push of a tag that matches `v[0-9]*`.[^4] | Verifies, then publishes a GitHub release.[^4] |
| dependency review | Pull request to main.[^5] | Fails on a vulnerability of moderate severity or higher.[^5] |
| scorecard | Push to main, weekly schedule, branch protection rule change.[^6] | Uploads OpenSSF Scorecard results to code scanning and publishes them.[^6] |

The `edited` event reruns validate when someone changes the PR title.[^7]

## Shared gate setup

The setup-gate composite action installs the gate tools. It installs Python 3.12, just 1.57.0, markdownlint-cli2 0.22.1, yamllint 1.35.1, PyYAML 6.0.2, yamlfmt 0.21.0, and prek 0.5.3.[^8] The yamlfmt and prek downloads are checked against a SHA-256 checksum.[^8]

## Release flow

1. Someone pushes a tag `v...`.[^4]
2. The verify job has read-only permission. It checks that the tagged commit is on the default branch. Then it runs the gate.[^9]
3. The publish job has write permission. It runs only after verify. It checks that the tag still points at the verified commit. It refuses to publish when the tag moved.[^10]
4. It creates the release with generated notes. A tag that contains a hyphen becomes a prerelease. An existing release is left unchanged.[^11]

## Release history and current state

The read-only verify job and the write publish job were split. The tag recheck was added. Both changes came in commit `9378587` (#1), after review findings.[^12]

As of 2026-12-28, no `v` tag and no GitHub release exist on the remote.[^13]

## Action pinning and updates

Actions are pinned to a full commit SHA. Each pin has a version comment. For example, see `.github/workflows/validate.yml:23`.[^14]

Dependabot updates GitHub Actions weekly. It covers the root and `.github/actions/*`. Minor and patch updates are grouped. At most 5 PRs stay open.[^15]

Dependabot does not manage the tools that setup-gate installs with npm, pip, or curl.[^16] Update these versions by hand. For yamlfmt and prek, also update the checksum.[^16]

## Review bot

CodeRabbit reviews pull requests with path-specific instructions and the `chill` profile. The instructions tell it not to duplicate formatter findings.[^17]

## Open points

The repository does not record when a first release is planned. It also does not record what decides that a release is due.

[^1]: `.github/workflows/validate.yml:26-27`, `.github/workflows/release.yml:35-36`
[^2]: `.github/workflows/validate.yml:3-8`
[^3]: `.github/workflows/validate.yml:29-40`
[^4]: `.github/workflows/release.yml:3-5`
[^5]: `.github/workflows/dependency-review.yml:7-21`
[^6]: `.github/workflows/scorecard.yml:7-12`, `.github/workflows/scorecard.yml:30-44`
[^7]: `.github/workflows/validate.yml:5`
[^8]: `.github/actions/setup-gate/action.yml:5-27`
[^9]: `.github/workflows/release.yml:14-36`
[^10]: `.github/workflows/release.yml:38-56`
[^11]: `.github/workflows/release.yml:58-72`
[^12]: commit `9378587` (#1)
[^13]: `git ls-remote --tags origin` and `gh release list`, both run on 2026-12-28
[^14]: `.github/workflows/validate.yml:23`
[^15]: `.github/dependabot.yml:11-21`
[^16]: `.github/dependabot.yml:4-9`, `.github/actions/setup-gate/action.yml:16-27`
[^17]: `.coderabbit.yaml:3-35`

_Source: repository files and commit history · Updated: 2026-12-28 · Supersedes: none._
