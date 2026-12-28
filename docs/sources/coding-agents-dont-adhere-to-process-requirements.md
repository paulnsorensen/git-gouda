# Coding Agents (Don't) Adhere to Process Requirements

The arXiv preprint 2612.12229, published 2026-12-09 and last verified 2026-12-28, supports the claim that coding agents follow about half or fewer of the process rules they are given, and that they do much of the required work without the rule.
Canonical source: [Coding Agents (Don't) Adhere to Process Requirements](https://arxiv.org/html/2612.12229)

## What the process requirements study measured

The process requirements study extracted 771 process requirements from 51 instruction sources. It ran four models with mini-SWE-agent on 100 SWE-bench Pro tasks, with the original requirements and with changed ones. Source: abstract.

- With the original requirements, "the four models follow only 38.4%-52.5% of the evaluated requirements on average".
- When a requirement was removed from the prompt, adherence to it fell, "but agents still adhere to it at 28.2%-42.4%".
- When a requirement was reversed, adherence to the revised version was lower.

The second result means that part of observed adherence is the default behavior of the model. That reading is an inference of this wiki, not a statement of the paper.

## Limits of the process requirements study

The process requirements study uses one agent scaffold and one benchmark. A rule that is never triggered in a run counts as followed. Source: appendix G.1. The study tests process rules, such as reproducing a bug before an edit. It does not test architecture rules or a statement of goals.

The wiki uses this source in [agent instruction adherence research](../agent-instruction-adherence-research.md).

_Source: capture of the canonical source, fetched 2026-12-28 · Updated: 2026-12-28 · Supersedes: none._
