# Skill provenance

`PROVENANCE.md` is the source of truth for skill origins. Nine of the nineteen skills were imported from two other repositories. Ten are new in this catalog.

## Import sources

- `skillz-that-grillz`, commit `6515e91`: `prek`, `oss-hygiene`, `gh-bootstrap`, and `safe-settings` in the first import. `release`, `justfile`, and `github-copilot-repo-instructions` in a second import.[^1]
- `dotfiles`, commit `d87fe29`: `ci-optimize` and `build-optimize`.[^2]

`build-optimize` also carries later dotfiles updates through commit `591ddfa`.[^3]

## New skills

Ten skills are new in this catalog: `codeowners`, `actions-pinning`, `pr-title-lint`, `labels-as-code`, `repo-attributes`, `branch-cleanup`, `agents-md`, `repo-audit`, `config-review-bot`, and `bot-dependency-automerge`.[^4]

`config-review-bot` is new. Its validation, rule-quality, red-flag, and output guidance was adapted from an earlier `coderabbit` skill.[^5]

`PROVENANCE.md` does not name the first four skills.[^6] Commit `9378587` (#1) lists them with `config-review-bot`, which `PROVENANCE.md` records as new.[^7]

## Retired dotfiles copies

The dotfiles copies of `build-optimize`, `ci-optimize`, and `coderabbit` are retired. This catalog is their only source. Fix them here.[^8][^9]

## What an import changes

The imports so far made these changes:

- The manifest keeps only `license`, `name`, and `description`.[^10]
- Harness-specific model, context, and tool-routing metadata is removed, so that an install works across agents.[^11]
- A reference to a skill outside this catalog becomes neutral prose.[^12]
- Text that names agents becomes text that names worktrees and concurrent gates. The `build-optimize` shared-host reference shows this.[^13]
- Copilot files, personal setup, agent orchestration, and unrelated source skills are left out.[^14]

## Gotcha: ci-optimize helper tests

The helper tests for `ci-optimize` live in `.github/scripts/ci_optimize_tests/`, not in the skill directory.[^15] They stay outside so that an installation does not carry them. A change to `skills/ci-optimize/scripts/ci_optimize.py` therefore needs tests in a different directory.

## Pinned upstream

`safe-settings` follows the renamed upstream repository `github-community-projects/safe-settings` at release 2.1.17. Its workflow uses Node 22 and `npm ci`.[^16]

## Maintenance

When you import or adapt a skill, record the source and the adaptations in `PROVENANCE.md`.[^17]

`PROVENANCE.md` also states the skill count in words ("exactly nineteen"). Change that line when the catalog size changes.[^18] The validator does not check that line. It compares the README table with the skill directories.[^19]

See [skill anatomy](./skill-anatomy.md) and [design decisions](./design-decisions.md).

[^1]: `PROVENANCE.md:3`, `PROVENANCE.md:7`

[^2]: `PROVENANCE.md:8`

[^3]: `PROVENANCE.md:9`

[^4]: `PROVENANCE.md:19`, `PROVENANCE.md:29`, `PROVENANCE.md:30`

[^5]: `PROVENANCE.md:29`

[^6]: `PROVENANCE.md`

[^7]: commit `9378587` (#1)

[^8]: `PROVENANCE.md:12`

[^9]: commit `e036e03` (#17)

[^10]: `PROVENANCE.md:13`

[^11]: `PROVENANCE.md:32`

[^12]: `PROVENANCE.md:14`

[^13]: `PROVENANCE.md:10`

[^14]: `PROVENANCE.md:31`

[^15]: `PROVENANCE.md:11`

[^16]: `PROVENANCE.md:27`

[^17]: `AGENTS.md:30`

[^18]: `PROVENANCE.md:25`

[^19]: `.github/scripts/validate_skills.py:149-166`

_Source: repository files and commit history · Updated: 2026-12-28 · Supersedes: none._
