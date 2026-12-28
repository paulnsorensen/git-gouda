# Rule staleness evidence

One six-week case study found that rules for coding agents can outlive the failures that they were written for. Three of four replayed failures did not recur on a newer model, with or without the rule. Stale documentation was the largest failure class in the same study. The evidence is one repository, so it is `speculating`.

This page is part of the [agent instruction adherence research](./agent-instruction-adherence-research.md).

## Rules that outlive their failures

The case study [Lessons Outlive Their Failures](./sources/lessons-outlive-their-failures.md) replayed five past agent failures in isolated clones, with and without the fix for each. On a newer model, the agent finished four of the five tasks. "In three of those four, the failure did not happen, with or without its fix."

Only one failure came back without its check, and that check was executable code. The author concludes that a rule set needs a test of its rules from time to time, and that obsolete rules must be retired.

## Stale documentation as a failure class

The Lessons Outlive Their Failures case study kept a ledger of 118 agent failures. Stale documentation "was the largest failure class (48 of 118)". 35 of those were found on one audit day.

Vendor documentation gives matching advice. [How Claude remembers your project](./sources/how-claude-remembers-your-project.md) says to review instruction files periodically "to remove outdated or conflicting instructions", because Claude can pick one of two conflicting instructions arbitrarily.

## Rule text that grows under a size cap

The Lessons Outlive Their Failures case study measured rule text over 41 days. A lint check capped the size of the always-loaded `AGENTS.md`. "Total rule text did not shrink when the cap came in." The rules moved into skill files and nested directory rules, and the total grew about 3.5 times.

A size cap on the root file therefore moves text. It does not retire rules.

## How to keep a document from going stale

The essay [ARCHITECTURE.md](./sources/architecture-md.md) gives one rule against stale architecture text: "only specify things that are unlikely to frequently change." It also says not to try to keep the document synchronized with the code.

This advice and the case study are consistent if the document holds only facts that rarely change. That reading is an inference of this wiki.

## Limits of the staleness evidence

The rule staleness evidence comes from one author and one repository, with three runs for each replay condition. The author reports the results as exploratory. No source says which rules of another repository are obsolete. Only a replay of the original task can show that.

_Source: research run of 2026-12-28 over the sources linked on this page · Updated: 2026-12-28 · Supersedes: none._
