# Agent Instructions for git-gouda

This document guides agents and automation working in this repository.

## Quality gates

- Run only tests that exercise the changed code.
- For bug fixes, show the focused test failing before the fix and passing after it.
- Skip local checks for prose-only changes, except changes in `skills/`.
- Leave the full test suite and repository-wide checks to CI. Run them locally only when explicitly requested. This includes `just build`, `just ci`, and `prek run --all-files`.
- After any change in `skills/`, run `python3 .github/scripts/validate_skills.py` and `python3 .github/scripts/validate_evals.py`.
- `validate_skills.py` needs PyYAML. If PyYAML is not installed, use `uv run --no-project --with pyyaml python .github/scripts/validate_skills.py`.
- Never bypass mandatory hooks. Do not claim a gate passed when it did not run.

## Repository scope

The README.md skill table is the catalog source of truth. Keep exactly one SKILL.md at skills/name/SKILL.md for each catalog entry.

Skills must remain repository-only. Do not add personal machine setup, agent orchestration, or unrelated application workflows.

A skill can offer optional, read-only sub-agent fan-out to gather evidence. The skill must also work without sub-agents.

## Development notes

- Use Python 3.12 and the standard library where practical.
- Keep every skill self-contained.
- Add evals for positive behavior, negative scope, and safety guardrails.
- Make each skill ask for approval before it changes GitHub settings, deletes data, or publishes. Ship safe defaults in templates.
- Check each claim about a third-party tool against its primary documentation, and cite the source in the skill's references.
- Record the import source and adaptations of a skill in PROVENANCE.md.
- Use Conventional Commits.
