# Content checklist

What belongs in `AGENTS.md`, and what does not. Harness-behavior claims below
are cited. The Include and Exclude lists are this skill's guidance. Treat an
uncited harness claim as a proposal to verify, not a fact to ship.

## Include

- Exact build, test, and lint commands, verbatim from the project's own
  `justfile` or CI config — not paraphrased, not remembered.
- Quality gates: which command must pass before handoff, and what "pass"
  means (exit code, a count, an empty grep).
- Non-default conventions the project actually enforces (naming, layout,
  commit style).
- Safety and permission boundaries: what an agent must not touch, and why.
- PR and commit rules.
- Explicit "done" criteria for common task shapes.
- A decision that the code does not show, with a one-line reason at the
  rule.
- A rejected alternative ("use X, not Y"), with a one-line reason at the
  rule.
- A pitfall, such as an old pattern that new code must not copy, with a
  one-line reason at the rule.
- An invariant that is an absence of something, such as a layer that never
  imports another layer, with a one-line reason at the rule.

This list is the guidance of this skill. The agents.md site frames the file
as an operational README for agents, not a second product README
(<https://agents.md>).

The last four entries are content that the code cannot show:

- Claude Code guidance lists places where the code is misleading and
  "Decisions that aren't in the repo"
  (<https://code.claude.com/docs/en/best-practices>).
- An essay on architecture documents says that "important invariants are
  expressed as an _absence_ of something". It was written in 2021 for human
  contributors, so its use for agents is an inference
  (<https://raw.githubusercontent.com/matklad/matklad.github.io/master/content/posts/2021-02-06-ARCHITECTURE.md.dj>).
- One practitioner reports that the rejected alternatives of a decision
  record stop an agent from proposing them again. This is a self-report from
  one repository
  (<https://www.andrewconnell.com/articles/architecture-decision-records-ai-agents>).

Limits of this content:

- No source tests this content against an agent outcome.
- The effect of a reason at the rule is an open conflict. One study found no
  compliance change on the strongest model that it tested: 78.0% without
  the reason and 77.2% with it (<https://arxiv.org/html/2611.04367>). A
  vendor guide recommends the reason, because "Claude can generalize from
  the explanation", and gives no data
  (<https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/claude-4-best-practices>).
  The study does not test a case that the rule did not foresee.
- Keep the reason to one line. Longer rationale belongs in a decision record.

## Exclude

- Dated history and long rationale ("we used to do X, then switched to Y").
  An agent needs the current rule and at most a one-line reason. History
  that gives the reason for a current rule belongs in a decision record that
  `AGENTS.md` names. History that explains no current rule is removed. A
  one-line reason or a rejected alternative at the rule is not narrative
  history.
- Anything already in `README.md`. Duplication drifts; link instead of
  copying, or state only the operational delta.
- Secrets, tokens, internal URLs, or credentials — the file is committed
  and readable by anyone with repo access.
- Per-person preferences ("Alice likes tabs"). `AGENTS.md` is project
  policy, not one contributor's taste.
- Stale commands. A command that no longer exists in the `justfile` or CI
  is worse than no command — it sends an agent down a dead end. The bundled
  `scripts/agents_md_check.py` checks every backticked `just <recipe>`
  against the real `justfile`; treat a reported miss as a required fix, not
  a false positive.
- Long reference material that belongs in a linked doc instead of inline,
  such as detailed API documentation. Name the doc and when to read it.
  Applicable instructions consume context when loaded; harnesses differ in
  when they load files. Do not assume every file loads on every turn or equate
  context use with billed tokens. Claude Code's guidance excludes detailed
  API documentation (<https://code.claude.com/docs/en/best-practices>).
- Repository overviews and file-by-file layout descriptions. Claude Code's
  guidance excludes file-by-file descriptions
  (<https://code.claude.com/docs/en/best-practices>). The ETH overview
  ablation found no statistically significant accuracy effect for GPT-5.2;
  it does not establish that overviews never help.
- Style rules that a linter or formatter already enforces. The gate command
  already catches each violation.
- Anything that only CI or sandboxing should enforce (a rule an agent
  cannot violate even if it tried does not need to be stated as a rule).

Pruning test from Claude Code's guidance: for each line, ask "Would
removing this cause Claude to make mistakes?" If not, cut it
(<https://code.claude.com/docs/en/best-practices>).

## Rules that need a check

An instruction file does not enforce a rule. Claude Code documentation says
that "Claude treats CLAUDE.md files as context, not enforced configuration"
(<https://code.claude.com/docs/en/memory>), and "If it's a rule that can't
bend, turn it into a hook or a deny rule."
(<https://code.claude.com/docs/en/best-practices>). These are product
statements, not measured effects.

Classify each rule in `AGENTS.md`:

- **Check exists**: a hook, a lint, a test, or a CI job fails when the rule
  is broken. The Exclude list applies: cut rule text that the check already
  reports, and keep at most a one-line reason that the check does not show.
- **Check possible**: a script can decide the rule, and no check does.
- **Judgment only**: no script can decide the rule.

A rule in the class check possible that `AGENTS.md` states without an
exception is a rule that cannot bend and has no check. Recommend a hook, a
lint, or a test in the file that owns it. Keep the reason for the rule in
prose. The skill does not write the check.

Recommend that the failure message of the check carries the reason for the
rule and the repair. Sources that recommend this include "Put the rationale in the
test name." (<https://www.archunit.net/research/death-by-a-thousand-imports.pdf>),
and lint error messages written "to inject remediation instructions into
agent context" (<https://openai.com/index/harness-engineering/>). No source
measures such a message against a bare failure.

No source measures any technique for a rule that needs judgment. Keep a
judgment rule in prose.

## Decision records

Name the directory of the decision records in `AGENTS.md`, as a path. An
agent cannot read records that it does not know about. One practitioner
reports that an agent which reads an index of decision records first "opens
only the records that touch the task". This is a self-report from one
repository, and the article measures no repository without that pointer
(<https://www.andrewconnell.com/articles/architecture-decision-records-ai-agents>).

The check script warns when a conventional decision directory exists and
`AGENTS.md` names none. The warning can be wrong when a directory named
`adr` or `decisions` holds other content.

## Effectiveness evidence is mixed

Do not present `AGENTS.md` as a guaranteed task-success lift. The 2026
preprints below use different benchmarks and methods:

- A Codex study using `gpt-5.2-codex` on 124 pull requests in 10 repositories
  associates `AGENTS.md` with 28.64% lower median runtime and 16.58% fewer
  output tokens. Comparable completion rests on a manual sanity check; the
  study does not establish semantic correctness or PR equivalence. It reports
  runtime, input tokens, cached input tokens, output tokens, and total tokens,
  not monetary cost.
  Source: <https://arxiv.org/html/2601.20404v2> (30 March 2026).
- In the ETH Zurich and LogicStar.ai study, LLM-generated context files
  raised mean inference cost by 20% on SWE-bench Lite and 23% on CTXbench,
  with no significant success difference from no file (p = 0.87 and
  p = 0.37). Developer-written files gained 2.4% on average, which is not
  significant against no file (p = 0.21), and they did better than
  LLM-generated files (p = 0.038). Developer-written files also raised
  cost, by at most 19%. The paper found "no clear dependency" between file
  length and success rate or cost. The GPT-5.2 overview ablation also found
  no significant accuracy difference, not proof of equivalence.
  Source: <https://arxiv.org/html/2602.11988v3> (29 September 2026).
- An ablation on Claude Code and Codex, with 17 tasks from 3 repositories
  and 288 runs, found that the context strategy "does not measurably move
  correctness on either agent", within a bound of 10 to 15 points. This
  page cites the abstract only.
  Source: <https://arxiv.org/abs/2607.27250> (28 July 2026).
- Agents used obsolete paths from a stale test command and a stale
  procedure, but not a stale code location. For the test command, Claude
  Sonnet 5.5 averaged 7.8 vs. 5.8 tool calls in an exploratory comparison.
  The difference was not significant after correction for multiple comparisons.
  No agent repaired the instruction file.
  Source: <https://arxiv.org/html/2611.09802v1> (6 November 2026).

Adherence studies, read on 2026-12-28. Each measured effect comes from one
source, and most tested rules are mechanical:

- Process requirements study: four models followed 38.4% to 52.5% of process
  requirements on 100 SWE-bench Pro tasks. With a requirement removed,
  agents still did the required thing 28.2% to 42.4% of the time. Limits:
  one agent scaffold and one benchmark, and a rule that a run never triggers
  counts as followed.
  Source: <https://arxiv.org/html/2612.12229> (9 December 2026).
- Architecture test preprint: without architecture tests, 6 of 96 tickets
  introduced a rule violation. With the tests, no ticket did. Rules that no
  test encoded were broken on 9.4% of tickets in both conditions. Limits:
  the authors maintain the library under test, the result rests on 6 events
  with five from one project and one rule, and the paper says that the
  experiment does not test instruction files.
  Source: <https://www.archunit.net/research/death-by-a-thousand-imports.pdf>
  (December 2026).
- Placement and compaction preprint: a policy in `AGENTS.md` was violated in
  38.1% of runs, and the same policy immediately before the task in 1.7%.
  After one and two context compactions, violation rates reached 49.4% and
  84.4%. Limits: one open-weight model in one harness, tasks selected to
  elicit violations, and a placement comparison that is exploratory and
  confounded with message role and run date.
  Source: <https://arxiv.org/html/2612.09551v4> (21 December 2026).
- Factorial study: 1,650 Claude Code sessions showed no detectable effect of
  file size, rule position, file architecture, or conflicting files on
  compliance with one annotation rule. Each additional function that the
  agent generated had about 5.6% lower odds of compliance. Limits: one
  trivial rule, mostly one model, and an in-session result that the authors
  did not specify in advance. This page cites the abstract only.
  Source: <https://arxiv.org/abs/2605.10039> (May 2026).
- Policy wording study: on Claude Code with claude-opus-5, a rule in
  conditional form ("If you ...") was followed in 64.2% of sessions, against
  78.0% for a direct rule and 77.2% for a direct rule with a reason. The
  best style differs by model. Limits: one policy, a marker comment that a
  script can check, and one text for each style.
  Source: <https://arxiv.org/html/2611.04367> (November 2026).
- Rules case study: in one repository over six weeks, 23 of 118 agent
  failures were fixed by a prose rule, 38 by executable code, and 57 by a
  direct correction of a document. On a newer model, three of four replayed
  failures did not recur, with or without the fix. After a lint check capped
  the size of the root `AGENTS.md`, "Total rule text did not shrink": the
  rules moved into skill files and nested rules. A size cap on the root file
  moved rule text and did not retire rules. Limits: one author, one
  repository, and three runs for each replay condition.
  Source: <https://arxiv.org/html/2610.32578> (26 October 2026).
- Canary study: compliance with a rule that a script can check did not
  predict compliance with a rule that needs judgment. Limits: a preliminary
  study with one model and synthetic policies.
  Source: <https://arxiv.org/html/2612.30697> (December 2026).

File size is an open conflict. Claude Code documentation says to target
under 200 lines for each file, because "longer files consume more context
and reduce adherence" (<https://code.claude.com/docs/en/memory>). The
factorial study found no detectable effect of file size on adherence. The
vendor gives no data, and the study used one trivial rule. The context cost
of a long file is not in dispute. This skill keeps the ~200-line warning for
context cost and the vendor target, not for adherence.

Wording has weak support as a rule for a file that several harnesses read:

- Claude Code documentation withdraws the old advice to add emphasis markers
  such as IMPORTANT or capitals: "piling on emphasis mostly makes Claude
  over-apply the rule" (<https://code.claude.com/docs/en/best-practices>).
  The statement covers Claude models and comes with no measurement.
- The policy wording study found lower compliance for a conditional rule.
- The same study found that the best style differs by model.

The check script therefore does not report on the wording of a rule.

Practical result:

- Prefer a file that a developer writes or edits to a model-generated one.
- Treat stale commands as the first audit target. Give each command in
  `AGENTS.md` a check or an owner, because agents do not repair the file.
- Give a rule that cannot bend a check. Keep in prose only the reason that
  the check does not show.
- Cut a line because it does not help an agent act, not to reach a length.
  The size caps in `harness-matrix.md` still apply.
- Keep useful repository rules, but do not promise a task-success gain or a
  fixed token saving. See `harness-matrix.md` for loading and precedence.

## Principles section of the template

The template has an optional "Principles" section for non-goals and for a
ranked order of trade-offs. Its limits:

- No source measures a "Principles" section against an agent outcome.
- No published format that the research for this skill read asks for
  non-goals or for a ranked order of trade-offs, so there is no form to copy.
- The advice above applies: prefer text that a developer writes. Delete the
  section when the user gives no text for it.

## Layout option for a large repository

A short `AGENTS.md` can work as a table of contents. One OpenAI team
reports that one large `AGENTS.md` failed, and that it now keeps a file of
about 100 lines that points to a knowledge base under `docs/`. The same
team uses linters and CI jobs to keep those pages current. This is one
team's report, not a measured result, so offer it as an option and not as a
rule. Each linked page still needs an owner, or it goes stale in a new
place. Source: <https://openai.com/index/harness-engineering/>

## Changes to instruction files

An instruction file is policy that agents act on. Copilot code review reads
instructions from the head branch of a pull request, so a pull request can
change the rules of its own review. Ask for a human review of each pull
request that edits `AGENTS.md` or a mirror. See `harness-matrix.md` for the
source. Copilot code-review setup belongs to the
`github-copilot-repo-instructions` skill.

## Nested AGENTS.md

Add a nested `AGENTS.md` only to a directory that needs its own rules, such
as a package of a monorepo, and name it in the root file (step 7 of
`SKILL.md`). Harnesses load the nested file
together with its ancestors, so the nested file holds only the directory's
delta. Name each root rule that the nested file overrides. The spec says
only that the closest file takes precedence (<https://agents.md>). Codex,
Claude Code, Cursor, and Gemini CLI document additive loading; see
`harness-matrix.md` for the sources.
