# Wiki conventions

This page is the contract for every page in this wiki. Read it before you add or change a page. The wiki holds the reasons, constraints, and gotchas of git-gouda that a reader cannot get quickly from one source file.

## Location and corpus

The pages live in `docs/`. The file `.hallouminate/config.toml` declares the repository entry and sets `wiki = "docs"`, so the corpus `repo:git-gouda:wiki` reads this directory in each checkout and worktree.

After you edit a page outside hallouminate, run its `index` tool. The files are the source of truth, not the index.

## Page rules

- Write one topic per file. Split a page when a second topic appears.
- Use a kebab-case slug that matches the title: "Skill evals" becomes `skill-evals.md`.
- Make the first non-blank line `# Title`. Optional frontmatter can come before it.
- Lead with the conclusion. Put one distinct point under each H2 heading.
- Keep a page to about 50 to 150 lines. A shorter page is better than filler.
- Do not edit the link list between the `HALLOUMINATE:INDEX` markers in an `index.md`. The daemon owns it. Prose outside the markers is yours.

## Voice

Write short, active sentences with one idea each. Use one term for one thing. State the reason for a rule when a source records it. When no source records the reason, say that it is not recorded.

## Evidence

- Write only claims that a file, a commit, or a maintainer's statement supports.
- Cite code and repository files as `path:line` text. Do not turn them into links.
- Cite a commit by its short SHA and pull request number.
- Put `[^N]` after a non-obvious claim and define it at the end of the page.
- Line numbers drift. Correct a stale citation when you find one.
- Do not copy the README skill table. `README.md` is the catalog source of truth, and a copy can drift.

This repository is public. Do not write personal names, email addresses, home directory paths, secrets, or private repository names in a page.

## Links

A local link must resolve inside this wiki. If a page must link a local file from outside `docs/`, copy that file into the wiki first, for example as `sources/<slug>.md`, and link the copy. Web URLs can stay as they are.

## Provenance footer

End each topic page with this footer:

```text
_Source: <how we know this> · Updated: <YYYY-MM-DD> · Supersedes: <page or claim, or none>._
```

`Supersedes:` names the page or claim that the current text replaces. Keep the final period inside the emphasis. Without it, markdownlint rule MD036 reads the line as a heading and the quality gate fails.

## Ingest log

`log.md` is an append-only journal at the wiki root. It has one stable heading, `## Log`.

- An ingest appends one row for each decision under that heading.
- Nobody rewrites or reorders existing rows.
- `log.md` is never a merge target for topic content.

## Source hash

An ingest identifies each source by the first 16 hexadecimal characters of the `sha256sum` of its normalized text. The ingest writes that id in its `log.md` row. When the id is already in the log, skip the source.

## Lint

The repository gate runs markdownlint on `**/*.md`, so it also checks `docs/`.[^1] Check only the wiki with this command:

```bash
markdownlint-cli2 "docs/**/*.md"
```

[^1]: `justfile:17-20`

_Source: hallouminate wiki-init conventions and the repository gate · Updated: 2026-12-28 · Supersedes: none._
