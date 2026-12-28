# Agent instruction adherence research

Research that was read on 2026-12-28 supports a split by enforcement, not one better instruction file. A rule that a check can express holds when a check encodes it. A rule in prose is context that an agent can set aside. The overall confidence is `speculating`, because each measured effect comes from one preprint, and almost every measured rule is mechanical.

This page is the entry point for that evidence. The agents-md skill audits instruction files such as `AGENTS.md`, and this evidence informs it (`skills/agents-md/SKILL.md`). These evidence pages record what the sources say. The decisions for the skill are on [agents-md adherence decisions](./agents-md-adherence-decisions.md).

## How to read the confidence labels

The adherence research pages use two confidence labels.

- `certain`: a primary source states how its own product behaves or what its own format contains.
- `speculating`: the claim comes from one preprint, one experience report, or an opinion.

A research run of 2026-12-28 collected the sources, and a separate pass checked each quoted claim against the saved text of its source. Each source has one page under `sources/`.

## How often agents follow written rules

Measured adherence of coding agents to written rules is low to moderate, and part of it is not caused by the rule.

- The preprint [Coding Agents (Don't) Adhere to Process Requirements](./sources/coding-agents-dont-adhere-to-process-requirements.md) found that four models followed 38.4% to 52.5% of process rules. After a rule was removed, the agents still did the required thing 28.2% to 42.4% of the time. `speculating`
- The preprint [Canaries in the Harness](./sources/canaries-in-the-harness.md) found that compliance with a rule which a script can check does not predict compliance with a rule that needs judgment. `speculating`
- The author page for [Context Inheritance](./sources/context-inheritance.md) reports that context from a stronger model helped a small model find the correct code. It reports no confirmed gain in fixed bugs for a frontier agent. `speculating`

## What the evidence pages cover

The adherence evidence is split into one page for each question.

- Does a check work better than prose? Read [rule enforcement evidence](./rule-enforcement-evidence.md).
- What belongs in the prose? Read [instruction file content evidence](./instruction-file-content-evidence.md).
- Does it matter where and when the rule reaches the agent? Read [instruction delivery evidence](./instruction-delivery-evidence.md).
- Does the wording of a rule matter? Read [rule wording evidence](./rule-wording-evidence.md).
- Do rules go stale? Read [rule staleness evidence](./rule-staleness-evidence.md).
- Which formats record principles and decisions? Read [principle and decision record formats](./principle-and-decision-record-formats.md).

## What no source tests

No source in the adherence research tests a goal, an ethos statement, or an architecture-intent rule against an agent outcome. Almost every measured rule is mechanical: a marker comment, a forbidden command, an import boundary, or a process step. The canary study is the exception. It includes three rules that need judgment, and it tests no technique on them. For a rule that needs judgment, the effect of any technique on these pages is not known.

## Conflicts in the evidence

The adherence sources disagree in five places. None of the conflicts is resolved.

| One side | Other side | Status |
| --- | --- | --- |
| Claude Code documentation: longer files reduce adherence. | The factorial study: file size shows no detectable effect. | Open. The vendor gives no data. The study used one trivial rule. See [instruction delivery evidence](./instruction-delivery-evidence.md). |
| Anthropic's prompting guide: a reason lets the model generalize. | The policy wording study: a reason made no difference on the strongest model. | Open. The study does not test generalization. See [rule wording evidence](./rule-wording-evidence.md). |
| The architecture-test preprint: short accurate prose rules prevented violations. | The process requirements study: about half of the rules or fewer were followed. | Not a direct conflict. The rules, harnesses, and models differ. |
| Claude Code documentation: do not describe the architecture. | OpenAI's report: keep a top-level architecture map in the repository. | The vendors differ. Both keep the root file short. See [instruction file content evidence](./instruction-file-content-evidence.md). |
| The ARCHITECTURE.md essay: do not try to keep the document synchronized with the code. | The rules case study: stale documentation was the largest failure class. | Consistent if the document holds only facts that rarely change. See [rule staleness evidence](./rule-staleness-evidence.md). |

## Topics that the research did not cover

The adherence research run of 2026-12-28 read no primary text on these topics, so the wiki makes no claim about them.

- Enforcement at review time by a model.
- Hooks in harnesses other than Claude Code.
- Import and boundary linters such as import-linter, eslint-plugin-boundaries, and dependency-cruiser.
- Cursor rules. The saved page carried the branding of another product.
- The MADR template, the Cline Memory Bank, and the practice of written tenets.

_Source: research run of 2026-12-28 over the sources linked on this page · Updated: 2026-12-28 · Supersedes: none._
