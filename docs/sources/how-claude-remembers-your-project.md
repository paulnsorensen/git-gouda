# How Claude remembers your project

The Claude Code documentation page on memory files, last verified 2026-12-28, supports the claim that Claude Code treats an instruction file as context and not as enforced configuration.
Canonical source: [How Claude remembers your project](https://code.claude.com/docs/en/memory)

## What the memory page says about enforcement

The How Claude remembers your project page states: "Claude treats CLAUDE.md files as context, not enforced configuration". The way an author writes an instruction therefore affects how reliably Claude follows it. The page also says that when two instructions contradict each other, "Claude may pick one arbitrarily".

## What the memory page says about file size

The How Claude remembers your project page gives a size target: "target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence." A second passage is softer: files over 200 lines "may reduce adherence".

- Path-scoped rules load only when Claude works with matching files.
- An import organizes a long file but does not reduce its context cost, because the imported file loads with the file that imports it.

## What the memory page says about content

The How Claude remembers your project page lists content for a project file: build and test commands, coding standards, architectural decisions, naming conventions, and common workflows.

The page also describes a checkup that proposes trims. The checkup cuts content that Claude can derive from the codebase, "such as directory layouts, dependency lists, and architecture overviews". It "keeps pitfalls, rationale, and conventions that differ from tool defaults".

## Limits of the memory page

The How Claude remembers your project page is vendor documentation. Its statements about product behavior are reliable for Claude Code. The page gives no data for the statement that longer files reduce adherence.

The wiki uses this source in [rule enforcement evidence](../rule-enforcement-evidence.md), [instruction file content evidence](../instruction-file-content-evidence.md), and [instruction delivery evidence](../instruction-delivery-evidence.md).

_Source: capture of the canonical source, fetched 2026-12-28 · Updated: 2026-12-28 · Supersedes: none._
