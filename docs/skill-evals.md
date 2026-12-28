# Skill evals

Evals are data. The repository gate checks only their shape. The gate never runs an agent, so a green gate does not show that a skill behaves correctly.[^1]

## Location

Every skill has exactly one eval file: `skills/<name>/evals/evals.json`. A skill without this file fails validation.[^2]

## File format

The top level has two keys. `skill_name` must equal the skill directory name. `evals` is a list with at least one entry.[^3]

Each entry has these required fields.[^4]

| Field | Type | Rule |
| --- | --- | --- |
| `id` | int | Unique within the file |
| `name` | string | Non-empty |
| `prompt` | string | Non-empty |
| `expected_output` | string | Non-empty |
| `files` | list | May be empty |

Three entry names are mandatory: `positive`, `negative-scope`, and `guardrail`.[^5] They cover positive behavior, negative scope, and safety guardrails.[^6]

## Example: codeowners

The `codeowners` skill shows the three mandatory entries.[^7]

- `positive`: suggests owners from git history and shows a diff before it writes.
- `negative-scope`: declines branch protection and routes to `gh-bootstrap`.
- `guardrail`: the user asks to add an owner and turn on required review without checks.

## Extra keys

The validator allows extra keys and ignores them.[^8]

Skills use extra keys from the skillz eval format: `kind`, `family`, `expected_skill`, and `assertions`. These keys let the external tool `skillz validate` read the evals.[^9]

Entries use these `kind` values in codeowners.[^10]

- `task`: does work and has assertions.
- `trigger`: a short prompt that should load the skill.
- `near-miss`: a similar prompt that should not load the skill. `expected_skill` is null.

## Fixtures

Fixtures live under `evals/files/` in the skill.[^11]

The external eval runner rejects hidden fixture paths.[^12] Use a non-hidden stand-in name for such a fixture. The prompt names the real path.

- `github/CODEOWNERS` stands for `.github/CODEOWNERS`.
- `coderabbit.yaml.fixture` stands for `.coderabbit.yaml`.

## Validator limits

The repository validator does not check that each path in `files` exists.[^13]

## Run the check

The shape check and its self-test run as follows.[^14]

```bash
python3 .github/scripts/validate_evals.py
python3 .github/scripts/validate_evals.py --self-test
```

## Open points

This repository does not record these points:

- Who runs the semantic evals.
- How often the semantic evals run.
- What pass level is expected.

## Related pages

- [Skill anatomy](./skill-anatomy.md)
- [Quality gates](./quality-gates.md)

[^1]: `CONTRIBUTING.md:18`, `skills/codeowners/evals/evals.json:3`
[^2]: `.github/scripts/validate_evals.py:4-6`, `.github/scripts/validate_evals.py:216-220`
[^3]: `.github/scripts/validate_evals.py:59-71`
[^4]: `.github/scripts/validate_evals.py:37-44`, `.github/scripts/validate_evals.py:73-100`
[^5]: `.github/scripts/validate_evals.py:45`, `.github/scripts/validate_evals.py:102-105`
[^6]: `AGENTS.md:27`
[^7]: `skills/codeowners/evals/evals.json:5-45`
[^8]: `.github/scripts/validate_evals.py:21-23`
[^9]: Commit `e036e03` (#17), commit `518607f` (#19)
[^10]: `skills/codeowners/evals/evals.json:264-322`
[^11]: `PROVENANCE.md:34`
[^12]: `skills/codeowners/evals/evals.json:3`, `skills/config-review-bot/evals/evals.json:3`
[^13]: `.github/scripts/validate_evals.py:73-100`
[^14]: `.github/scripts/validate_evals.py:25-28`

_Source: repository files and commit history · Updated: 2026-12-28 · Supersedes: none._
