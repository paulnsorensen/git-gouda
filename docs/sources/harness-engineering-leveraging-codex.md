# Harness engineering: leveraging Codex in an agent-first world

OpenAI's experience report, undated and last verified 2026-12-28, supports the claim that one team keeps its principles in the repository and enforces its invariants with lints and structural tests.
Canonical source: [Harness engineering: leveraging Codex in an agent-first world](https://openai.com/index/harness-engineering/)

## What the OpenAI report says about documentation

The Harness engineering report describes a product that agents wrote. The team learned to "give Codex a map, not a 1,000-page instruction manual".

- The repository indexes its design documentation, which includes "a set of core beliefs that define agent-first operating principles".
- Architecture documentation "provides a top-level map of domains and package layering".

## What the OpenAI report says about enforcement

The Harness engineering report says that documentation alone does not keep an agent-written codebase coherent.

- "By enforcing invariants, not micromanaging implementations, we let agents ship fast without undermining the foundation."
- The team enforces rules with custom lints and structural tests. "Because the lints are custom, we write the error messages to inject remediation instructions into agent context."
- "When documentation falls short, we promote the rule into code".

## Limits of the OpenAI report

The Harness engineering report describes one team and has no control group. It does not give the text of the core beliefs. The page shows no publication date. It gives no measurement of the remediation messages.

The wiki uses this source in [rule enforcement evidence](../rule-enforcement-evidence.md), [instruction file content evidence](../instruction-file-content-evidence.md), and [principle and decision record formats](../principle-and-decision-record-formats.md).

_Source: capture of the canonical source, fetched 2026-12-28 · Updated: 2026-12-28 · Supersedes: none._
