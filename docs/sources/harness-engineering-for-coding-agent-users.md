# Harness engineering for coding agent users

An expert article on martinfowler.com, last verified 2026-12-28, supports the claim that rules given in advance and checks that run afterward each fail when used alone.
Canonical source: [Harness engineering for coding agent users](https://martinfowler.com/articles/harness-engineering.html)

## What the harness article says about guides and sensors

The Harness engineering for coding agent users article separates controls that act before the agent works from controls that observe afterward.

- Sensors, or feedback controls, observe after the agent acts and help it correct itself. They are strongest when their signals are written for a model, for example "custom linter messages that include instructions for the self-correction".
- With only one kind of control, the result is "an agent that keeps repeating the same mistakes (feedback-only) or an agent that encodes rules but never finds out whether they worked (feed-forward-only)".

The article also has a section named "Timing: Keep quality left".

## Limits of the harness article

The Harness engineering for coding agent users article is expert opinion and gives no data. The fetched page shows the date 2026-12-21, which can be a modification date. The first publication date is not known.

The wiki uses this source in [rule enforcement evidence](../rule-enforcement-evidence.md).

_Source: capture of the canonical source, fetched 2026-12-28 · Updated: 2026-12-28 · Supersedes: none._
