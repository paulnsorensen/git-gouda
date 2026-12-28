# Quality gates

Run only the checks that exercise your change locally. CI runs the full gate, `just ci`, on every pull request.[^1][^2] Commit `e996a31` (#23) set this local-focus rule.[^3]

## Full gate

Do not run `just build`, `just ci`, or `prek run --all-files` locally unless someone explicitly asks. This rule is for agents.[^4] `CONTRIBUTING.md` allows human contributors to run the full gate locally.[^2]

## What to run

| Change | Check |
| --- | --- |
| Anything in `skills/` | `python3 .github/scripts/validate_skills.py` and `python3 .github/scripts/validate_evals.py`.[^5] |
| A bundled skill script | Run that script with `--self-test`.[^6] |
| `validate_skills.py`, `check_hooks.py`, or `validate_evals.py` in `.github/scripts/` | The matching test file there: `test_validate_skills.py`, `test_check_hooks.py`, or `test_validate_evals.py`.[^7] |
| The safe-settings `settings.yml`, the pr-title-lint `pr-title.yml`, or the bot-dependency-automerge `renovate-automerge.json` template | `python3 .github/scripts/test_templates.py`. This test reads only these three files. It does not read the other templates, for example `dependabot-automerge.yml`.[^8] |
| The ci-optimize helper | `python3 -m unittest discover -s .github/scripts/ci_optimize_tests -t .github/scripts -p 'test_*.py'`.[^9] |
| Prose only, outside `skills/` | No local check.[^10] |

For a bug fix, show the focused test failing before the fix and passing after it.[^11]

## PyYAML

`validate_skills.py` needs PyYAML. If PyYAML is not installed, run the validator with `uv`:[^12]

```bash
uv run --no-project --with pyyaml python .github/scripts/validate_skills.py
```

`test_templates.py` also imports yaml.[^13]

## Hooks and claims

Never bypass mandatory hooks. Never claim a gate passed when it did not run.[^14]

## How the full gate runs

`just build` and `just ci` share one recipe, `_gate`, with two modes: `fix` and `check`.[^15] `just build` fixes Markdown and YAML format and runs prek in the working tree. `just ci` only checks.[^16]

The gate runs these steps in order. It stops at the first failure and prints only that step's output.[^17]

- markdownlint
- yamlfmt
- yamllint
- validator tests
- hook tests
- eval tests
- template tests
- ci-optimize tests
- validate_skills
- validate_evals
- script self-tests
- hooks

## Gotchas

- Some prek hooks change files, such as trailing-whitespace and end-of-file-fixer.[^18] So `just ci` runs `.github/scripts/check_hooks.py`. The script copies the files to a temporary git repository, runs the hooks there, and fails when a hook fails or changes a file.[^19]
- The snapshot takes only files that git tracks (`git ls-files -c`). A new file that is not added to git is not checked by that step.[^20]
- The snapshot step refuses a tracked symlink and fails.[^21]

## Markdown lint

Markdown lint covers `**/*.md`. That includes this wiki.[^22] The rules MD013 (line length), MD040 (fence language), and MD060 (table column style) are off.[^23]

## Local tool versions

A full local gate needs just 1.44 or later. That version gives stable `[script]` support.[^24] Other tool versions are pinned in `.github/actions/setup-gate/action.yml:9-27`.[^25]

## Related pages

- [GitHub workflows](./github-workflows.md) covers the CI side.
- [Skill anatomy](./skill-anatomy.md) covers what the skill validator checks.
- [Skill evals](./skill-evals.md) covers what the eval validator does not prove.

[^1]: `AGENTS.md:7-10`
[^2]: `CONTRIBUTING.md:16`
[^3]: Commit `e996a31` (#23)
[^4]: `AGENTS.md:10`
[^5]: `AGENTS.md:11`
[^6]: `justfile:31-32`
[^7]: `justfile:24-26`
[^8]: `.github/scripts/test_templates.py:14-18`, `.github/scripts/test_templates.py:21-66`
[^9]: `justfile:28`
[^10]: `AGENTS.md:9`
[^11]: `AGENTS.md:8`
[^12]: `AGENTS.md:12`
[^13]: `.github/scripts/test_templates.py:10`
[^14]: `AGENTS.md:13`
[^15]: `justfile:3-9`
[^16]: `justfile:16-22`, `justfile:33-37`
[^17]: `justfile:12-37`
[^18]: `prek.toml:4-15`
[^19]: `.github/scripts/check_hooks.py:45-97`
[^20]: `.github/scripts/check_hooks.py:15-26`
[^21]: `.github/scripts/check_hooks.py:23-25`
[^22]: `justfile:17-20`
[^23]: `.markdownlint.jsonc:1-13`
[^24]: `CONTRIBUTING.md:10`
[^25]: `.github/actions/setup-gate/action.yml:9-27`

_Source: repository files and commit history · Updated: 2026-12-28 · Supersedes: none._
