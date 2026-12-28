# Skill anatomy

A skill is one self-contained directory. It holds `SKILL.md` and `evals/`. It can also hold `references/`, `assets/`, and `scripts/`.[^1]

## Why skills are self-contained

A user installs one skill directory with the GitHub CLI.[^2] Files outside that directory do not travel with it.[^3]

## Parts

- `SKILL.md` holds the frontmatter and the protocol.
- `references/` holds cited detail. `SKILL.md` tells the agent when to read it.
- `assets/` holds templates. The skill copies them into a target repository.
- `scripts/` holds helper scripts.
- `evals/` holds test cases as data. See [skill evals](./skill-evals.md).

Only `evals/` is required beside `SKILL.md`.[^4]

## Validated rules

The validator is `.github/scripts/validate_skills.py`. It checks these rules.

- Path: the file must be at exactly `skills/<name>/SKILL.md`. Nested sub-skills are rejected.[^5]
- Name: use kebab-case, 1 to 64 characters. Use lowercase letters, digits, and hyphens. No leading, trailing, or double hyphen. The name must equal the directory name.[^6][^7]
- Description: required and non-empty. At most 1024 characters. The limit is the Codex limit.[^8]
- Frontmatter keys: only keys on the allowlist pass.[^9] The allowlist accepts `model`. Catalog manifests still omit `model` and `effort` by decision.[^10] The validator rejects `effort`, because it is not on the allowlist.[^9] See [design decisions](./design-decisions.md).
- Neutral body: the body must not use `AskUserQuestion`, `TodoWrite`, `claude mcp add`, or `/plugin`. Skill bodies must work in any agent harness.[^11]
- Exception: a section can use these terms if its heading contains "Claude Code" or "Claude only". A line can use them if it starts with "Claude Code" or "Claude only". The exempt section ends at the next heading of any level that does not match.[^11]
- Links: a relative markdown link in `SKILL.md`, `references/`, or `evals/` must resolve to an existing file in the same skill directory.[^12] One skill cannot link to another skill's file. For this reason, `build-optimize` describes the ci-optimize adapter files in prose.[^13]
- Backticked pointers: backticked text that starts with `assets/`, `references/`, or `evals/` must name an existing file. A pointer that ends with "/" is skipped.[^14] Pointers to `scripts/` are not checked, so a wrong `scripts/` path is not caught.[^14]

## Scripts and references

Bundled scripts use Python 3.12 and the standard library where practical.[^15] Each `skills/*/scripts/*.py` file must support `--self-test`, because the gate runs it.[^16]

Each claim about a third-party tool is checked against its primary documentation. The skill cites that source in its references.[^17]

## Install

Users install a skill with commands like these.[^2]

```bash
gh skill install paulnsorensen/git-gouda config-review-bot --agent codex --scope project
gh skill install . config-review-bot --from-local --agent codex --scope project
```

## Add a skill

To add a skill, follow these steps.[^18]

1. Create the directory and `SKILL.md`.
2. Add evals.
3. Add a row to the README.md skill table.
4. Record the import source and adaptations in `PROVENANCE.md`.[^19]
5. Run the two validators. See [quality gates](./quality-gates.md).

[^1]: `CONTRIBUTING.md:14`, `AGENTS.md:26`

[^2]: `README.md:36-46`

[^3]: `PROVENANCE.md:11`

[^4]: `.github/scripts/validate_evals.py:216-220`

[^5]: `.github/scripts/validate_skills.py:32-35`

[^6]: `.github/scripts/validate_skills.py:16`

[^7]: `.github/scripts/validate_skills.py:56-59`

[^8]: `.github/scripts/validate_skills.py:18`, `.github/scripts/validate_skills.py:60-65`

[^9]: `.github/scripts/validate_skills.py:11-15`

[^10]: `PROVENANCE.md:33`

[^11]: `.github/scripts/validate_skills.py:19-27`, `.github/scripts/validate_skills.py:72-89`

[^12]: `.github/scripts/validate_skills.py:104-115`, `.github/scripts/validate_skills.py:130-137`

[^13]: `PROVENANCE.md:15`

[^14]: `.github/scripts/validate_skills.py:116-129`

[^15]: `AGENTS.md:25`

[^16]: `justfile:31-32`

[^17]: `AGENTS.md:29`

[^18]: `CONTRIBUTING.md:14-18`, `AGENTS.md:11`

[^19]: `AGENTS.md:30`

_Source: repository files and commit history · Updated: 2026-12-28 · Supersedes: none._
