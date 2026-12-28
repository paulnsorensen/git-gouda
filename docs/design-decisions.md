# Design decisions

This page records decisions that shape the [skill catalog](./repository-scope.md). Some are repository rules. Others are choices in one or two skills, and those sections name the skill.

## Approval before a remote or destructive change

Each skill must ask for approval before it changes GitHub settings, deletes data, or publishes. Its templates must ship safe defaults.[^1]

Examples:

- Release asks before it pushes a tag and before it creates a release.[^2]
- Branch-cleanup prints delete commands. It runs none without authorization for that exact batch.[^3]
- Safe-settings ships its labels block commented out. The tool deletes every unlisted label across the organization during a full sync.[^4]

## A waiver is not an approval

The agents-md skill always shows a diff and waits for approval. This holds even when the user says to skip the diff.[^5] Commit `2133b21` (#10) closed the gap.[^6]

## Unknown is not safe

Two skills do not treat a failed query as permission. `AGENTS.md` does not state this as a rule for every skill.

The branch-cleanup skill fails closed when the rules query or the pull request query fails.[^7]

The bot-dependency-automerge skill reports a null value or HTTP 404 as `unknown`, not as `false` or `none`. Both mean missing permission.[^8]

## No merge queue by default

gh-bootstrap defaults to a ruleset with pull request and CI rules and no merge queue.[^9]

The skill gives two reasons. The variant without a queue is simpler and fits everyday solo work.[^9] A merge queue also needs an eligible repository: a public one that an organization owns, or a private one that an organization owns with GitHub Enterprise Cloud. A user-owned repository cannot use a queue, even when it is public.[^10]

The condition that changes this default is an explicit request. The user can ask for the queue variant.

## Arm auto-merge when the pull request opens

bot-dependency-automerge arms auto-merge when the pull request opens, while checks are pending.[^11] GitHub offers auto-merge only on a pull request that cannot merge yet. When nothing else blocks the pull request, a job that runs after the checks are green cannot arm it. The Dependabot template arms auto-merge only while a required check or review blocks the pull request. Required checks must exist first: without them, `gh pr merge --auto` can merge before CI finishes.[^11]

The origin was a daily routine. It reached most bot pull requests after CI was green and could not land them.[^12]

Major updates stay open for a human.[^13] See commit `954f3a3` (#14).[^14]

## Allow pull_request_target per file

Since 2026-12-02, GitHub blocks `pull_request_target` in public repositories unless an Actions event policy allows it. gh-bootstrap owns the guidance, because the policy is a setting of one repository.[^21] labels-as-code and oss-hygiene only point to it.

The skill allows only named workflow files that passed a safety check. It never allows all workflows, because that would also allow files that nobody checked. For the same reason, it does not add the event to an existing policy that targets all workflows.[^21]

A blocked run fails silently: it ends as `startup_failure` with no jobs. For this reason, the skill verifies with a real run, and `repo-audit --github` reports a workflow that no policy allows.[^22]

The policy list response omits `conditions` and `rules`, although the GitHub docs schema shows them. Both skills thus read each policy by id. A policy that they cannot read makes the state unknown.[^22]

## Adherence additions to the agents-md skill

The agents-md skill splits rules by enforcement, keeps a one-line reason at the rule, and warns about decision records that `AGENTS.md` does not name. Six owner decisions shape these additions. They have their own page: [agents-md adherence decisions](./agents-md-adherence-decisions.md).

## Harness-neutral skill text

Skill bodies do not depend on one agent product, so an install works across agents.[^15] For the skill layout, see [skill anatomy](./skill-anatomy.md).

The validator rejects known Claude-only terms outside a section scoped to Claude Code.[^16]

## No model or effort in manifests

Manifests omit `model` and `effort` by decision.[^17] For the provenance details, see [skill provenance](./skill-provenance.md).

The model-policy check of the external skillz tool keeps failing. That failure is accepted. Do not fix that finding.[^18]

The reason for the decision itself is not recorded.

## Primary sources for tool claims

Every claim about a third-party tool is checked against its primary documentation. The skill cites that documentation in its references.[^19] bot-dependency-automerge also labels each claim `certain` or `speculating`. It dates the check.[^20]

## Self-tests must not read the host repository

The agents-md check script once let its self-test see the git root of the host repository. The fix isolates the self-test.[^6]

[^1]: `AGENTS.md:28`
[^2]: `skills/release/SKILL.md:97`, `skills/release/SKILL.md:111`
[^3]: `skills/branch-cleanup/SKILL.md:80-91`
[^4]: `skills/safe-settings/SKILL.md:184`
[^5]: `skills/agents-md/SKILL.md:354-358`
[^6]: Commit `2133b21` (#10)
[^7]: Commit `7e9b55f` (#5)
[^8]: `skills/bot-dependency-automerge/SKILL.md:54`
[^9]: `PROVENANCE.md:26`, `skills/gh-bootstrap/SKILL.md:124`
[^10]: `skills/gh-bootstrap/SKILL.md:80`
[^11]: `skills/bot-dependency-automerge/SKILL.md:21-25`, `skills/bot-dependency-automerge/assets/dependabot-automerge.yml:59-65`
[^12]: `skills/bot-dependency-automerge/references/evidence.md:6-15`
[^13]: `skills/bot-dependency-automerge/SKILL.md:29`
[^14]: Commit `954f3a3` (#14)
[^15]: `PROVENANCE.md:32`
[^16]: `.github/scripts/validate_skills.py:72-89`
[^17]: `PROVENANCE.md:33`
[^18]: Commit `e036e03` (#17)
[^19]: `AGENTS.md:29`
[^20]: `skills/bot-dependency-automerge/references/evidence.md:4`
[^21]: `skills/gh-bootstrap/SKILL.md:144-156`, `skills/gh-bootstrap/references/actions-event-policy.md`
[^22]: `skills/repo-audit/scripts/repo_audit.py:171-226`

_Source: repository files and commit history · Updated: 2026-12-28 · Supersedes: none._
