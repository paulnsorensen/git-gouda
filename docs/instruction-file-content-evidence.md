# Instruction file content evidence

The sources agree that the prose of an agent instruction file must hold what the code cannot show: decisions that are not in the repository, rejected alternatives, pitfalls, and invariants that are an absence of something. Claude Code documentation now says to leave out architecture overviews and file layouts. No source tests any of this content against an agent outcome.

This page is part of the [agent instruction adherence research](./agent-instruction-adherence-research.md).

## What Claude Code documentation says to write

Claude Code documentation limits an instruction file to content that the agent cannot derive from the code. `certain` for what the vendor recommends.

- [Best practices for Claude Code](./sources/best-practices-for-claude-code.md) lists the commands that confirm work, places where the code is misleading, "Decisions that aren't in the repo", and anything corrected twice.
- The same page withdraws the old advice to describe the architecture and file layout: "Claude reads the repo itself. Only write down what isn't in there."
- [How Claude remembers your project](./sources/how-claude-remembers-your-project.md) describes a checkup that cuts directory layouts, dependency lists, and architecture overviews. The checkup "keeps pitfalls, rationale, and conventions that differ from tool defaults".

The memory page still lists "architectural decisions" as content for a project file. The vendor removes overviews, not decisions.

## Invariants that are an absence

The essay [ARCHITECTURE.md](./sources/architecture-md.md) names the kind of architecture fact that a reader cannot get from code: "important invariants are expressed as an _absence_ of something". An example is a layer that never depends on another layer. `speculating`

The essay was written in 2021 for human contributors. Its application to agents is an inference.

## Rejected alternatives

The practitioner article [Architecture decision records as long-term memory for an AI coding agent](./sources/architecture-decision-records-as-long-term-memory.md) reports that the rejected-alternatives row of a decision record "stops an agent from suggesting the thing I already turned down". `speculating`

The article is a self-report from one repository. For the format, see [principle and decision record formats](./principle-and-decision-record-formats.md).

## What public instruction files contain

Two studies counted the content of public agent instruction files. Both measure prevalence, not effect.

- The mining study [Agent READMEs](./sources/agent-readmes.md) found test procedures in 75.9% of sampled files, implementation details in 70.8%, and architecture in 68.1%. Security (14.8%) and performance (14.5%) were rare. `certain` for the sample of 332 files.
- The preprint [Canaries in the Harness](./sources/canaries-in-the-harness.md) classified 993 lines of 22 files. "Only 12% of the rule lines oblige or forbid an action." `speculating`, because two model sessions did the classification.

Most public files therefore describe architecture, which is the content that Claude Code documentation now says to cut.

## Where the sources disagree on architecture text

The sources on instruction file content disagree about an architecture map.

- Claude Code documentation says not to describe the architecture.
- OpenAI's report [Harness engineering: leveraging Codex in an agent-first world](./sources/harness-engineering-leveraging-codex.md) keeps architecture documentation that "provides a top-level map of domains and package layering". It also says to "give Codex a map, not a 1,000-page instruction manual".

Both vendors keep the root file short. The ARCHITECTURE.md essay gives a rule that fits both: "only specify things that are unlikely to frequently change."

## What no format asks for

No source on instruction file content asks for a list of non-goals or for a ranked order of trade-offs. No study tests a goal statement or an ethos statement against an agent outcome.

_Source: research run of 2026-12-28 over the sources linked on this page · Updated: 2026-12-28 · Supersedes: none._
