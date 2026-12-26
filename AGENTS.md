# Agent Instructions for git-gouda

This document guides agents and automation working in this repository.

## Quality gates

- Run only tests that exercise the changed code.
- For bug fixes, show the focused test failing before the fix and passing after it.
- Skip local checks for prose-only changes.
- Leave the full test suite and repository-wide checks to CI. Run them locally only when explicitly requested. This includes `just build`, `just ci`, and `prek run --all-files`.
- Never bypass mandatory hooks. Do not claim a gate passed when it did not run.

## Repository scope

The README.md skill table is the catalog source of truth. Keep exactly one SKILL.md at skills/name/SKILL.md for each catalog entry.

Skills must remain repository-only. Do not add personal machine setup, agent orchestration, or unrelated application workflows.

## Development notes

- Use Python 3.12 and the standard library where practical.
- Keep every skill self-contained.
- Add evals for positive behavior, negative scope, and safety guardrails.
- Keep source provenance in the skill directory or catalog.
- Use Conventional Commits.
