# Spec Kit constitution command template

GitHub's Spec Kit template files, read at tag v1.5.1 and last verified 2026-12-28, support the claim that Spec Kit records project principles in a constitution and makes a plan pass a check against it.
Canonical source: [Spec Kit constitution command template](https://raw.githubusercontent.com/github/spec-kit/v1.5.1/templates/commands/constitution.md)

## What the Spec Kit constitution template requires

The Spec Kit constitution command template tells an agent to create or update a project constitution from principle inputs.

- Each principle section has a "succinct name line, paragraph (or bullet list) capturing non-negotiable rules, explicit rationale if not obvious".
- "Principles are declarative, testable, and free of vague language".

## How the Spec Kit plan template uses the constitution

The Spec Kit [plan template](https://raw.githubusercontent.com/github/spec-kit/v1.5.1/templates/plan-template.md) has a section named Constitution Check. Its text reads: "GATE: Must pass before Phase 0 research. Re-check after Phase 1 design." The gates come from the constitution file.

## Limits of the Spec Kit templates

The Spec Kit templates show what the format is. The gate is prompt text that an agent reads, not code that fails a build. The templates give no outcome data. The version v1.5.1 is in the fetched address and not in the file text.

Neither template asks for non-goals or for a ranked order of trade-offs.

The wiki uses this source in [principle and decision record formats](../principle-and-decision-record-formats.md).

_Source: capture of the canonical source, fetched 2026-12-28 · Updated: 2026-12-28 · Supersedes: none._
