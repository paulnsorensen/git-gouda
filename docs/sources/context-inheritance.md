# Context Inheritance: A Git-Native Architecture and Pre-registered Study of Repository Context for AI Coding Agents

The author page of a workshop paper, published 2026-10-08 and last verified 2026-12-28, supports the claim that context written by a stronger model helped a small model find the correct code, with no confirmed gain in fixed bugs for a frontier agent.
Canonical source: [Context Inheritance: A Git-Native Architecture and Pre-registered Study of Repository Context for AI Coding Agents](https://pavelkerbel.com/papers/context-inheritance)

## What the context inheritance study found

The Context Inheritance study used SWE-bench Verified to test who writes repository context, which agent reads it, and how it is delivered. Source: section "What the study found".

- On tasks that share project constraints, the code-localization accuracy of a small local model rose from 21.1% to 47.2% with context that a frontier model wrote.
- The lessons that the small model wrote for itself brought no improvement.
- For a frontier agent, lessons from failures showed a higher resolve rate, but the difference "did not remain significant" after correction for multiple comparisons.
- On a broad random sample, no context delivery improved the resolve rate of the frontier agent.

## Limits of the context inheritance page

The Context Inheritance page is the summary by the authors. The research run of 2026-12-28 did not read the full paper. The strongest result is about locating code, not about fixing bugs.

The wiki uses this source in [agent instruction adherence research](../agent-instruction-adherence-research.md).

_Source: capture of the canonical source, fetched 2026-12-28 · Updated: 2026-12-28 · Supersedes: none._
