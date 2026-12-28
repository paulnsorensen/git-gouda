# Kiro steering documentation

The Kiro documentation page on steering, last updated 2026-12-21 and last verified 2026-12-28, supports the claim that Kiro splits persistent project context into product, technology, and structure files and loads a steering file by one of four inclusion modes.
Canonical source: [Kiro steering documentation](https://docs.kiro.dev/steering.md)

## Which project files Kiro steering defines

The Kiro steering documentation defines three project steering files that load in every interaction by default.

- `product.md` defines the purpose, users, features, and business objectives of the product. "This helps Kiro understand the "why" behind technical decisions".
- `tech.md` records the frameworks, libraries, tools, and technical constraints.
- `structure.md` records file organization, naming conventions, import patterns, and architectural decisions.

The page also advises: "Explain why decisions were made, not just what the standards are."

## How Kiro steering delivers a file

The Kiro steering documentation defines four inclusion modes: `always`, `fileMatch`, `manual`, and `auto`.

- `fileMatch` loads a file only when the agent works with files that match a pattern.
- `auto` loads a file when the request matches the description of the file.
- An `AGENTS.md` file does not support inclusion modes and is always included.
- Kiro warns when one always-included file is over 40,000 characters.

## Limits of the Kiro steering documentation

The Kiro steering documentation is vendor documentation and gives no outcome data. Versions 1 and 2 of the command-line tool support the inclusion modes only in part. The fetched page has no title line, so this page uses a descriptive title.

The wiki uses this source in [principle and decision record formats](../principle-and-decision-record-formats.md).

_Source: capture of the canonical source, fetched 2026-12-28 · Updated: 2026-12-28 · Supersedes: none._
