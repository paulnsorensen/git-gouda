# Canaries in the Harness: Investigating Instruction Compliance in Coding Agents

The arXiv preprint 2612.30697, a preliminary study of December 2026 last verified 2026-12-28, supports the claim that compliance with a rule that a script can check does not predict compliance with a rule that needs judgment.
Canonical source: [Canaries in the Harness: Investigating Instruction Compliance in Coding Agents](https://arxiv.org/html/2612.30697)

## What the canary study measured

The Canaries in the Harness study planted one instruction that a script can check, the canary, in each policy. It then compared canary failure with failure of the other instructions. Source: abstract.

- The study covers 311 completed GPT-4.1 mini runs on 42 tasks, with seven checkable obligations and three rules that need judgment.
- Canary failure coincided most strongly with omitted commits (85% against 39%).
- The differences were smaller for other checkable obligations, "and almost none for the three rules that need judgment".

## What the canary study found in public instruction files

The Canaries in the Harness study fetched 22 `AGENTS.md` or `CLAUDE.md` files from well-known open-source projects and classified their 993 lines. "Only 12% of the rule lines oblige or forbid an action." The other lines concern procedure, code content and style, or communication. Source: section III-A.

## Limits of the canary study

The Canaries in the Harness study calls itself preliminary. It used one model. The policies were synthetic: the authors built them to resemble instruction files. Two model sessions, not people, classified the 993 lines.

The wiki uses this source in [agent instruction adherence research](../agent-instruction-adherence-research.md) and [instruction file content evidence](../instruction-file-content-evidence.md).

_Source: capture of the canonical source, fetched 2026-12-28 · Updated: 2026-12-28 · Supersedes: none._
