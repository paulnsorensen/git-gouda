# Death by a Thousand Imports: Architecture Tests Keep AI Coding Agents from Eroding a Codebase

The ArchUnitTS maintainers' preregistered preprint, published December 2026 and last verified 2026-12-28, supports the claim that an architecture rule written as a test stops coding agents from breaking that rule.
Canonical source: [Death by a Thousand Imports: Architecture Tests Keep AI Coding Agents from Eroding a Codebase](https://www.archunit.net/research/death-by-a-thousand-imports.pdf)

## What the architecture-test experiment measured

The Death by a Thousand Imports experiment gave coding agents chains of tickets on three TypeScript projects, with and without architecture tests.

- Without the tests, "6 of 96 tickets (6.3%) introduced a new rule violation". With the tests, no ticket introduced one (risk difference 6.3 percentage points, 95% CI 2.1 to 10.4; Holm-adjusted p = 0.032). Source: abstract.
- Rules that no test encoded were broken on 9.4% of tickets both with and without the tests, all on one project. Source: section 5.
- The tests changed neither correctness nor cost (cost ratio 1.00, 95% CI 0.93 to 1.07). Source: abstract.
- "No agent weakened, skipped or deleted an architecture test". When a ticket approved a rule change, 12 of 16 chains edited the rule. Source: section 5.
- The same rules as prose in `AGENTS.md` also prevented violations. The sessions were short, and eight to ten rules matched the code exactly. The paper gives no rate for this arm. Source: section 7.

## What the architecture-test paper recommends

The Death by a Thousand Imports authors recommend that a team writes architecture rules as tests and keeps prose for intent. Source: section 6.

- "Put the rationale in the test name." The name then tells the agent where the code belongs, not only that the code is wrong.
- "Keep instruction files short and point them at the tests. Explain intent in prose and enforce structure in code."
- Instruction files "are the right place to explain why the architecture looks the way it does". Source: section 3.

The paper does not measure a failure message with a reason against a failure message without one.

## Limits of the architecture-test experiment

The Death by a Thousand Imports result has these limits. Source: section 7.

- The authors maintain the library under test, and they commissioned the study.
- The confirmatory result "rests on 6 events in 24 chain pairs". Five of the six violations came from one project and one rule.
- The study covers three TypeScript projects, twelve tickets, one day of runs, and seven model configurations in two harnesses.
- The paper says that the experiment does not test the instruction-file argument. Long, outdated, or competing instruction files were not tested.

The wiki uses this source in [rule enforcement evidence](../rule-enforcement-evidence.md).

_Source: capture of the canonical source, fetched 2026-12-28 · Updated: 2026-12-28 · Supersedes: none._
