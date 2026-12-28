# Rule wording evidence

One study found that a rule in conditional form ("If you ...") was followed less often than a direct rule, and that a reason added to a direct rule did not change compliance on the strongest model. The best wording style differs by model. Vendor guidance says that emphasis markers make current Claude models apply a rule too widely, with no measurement.

This page is part of the [agent instruction adherence research](./agent-instruction-adherence-research.md).

## Conditional phrasing

The preprint [Do Coding Agents Follow AGENTS.md?](./sources/do-coding-agents-follow-agents-md.md) wrote one policy in four styles and measured compliance. On Claude Code with claude-opus-5, compliance was 78.0% for the prescriptive style and 64.2% for the conditional style. The conditional style was lower in all three combinations of harness and model that showed a significant effect. `speculating`

## A reason added to a rule

The same policy wording study found that a reason added to a direct rule made no difference on claude-opus-5: 78.0% without the reason and 77.2% with it. `speculating`

Anthropic's guide [Prompting best practices](./sources/prompting-best-practices.md) recommends the reason: "Claude can generalize from the explanation." The guide gives no data.

The two sources do not test the same thing. The study measured one marker-comment rule that a script can check. It did not test whether a reason helps an agent in a case that the rule did not foresee. The conflict is open.

## Differences between models

The policy wording study found that the best style depends on the model. The prescriptive style was best on claude-sonnet-5, and the explanatory style was best on gpt-oss-120b. One open-weight model stayed below 1.5% compliance in every style. The paper concludes that "a style chosen for one agent cannot be assumed to transfer to another". `speculating`

A wording rule for an instruction file that several harnesses read therefore has weak support.

## Emphasis markers

The page [Best practices for Claude Code](./sources/best-practices-for-claude-code.md) withdraws the old advice to add IMPORTANT or capitals to an instruction: "piling on emphasis mostly makes Claude over-apply the rule." The prompting guide says the same for tool instructions: "The fix is to soften any aggressive language." `speculating`

Both are vendor statements about Claude models. The research run of 2026-12-28 found no measurement of emphasis markers, and no statement about other models.

## Limits of the wording evidence

The rule wording evidence rests on one study with one policy and one text for each style. The paper limits its rates to "this kind of policy and this criterion". No source tests the wording of a rule that needs judgment.

_Source: research run of 2026-12-28 over the sources linked on this page · Updated: 2026-12-28 · Supersedes: none._
