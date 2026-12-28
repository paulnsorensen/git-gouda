# Instruction Adherence in Coding Agent Configuration Files: A Factorial Study of Four File-Structure Variables

The arXiv preprint 2605.10039, published May 2026 and last verified 2026-12-28, supports the claim that the size and structure of an instruction file showed no detectable effect on adherence, and that adherence falls as a session produces more code.
Canonical source: [Instruction Adherence in Coding Agent Configuration Files: A Factorial Study of Four File-Structure Variables](https://arxiv.org/abs/2605.10039)

## What the factorial study found about file structure

The factorial study changed four variables of an instruction file: file size, instruction position, file architecture, and contradictions in adjacent files. It measured compliance with one trivial annotation rule across 1,650 Claude Code sessions. Source: abstract.

- "None of the four structural variables or three two-way interactions produces a detectable contrast after multiple-testing correction."
- Bayes factors support the null result for size and for conflict. The null results for position and architecture are failures to reject, without that support.

## What the factorial study found inside a session

The factorial study reports its largest effect inside a session: "each additional function the agent generates is associated with approximately 5.6% lower odds of compliance per step (OR = 0.944)". The relationship is not constant across the session. The authors found it during analysis and did not specify it in advance.

## Limits of the factorial study

The research run of 2026-12-28 read only the abstract of the factorial study. The rule was one trivial annotation. Most sessions used Sonnet 4.6, on two TypeScript codebases and five tasks. The result does not show that file size has no effect on a harder rule or on another model.

The wiki uses this source in [instruction delivery evidence](../instruction-delivery-evidence.md).

_Source: capture of the canonical source, fetched 2026-12-28 · Updated: 2026-12-28 · Supersedes: none._
