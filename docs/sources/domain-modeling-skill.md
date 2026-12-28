# Domain Modeling skill

A public agent skill on GitHub, read on its main branch and last verified 2026-12-28, supports the claim that one published format pairs a glossary with architecture decision records that are created sparingly.
Canonical source: [Domain Modeling skill](https://raw.githubusercontent.com/mattpocock/skills/main/skills/engineering/domain-modeling/SKILL.md)

## What the Domain Modeling skill creates

The Domain Modeling skill builds a domain model for a project from two kinds of file. It creates each file only when there is something to write.

- It creates `GLOSSARY.md` when the first term is resolved.
- It creates `docs/adr/` when the first decision record is needed.

## When the Domain Modeling skill offers a decision record

The Domain Modeling skill has a section named "Offer ADRs sparingly". It says: "Only offer to create an ADR when all three are true".

1. The decision is hard to reverse.
2. The decision is surprising without context.
3. The decision is the result of a real trade-off.

"If any of the three is missing, skip the ADR."

## Limits of the Domain Modeling skill

The Domain Modeling skill text shows what the skill says. It gives no outcome data. The address names the main branch, so the text can change. The H1 of the file is "Domain Modeling"; this page adds the word "skill".

The wiki uses this source in [principle and decision record formats](../principle-and-decision-record-formats.md).

_Source: capture of the canonical source, fetched 2026-12-28 · Updated: 2026-12-28 · Supersedes: none._
