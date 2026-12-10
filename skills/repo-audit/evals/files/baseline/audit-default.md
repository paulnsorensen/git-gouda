# Recorded audit: default run

Output of `python3 skills/repo-audit/scripts/repo_audit.py --markdown` from the repository root. The run used no `--github` flag. The script exited with code 0.

| Check | Status | Evidence | Route to |
| --- | --- | --- | --- |
| prek | missing | prek.toml and .pre-commit-config.yaml not found | prek |
| oss-hygiene | warn | present 2/7; missing: CODE_OF_CONDUCT.md, SECURITY.md, .github/ISSUE_TEMPLATE, PULL_REQUEST_TEMPLATE, .github/dependabot.yml; workflows: scorecard=no, codeql=no, dependency-review=no | oss-hygiene |
| gh-bootstrap | missing | .github/release.yml not found; run with --github for merge settings and ruleset checks | gh-bootstrap |
| safe-settings | skipped | .github/settings.yml not found (informational; org-wide settings-as-code is opt-in) | safe-settings |
| config-review-bot | missing | .coderabbit.yaml not found | config-review-bot |
| release | warn | tags: 3; CHANGELOG.md not found | release |
| justfile | pass | found justfile | justfile |
| ci-optimize | skipped | 0/1 workflows set concurrency: (informational) | ci-optimize |
| build-optimize | skipped | needs measured wall-time data; not computable from a static audit | build-optimize |
| github-copilot-repo-instructions | missing | copilot-instructions.md=False, scoped instructions=False | github-copilot-repo-instructions |
| codeowners | missing | CODEOWNERS not found in root, docs/, or .github/ | codeowners |
| actions-pinning | warn | 0/2 refs pinned to a 40-hex SHA; unpinned: actions/checkout@v4, actions/setup-python@v5 | actions-pinning |
| pr-title-lint | missing | no workflow references action-semantic-pull-request or commitlint | pr-title-lint |
| labels-as-code | missing | .github/labels.yml and .github/labeler.yml not found | labels-as-code |
| repo-attributes | warn | present 1/3; missing: .gitattributes, .editorconfig | repo-attributes |
| branch-cleanup | skipped | requires --github to read delete_branch_on_merge | branch-cleanup |
| agents-md | pass | 1840 bytes, 52 lines | agents-md |
