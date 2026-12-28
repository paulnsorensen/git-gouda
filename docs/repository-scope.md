# Repository scope

git-gouda is a catalog of agent skills for Git repository setup, protection, maintenance, and shared GitHub policy. [^1]

A skill may act on three things. [^2]

- Repository files.
- Local repository tooling.
- Explicitly authorized GitHub repository policy.

## Out of scope

Personal machine setup, agent orchestration, and general-purpose or unrelated application skills are out of scope. [^3]

## Sub-agent fan-out

A skill can offer optional, read-only sub-agent fan-out to gather evidence. [^4] The skill must also work without sub-agents. [^4]

This rule was added in commit `988f841` (#25). [^5]

The agents-md skill is the one that uses fan-out. [^6]

## Catalog

The skill table in `README.md` is the catalog source of truth. [^7]

Keep exactly one `SKILL.md` at `skills/<name>/SKILL.md` for each catalog entry. [^7]

The table lists nineteen skills as of 2026-12-28. [^8] Read the table in `README.md` for the current list.

## Validator

The validator checks the path, frontmatter, body, links, and resource pointers of each `SKILL.md`. Its catalog check fails in three cases. [^9]

- The table and the skill directories differ.
- A name is listed twice.
- A row label differs from the directory name.

## Skill boundaries

A skill's description says what it does not do. It names the sibling skill that owns that work.

- `build-optimize` handles local command time. `ci-optimize` handles GitHub Actions wait time. [^10]
- `bot-dependency-automerge` sends a first `dependabot.yml` to `oss-hygiene`. It sends ruleset and merge-setting changes to `gh-bootstrap`. It sends org-wide rollout to `safe-settings`. [^11]
- `branch-cleanup` proposes delete-branch-on-merge. It enables that one setting only after explicit authorization. The full merge defaults belong to `gh-bootstrap`. [^12]

## Entry point

`repo-audit` answers which skills apply to a repository. [^13] It is read-only. It routes each gap to its owning skill and never applies a fix. [^13]

## Known gap

As of 2026-12-28, `repo-audit` says it has one row per catalog skill. [^14]

Its check table has no row for `bot-dependency-automerge`. That name does not occur under `skills/repo-audit/`. [^15]

No validator catches this gap. A new catalog skill needs a manual look at `repo-audit`. [^9]

## Open points

The repository does not record the criteria that decide whether a proposed new skill is accepted. Only the scope rule above is written down.

See [skill anatomy](./skill-anatomy.md) for the steps that add a skill.

[^1]: `README.md:3`
[^2]: `README.md:7`
[^3]: `README.md:7`, `AGENTS.md:19`
[^4]: `AGENTS.md:21`
[^5]: commit `988f841` (#25)
[^6]: `skills/agents-md/SKILL.md:191-192`
[^7]: `AGENTS.md:17`
[^8]: `README.md:12-32`
[^9]: `.github/scripts/validate_skills.py:142-146`, `.github/scripts/validate_skills.py:149-166`
[^10]: `skills/build-optimize/SKILL.md:4`, `skills/ci-optimize/SKILL.md:4`
[^11]: `skills/bot-dependency-automerge/SKILL.md:11-13`
[^12]: `skills/branch-cleanup/SKILL.md:21-27`, `skills/branch-cleanup/SKILL.md:38-42`
[^13]: `skills/repo-audit/SKILL.md:20-26`
[^14]: `skills/repo-audit/SKILL.md:40`
[^15]: `skills/repo-audit/SKILL.md:42-60`

_Source: repository files and commit history · Updated: 2026-12-28 · Supersedes: none._
