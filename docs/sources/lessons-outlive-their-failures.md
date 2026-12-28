# Lessons Outlive Their Failures: A Case Study of Rules for AI Coding Agents

The arXiv preprint 2610.32578, a case study published 2026-10-26 and last verified 2026-12-28, supports the claim that rules for coding agents can outlive the failures that they were written for, and that stale documentation persists.
Canonical source: [Lessons Outlive Their Failures: A Case Study of Rules for AI Coding Agents](https://arxiv.org/html/2610.32578)

## What the case study counted

The Lessons Outlive Their Failures case study followed one repository for six weeks. Three agent tools edited it daily under one rule set. The author kept a ledger of 118 agent failures. Source: abstract and section 5.1.

- Stale documentation "was the largest failure class (48 of 118)". 35 of those were found on one audit day.
- Of the 118 failures, 23 were fixed by a prose rule, 38 by executable code such as hooks and lint checks, and 57 by a direct correction of the affected document.

## What the replay of old failures showed

The Lessons Outlive Their Failures case study replayed five past failures in isolated clones, with and without their fixes. On a newer model, the agent finished four of the five tasks. "In three of those four, the failure did not happen, with or without its fix." Only one failure came back without its check, and the check stopped it in every run.

The author concludes that tools which grow a rule set "should re-test their rules from time to time and retire the obsolete ones".

## How the rule text grew

The Lessons Outlive Their Failures case study measured the amount of rule text. The always-loaded `AGENTS.md` grew from 916 words to 3,543 words in 14 days. The author then added a lint check that caps its size. "Total rule text did not shrink when the cap came in." Rules moved into skill files and nested directory rules, and the total grew from 4,921 words to a peak of 17,366 words. Source: section 5.1.

## Limits of the case study

The Lessons Outlive Their Failures case study has one author and one repository. Each replay condition has three runs. The author reports the results as exploratory.

The wiki uses this source in [rule staleness evidence](../rule-staleness-evidence.md) and [rule enforcement evidence](../rule-enforcement-evidence.md).

_Source: capture of the canonical source, fetched 2026-12-28 · Updated: 2026-12-28 · Supersedes: none._
