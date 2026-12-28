# Rule enforcement evidence

A rule that a check can express was followed in every run of one experiment when a test encoded it. Rules that no test encoded were broken at the same rate with and without the tests. Harness vendors say the same about their products: an instruction file is context, and a rule that cannot bend belongs in a hook, a lint, or a test. Prose stays the place for the reason behind a rule.

This page is part of the [agent instruction adherence research](./agent-instruction-adherence-research.md).

## Architecture tests against prose rules

The preregistered preprint [Death by a Thousand Imports](./sources/death-by-a-thousand-imports.md) measured architecture rules that were written as tests. `speculating`

- Without the tests, 6 of 96 tickets introduced a rule violation. With the tests, no ticket did.
- Rules that no test encoded were broken on 9.4% of tickets in both conditions.
- The tests did not change correctness or cost. No agent weakened, skipped, or deleted a test.

The authors maintain the tool under test. The result rests on 6 events, and five of them came from one project and one rule.

In the same experiment, eight to ten short prose rules that matched the code exactly also prevented violations. The paper gives no rate for that arm and says that the experiment does not test instruction files.

## What harness vendors say about enforcement

Claude Code documentation states that an instruction file does not enforce a rule. `certain` for the product behavior.

- [How Claude remembers your project](./sources/how-claude-remembers-your-project.md): "Claude treats CLAUDE.md files as context, not enforced configuration".
- [Best practices for Claude Code](./sources/best-practices-for-claude-code.md): "If it's a rule that can't bend, turn it into a hook or a deny rule." The same page says that Claude is allowed to decide that a guideline does not apply.
- [Automate actions with hooks](./sources/automate-actions-with-hooks.md): a `PreToolUse` hook that denies a tool call blocks it in every permission mode. The reason reaches the model only for some events.

These statements are recommendations and product facts. They are not measured effects.

## What a runtime checker caught

The preprint [I Told You Not To](./sources/i-told-you-not-to.md) tested a runtime checker that approves or denies each tool call of a coding agent. The checker reduced violating runs from 74 to 10 across 100 matched pairs. It denied 157 of 174 deletions and workflow edits, and none of 13 scanner suppressions and stubs. `speculating`

A checker without task context therefore missed the violations that depend on the task. The unchecked runs ran on different days, and the study did not evaluate task completion.

## How teams moved rules from prose into code

Two reports describe teams that moved a rule from prose into code after the prose failed. Both are `speculating`.

- The case study [Lessons Outlive Their Failures](./sources/lessons-outlive-their-failures.md) counted 118 agent failures in one repository. A prose rule fixed 23 of them, executable code fixed 38, and a direct correction of a document fixed 57.
- OpenAI's report [Harness engineering: leveraging Codex in an agent-first world](./sources/harness-engineering-leveraging-codex.md) says: "When documentation falls short, we promote the rule into code".

The expert article [Harness engineering for coding agent users](./sources/harness-engineering-for-coding-agent-users.md) adds that rules in advance and checks afterward each fail when used alone. That article is opinion.

## The reason in the failure message

Three sources recommend that the failure of a check carries the reason for the rule and the repair. No source measures such a message against a bare failure. `speculating`

- Death by a Thousand Imports: "Put the rationale in the test name."
- The OpenAI report: the team writes lint error messages "to inject remediation instructions into agent context".
- The martinfowler.com article: "custom linter messages that include instructions for the self-correction".

## What prose still does

The enforcement evidence does not remove the instruction file. Death by a Thousand Imports says that instruction files "are the right place to explain why the architecture looks the way it does" and to tell an agent that the tests exist. Its advice is: "Explain intent in prose and enforce structure in code."

For the content of that prose, see [instruction file content evidence](./instruction-file-content-evidence.md).

_Source: research run of 2026-12-28 over the sources linked on this page · Updated: 2026-12-28 · Supersedes: none._
