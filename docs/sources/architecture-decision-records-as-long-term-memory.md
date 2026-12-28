# Architecture decision records as long-term memory for an AI coding agent

A practitioner article on andrewconnell.com, published 2026-10-28 and last verified 2026-12-28, supports the claim that an agent can use architecture decision records through an index, and that the rejected-alternatives row stops repeated proposals.
Canonical source: [Architecture decision records as long-term memory for an AI coding agent](https://www.andrewconnell.com/articles/architecture-decision-records-ai-agents)

## How the article loads decision records

The Architecture decision records as long-term memory article describes one repository that held 141 architecture decision records after about four months.

- The agent reads an index file that groups every record by area, with a one-line title, a status, and keywords.
- The agent then "opens only the records that touch the task".
- When a task conflicts with a record, the agent stops and says so before it changes anything.

## What the article says about rejected alternatives

The Architecture decision records as long-term memory article gives the rejected-alternatives row of each record a specific job: "It's the row that stops an agent from suggesting the thing I already turned down."

## Limits of the article

The Architecture decision records as long-term memory article is a self-report from one author about one repository. It gives no measurement of how often the agent opens the correct record.

The wiki uses this source in [instruction file content evidence](../instruction-file-content-evidence.md) and [principle and decision record formats](../principle-and-decision-record-formats.md).

_Source: capture of the canonical source, fetched 2026-12-28 · Updated: 2026-12-28 · Supersedes: none._
