# Agent READMEs: An Empirical Study of Context Files for Agentic Coding

The arXiv preprint 2511.12884, a mining study dated 2025 and last verified 2026-12-28, supports the claim that most public agent context files describe tests, implementation, and architecture, and that few hold security or performance rules.
Canonical source: [Agent READMEs: An Empirical Study of Context Files for Agentic Coding](https://arxiv.org/html/2511.12884)

## What the context file study counted

The Agent READMEs study collected 2,303 agent context files, such as `AGENTS.md` and `CLAUDE.md`, from 1,925 repositories. Source: abstract.

- The most frequent of 16 instruction types were test procedures (75.9% of files), implementation details (70.8%), and architecture (68.1%).
- Security (14.8%) and performance (14.5%) were rare.
- The study describes the files as artifacts that change like configuration code, through frequent small additions.

## Limits of the context file study

The Agent READMEs percentages come from a hand-labelled sample of 332 files, not from all 2,303 files. Source: section 4.3.2. Each number is the share of sampled files that contain the category.

The study measures what files contain. It does not measure what an agent does with the content.

The wiki uses this source in [instruction file content evidence](../instruction-file-content-evidence.md).

_Source: capture of the canonical source, fetched 2026-12-28 · Updated: 2026-12-28 · Supersedes: none._
