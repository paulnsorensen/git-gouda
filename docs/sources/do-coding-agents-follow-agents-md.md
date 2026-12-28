# Do Coding Agents Follow AGENTS.md? The Effect of Policy Wording on Instruction Compliance

The arXiv preprint 2611.04367, published November 2026 and last verified 2026-12-28, supports the claim that conditional phrasing of a rule lowers compliance, and that a reason added to a direct rule did not change compliance on the strongest model tested.
Canonical source: [Do Coding Agents Follow AGENTS.md? The Effect of Policy Wording on Instruction Compliance](https://arxiv.org/html/2611.04367)

## What the policy wording study measured

The policy wording study inserted one policy into an agent context file in four writing styles. It ran four combinations of harness and model. Source: section 3.

- On Claude Code with claude-opus-5, "compliance was 78.0% and 77.2% for Prescriptive and Explanatory but only 64.2% for Conditional".
- On that model, "adding a reason to a direct instruction made no difference".
- Conditional was followed less often than Prescriptive and Explanatory in all three combinations with a significant effect.
- The best style differs by model. Prescriptive was best on claude-sonnet-5, and Explanatory was best on gpt-oss-120b.
- For Qwen3-Coder-Next, compliance stayed below 1.5% in every style.

The paper concludes that "a style chosen for one agent cannot be assumed to transfer to another".

## Limits of the policy wording study

The policy wording study names four limits. Source: section 5.

- It used one text for each style, so a style is confounded with its one wording.
- It inserted one policy, a marker comment. The rates "are specific to this kind of policy and this criterion".
- It excluded sessions in which no Python function changed. That exclusion raises the reported levels.
- The 86 tasks come from 10 repositories.

The policy can be checked mechanically. The study does not test a rule that needs judgment, and it does not test whether a reason helps in a case that the rule did not foresee.

The wiki uses this source in [rule wording evidence](../rule-wording-evidence.md).

_Source: capture of the canonical source, fetched 2026-12-28 · Updated: 2026-12-28 · Supersedes: none._
