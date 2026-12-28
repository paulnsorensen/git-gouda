# Prompting best practices

Anthropic's prompting guide for Claude models, undated and last verified 2026-12-28, supports the claim that the vendor recommends a reason with each instruction and plain wording without forceful emphasis.
Canonical source: [Prompting best practices](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/claude-4-best-practices)

## What the prompting guide says about reasons

The Prompting best practices guide tells an author to explain why an instruction matters. Source: section "Add context to improve performance".

- "Providing context or motivation behind your instructions" gives Claude more information about the goals.
- "Claude can generalize from the explanation."

## What the prompting guide says about emphasis

The Prompting best practices guide says that Claude Opus 4.5 and Claude Opus 4.6 respond more strongly to the system prompt than earlier models. A prompt written to reduce undertriggering of a tool or skill can now cause overtriggering. "The fix is to soften any aggressive language." Source: section "Tool usage".

## Limits of the prompting guide

The Prompting best practices guide is general prompting guidance from a vendor. It gives no data for either statement. The emphasis passage is about tools and skills, not about repository instruction files. The fetched address redirects to the vendor's platform documentation.

The wiki uses this source in [rule wording evidence](../rule-wording-evidence.md).

_Source: capture of the canonical source, fetched 2026-12-28 · Updated: 2026-12-28 · Supersedes: none._
