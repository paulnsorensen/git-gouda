# Instruction delivery evidence

Where and when a rule reaches a coding agent showed larger effects than the structure of the instruction file. In one study, a rule given immediately before the task was broken in 1.7% of runs, against 38.1% for the same rule in `AGENTS.md`. Adherence also fell inside a session and after context compaction. Each effect comes from one preprint.

This page is part of the [agent instruction adherence research](./agent-instruction-adherence-research.md).

## Distance between the rule and the task

The preprint [I Told You Not To](./sources/i-told-you-not-to.md) changed where a policy was placed for a coding agent. `speculating`

- With the policy earlier in the conversation, 32.8% of runs had a violation.
- With the policy in `AGENTS.md` in the system prompt, 38.1% did.
- With the policy immediately before the task, 1.7% did.

The comparison of `AGENTS.md` with the policy next to the task is exploratory and confounded. The conditions also differ in message role and run date. The study used one open-weight model in the OpenClaw harness, and its tasks were selected to elicit violations.

## Context compaction

The same I Told You Not To study measured violations after context compaction. After one and two compactions, violation rates reached 49.4% and 84.4%. The rate without any policy was near 90.0%. `speculating`

After one compaction, the rules file did better than a rule in chat (43.3% against 55.0%), because the file still held the text word for word. It still did far worse than the rule next to the task. The compaction is that of OpenClaw, not of Claude Code or Codex.

## Decline inside a session

The preprint [Instruction Adherence in Coding Agent Configuration Files](./sources/instruction-adherence-factorial-study.md) found that compliance falls as a Claude Code session produces more code. Each additional function that the agent generated had about 5.6% lower odds of compliance. `speculating`

The relationship is not constant across the session. The authors found it during analysis and did not specify it in advance.

## File size and file structure

The same factorial study found no detectable effect of four structure variables of an instruction file: file size, rule position, file architecture, and conflicting files. Bayes factors support the null result for size and for conflict only. `speculating`

This result conflicts with vendor guidance. [How Claude remembers your project](./sources/how-claude-remembers-your-project.md) says to target under 200 lines for each file, because "Longer files consume more context and reduce adherence." The conflict is open.

- The vendor gives no data.
- The study measured one trivial annotation rule, mostly on one model. The research run read only its abstract.

The context cost of a long file is not in dispute. Only the effect on adherence is.

## Delivery at the point of work

Harness documentation describes mechanisms that deliver a rule when the agent reaches the relevant work, not at session start. `certain` for what the products do.

- Claude Code path-scoped rules load only when the agent works with matching files, according to How Claude remembers your project.
- A blocking hook can return its reason to the model, according to [Automate actions with hooks](./sources/automate-actions-with-hooks.md).
- Kiro loads a steering file by file pattern or by request, according to the [Kiro steering documentation](./sources/kiro-steering-documentation.md).

No source measures these mechanisms against a rule in the root file. The I Told You Not To result is the nearest evidence, and it comes from another harness.

_Source: research run of 2026-12-28 over the sources linked on this page · Updated: 2026-12-28 · Supersedes: none._
