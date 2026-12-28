# Agents-md adherence decisions

The agents-md skill keeps a one-line reason at each rule, moves longer rationale into a decision record, warns about decision records that `AGENTS.md` does not name, and does not check the wording of a rule. The owner made these six decisions on 2026-12-28. Each one rests on the [agent instruction adherence research](./agent-instruction-adherence-research.md), whose overall confidence is `speculating`.

This repository has no decision directory. The owner decided that these records live in the wiki.

## ADR-001: a one-line reason stays at the rule

The agents-md content checklist keeps a one-line reason and a rejected alternative inline at the rule. Dated history and long rationale go to a decision record that `AGENTS.md` names.[^1]

- Rejected alternative: keep all rationale out of `AGENTS.md`, in decision records only.
- Reason: the sources say that prose must hold what the code cannot show. See [instruction file content evidence](./instruction-file-content-evidence.md).
- Limit: no source tests this content against an agent outcome. The effect of a reason at the rule is an open conflict. See [rule wording evidence](./rule-wording-evidence.md).

## ADR-002: the check script warns about unnamed decision records

The agents-md check script prints a `WARN decision records` line when a conventional decision directory exists and `AGENTS.md` names none. The report gains the fields `decision_dirs` and `decision_pointer_missing`. The exit code does not change.[^2]

- Rejected alternative: audit guidance only, with no script change.
- Reason: an agent cannot read records that it does not know about. See [principle and decision record formats](./principle-and-decision-record-formats.md).
- Directory list: `docs/adr`, `docs/adrs`, `docs/decisions`, `doc/adr`, `adr`, and `decisions`. The owner added `doc/adr`. No source read on 2026-12-28 confirms which tool uses that directory by default.
- Limit: the warning can be wrong when a directory named `adr` or `decisions` holds other content. A backticked name without a slash is not a pointer, and a pointer must be relative to the directory of the checked file.

## ADR-003: no wording check in the script

The agents-md check script does not report on emphasis markers or on conditional phrasing, and its report has no wording field.[^3]

- Rejected alternative: a script warning for emphasis markers and conditional rules.
- Reason: the best wording style differs by model. The vendor statement on emphasis markers covers Claude models only and has no measurement. A wording rule for a file that several harnesses read therefore has weak support. See [rule wording evidence](./rule-wording-evidence.md).

## ADR-004: the template gains two sections

The agents-md template has a "Decisions and pitfalls" section with three placeholders. It also has an optional "Principles" section for non-goals and a ranked order of trade-offs, marked "Delete if unused".[^4]

- Rejected alternative: the "Decisions and pitfalls" section only.
- Reason: not recorded. The owner chose the variant with the "Principles" section.
- Limit: no source measures a "Principles" section against an agent outcome, and no published format that the research read asks for non-goals or a ranked order of trade-offs. The content checklist states this limit.[^5]

## ADR-005: reason-bearing history becomes a decision record

When the agents-md audit finds dated history or long rationale that gives the reason for a current rule, it pares the text down to the rule and at most a one-line reason. It shows a decision record with the removed detail in the same diff, writes the record after the owner approves the diff, and links the pared-down line to it. History that explains no current rule is removed.[^6]

- Rejected alternatives: leave the history in place until a record holds it; keep all dated history; propose the record text and never write the record.
- Reason: the owner wanted the line to be efficient, with a link to a record for an agent that needs the detail.
- This is the one exception to the rule that the skill edits only instruction files.

The decision record write has four guards.

- The skill writes the record only after the owner approves the diff.
- The skill never changes or deletes an existing record.
- When no decision directory exists, the skill asks where records go and creates no directory first.
- When the owner rejects the record, the line gets no link and the report shows the record text.

## ADR-006: a directory rule moves to a nested file with a root pointer

For a rule that applies to one directory, the agents-md skill recommends a nested `AGENTS.md` and a one-line pointer to it in the root file. The root file keeps no copy of the rule, also for a harness that does not yet load nested files.[^7]

- Rejected alternative: keep a one-line copy of the rule in the root file for a harness that does not load nested files by default.
- Reason: the owner chose the forward-looking rule.
- Cost: a harness that does not load a nested file by default reads only the pointer.
- A rule for one file pattern does not move to a nested file. The skill recommends a path-scoped mechanism where its harness matrix names one.
- Limit: no source measures these mechanisms against a rule in the root file. See [instruction delivery evidence](./instruction-delivery-evidence.md).

## What the adherence decisions do not cover

The agents-md adherence decisions leave out three topics that the research did not cover: enforcement at review time by a model, hooks of harnesses other than Claude Code, and named import or boundary linters. The skill recommends a check and does not write one.[^8]

[^1]: `skills/agents-md/references/content-checklist.md:18-55`, `skills/agents-md/references/content-checklist.md:59-64`
[^2]: `skills/agents-md/scripts/agents_md_check.py:209-222`, `skills/agents-md/SKILL.md:153-165`
[^3]: `skills/agents-md/SKILL.md:167-168`, `skills/agents-md/references/content-checklist.md:234-243`
[^4]: `skills/agents-md/assets/AGENTS.md.template:23-35`
[^5]: `skills/agents-md/references/content-checklist.md:257-266`
[^6]: `skills/agents-md/SKILL.md:217-241`, `skills/agents-md/SKILL.md:280-282`
[^7]: `skills/agents-md/SKILL.md:324-350`
[^8]: `skills/agents-md/SKILL.md:243-259`

_Source: owner decisions of 2026-12-28 and the skill files cited above · Updated: 2026-12-28 · Supersedes: none._
