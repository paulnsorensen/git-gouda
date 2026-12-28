# Principle and decision record formats

Four published formats record project principles or decisions for coding agents: a constitution, steering files, an index of architecture decision records, and a glossary with sparse decision records. No format asks for non-goals or for a ranked order of trade-offs. No source gives outcome data for any format.

This page is part of the [agent instruction adherence research](./agent-instruction-adherence-research.md).

## Constitution with a plan gate

Spec Kit records project principles in a constitution file. The [Spec Kit constitution command template](./sources/spec-kit-constitution-command-template.md) asks for a name, the non-negotiable rules, and a rationale for each principle. Its plan template has a Constitution Check that a plan must pass before research starts. `certain` for what the format is.

The gate is prompt text that an agent reads. It is not code that fails a build.

## Steering files by concern

Kiro splits persistent project context into three files. The [Kiro steering documentation](./sources/kiro-steering-documentation.md) defines `product.md` for the purpose of the product, `tech.md` for the technology stack, and `structure.md` for file organization and architectural decisions. `certain` for what the product does.

The product file carries the reason behind technical decisions. A steering file can load always, by file pattern, by request, or manually.

## Index of decision records

The practitioner article [Architecture decision records as long-term memory for an AI coding agent](./sources/architecture-decision-records-as-long-term-memory.md) describes an index of architecture decision records that the agent reads first. The index gives each record a one-line title, a status, and keywords. The agent "opens only the records that touch the task". `speculating`

The article is a self-report from one repository with 141 records. Its instruction file must name the index for this to work. The article does not measure a repository without that pointer.

## Glossary with sparse decision records

The public [Domain Modeling skill](./sources/domain-modeling-skill.md) pairs a glossary with decision records. It offers a decision record only when the decision is hard to reverse, surprising without context, and the result of a real trade-off. `certain` for what the skill says.

## Principles in the repository

OpenAI's report [Harness engineering: leveraging Codex in an agent-first world](./sources/harness-engineering-leveraging-codex.md) says that the repository of one team holds "a set of core beliefs that define agent-first operating principles". The report does not give the text of the beliefs. It enforces invariants with lints and structural tests. `speculating`

## What no format asks for

None of the principle and decision record formats asks for a list of non-goals. None asks for a ranked order of trade-offs. A repository that wants either has no published form to copy.

No source measures a format against an agent outcome. For the measured effects of enforcement, see [rule enforcement evidence](./rule-enforcement-evidence.md).

_Source: research run of 2026-12-28 over the sources linked on this page · Updated: 2026-12-28 · Supersedes: none._
