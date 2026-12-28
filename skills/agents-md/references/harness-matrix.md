# Harness matrix

Which agent harness reads which instruction file, in what precedence, under
what size cap. Every row cites a fetched primary source. The nested-file
rows were checked on 2026-10-13. The Claude Code, opencode, Copilot code
review, file-location, enforcement, and path-scoped rows were checked on
2026-12-28.

## Nested files at a glance

No checked harness replaces ancestor instruction files with the nearest
nested file. Each one loads the nested file in addition to its ancestors.
The nearer file wins only on conflict.

| Harness | Ancestors | Nested file | Conflict rule |
|---|---|---|---|
| Codex | concatenated, root first | concatenated, last | later file wins |
| Claude Code | loaded at launch | loaded on demand | concatenated, no override |
| Cursor | combined | combined | more specific wins |
| Gemini CLI | concatenated | loaded on tool access | not stated |
| Copilot CLI | walked up to the git root | loaded | nearest wins |
| VS Code agent | additive | experimental, off by default | no guaranteed order |

## AGENTS.md spec

- Plain Markdown, no required fields, no frontmatter. "The closest
  AGENTS.md to the edited file wins; explicit user chat prompts override
  everything." Source: <https://agents.md>
- For a monorepo, the spec says to place another `AGENTS.md` inside each
  package, and that "the closest one takes precedence". The page states no
  merge rule. Source: <https://agents.md>

## OpenAI Codex

- Discovery: `~/.codex/AGENTS.md` (global), then the project root down to
  the working directory. Codex includes at most one file per directory: it
  checks `AGENTS.override.md`, then `AGENTS.md`, then each name in
  `project_doc_fallback_filenames`. An override hides the `AGENTS.md` in
  the same directory. Codex skips empty files.
  Source: <https://developers.openai.com/codex/guides/agents-md/>
- Merge order: "Codex concatenates files from the root down, joining them
  with blank lines. Files closer to your current directory override
  earlier guidance because they appear later in the combined prompt."
  Source: <https://developers.openai.com/codex/guides/agents-md/>
- Cap: Codex "stops adding files once the combined size reaches the limit
  defined by `project_doc_max_bytes` (32 KiB by default)". The files
  nearest the working directory drop first. The docs list "Instructions
  truncated" under troubleshooting. They do not say whether Codex warns, or
  whether it cuts or skips the file that crosses the limit. The docs say to
  raise the limit or split instructions across nested directories.
  Source: <https://developers.openai.com/codex/guides/agents-md/>
- Codex review rules belong in the `AGENTS.md` closest to the code that
  they govern. Source: <https://developers.openai.com/codex/guides/agents-md/>
- Codex does not load `CLAUDE.md` by default. Check for an
  `AGENTS.override.md` and inherited instructions before you conclude
  that rules are missing. The user can also name `CLAUDE.md` in
  `project_doc_fallback_filenames` (inference from the list, not tested).
  Source: <https://developers.openai.com/codex/guides/agents-md/>

## Claude Code

- Ancestor `CLAUDE.md` files load at launch. Files in subdirectories load
  on demand, when Claude reads, writes, or edits a file there. Loaded files
  are "concatenated into context rather than overriding each other".
  Source: <https://code.claude.com/docs/en/memory>
- By default, Claude Code reads `AGENTS.md` directly only when no
  `CLAUDE.md`, `.claude/CLAUDE.md`, or `CLAUDE.local.md` exists in the
  working directory or above it. When one exists, Claude Code reads the
  `CLAUDE.md` files only. `~/.claude/CLAUDE.md`, the managed `CLAUDE.md` of
  an organization, and `.claude/rules/` files do not count, and they load
  together with `AGENTS.md`. Direct reading needs Claude Code v2.1.277 or
  later. Before v2.1.281, some sessions read `CLAUDE.md` files only, such
  as sessions on Amazon Bedrock or with telemetry disabled.
  Source: <https://code.claude.com/docs/en/memory>
- `CLAUDE.local.md` counts. "Because `CLAUDE.local.md` counts, adding one to
  keep your own uncommitted instructions in a project that relies on
  `AGENTS.md` stops Claude from reading `AGENTS.md` for you." A personal file
  that is not committed can hide the committed `AGENTS.md` in one checkout.
  Source: <https://code.claude.com/docs/en/memory>
- Two things load both files. The first is a `CLAUDE.md` that imports the
  file with `@AGENTS.md`, or that is a symlink to it. The second is the
  Project instructions setting `claude-md-and-agents-md`, which loads the
  `CLAUDE.md` files of each directory first and its `AGENTS.md` after them.
  Claude Code reads that setting from user settings, a `--settings` file,
  or managed settings. It ignores the setting in project and local settings
  files, so a repository cannot commit it.
  Source: <https://code.claude.com/docs/en/memory>
- An import uses the `@path/to/import` syntax. Escape spaces with a backslash.
  A Markdown link to `AGENTS.md` is not an import (inference from the syntax,
  not tested). Import parsing skips code spans and fenced code blocks.
  Imports nest to a maximum of four hops. Claude Code requires user
  approval for imports outside the project.
  Source: <https://code.claude.com/docs/en/memory>
- When no file counts, Claude Code reads every `AGENTS.md` and
  `.claude/AGENTS.md` in the working directory and above it at session
  start. It reads the `AGENTS.md` of a subdirectory when Claude opens a file
  there with the Read tool, and only when that subdirectory has none of the
  three `CLAUDE.md` files of its own.
  Source: <https://code.claude.com/docs/en/memory>
- Claude Code does not read `AGENTS.local.md`, `AGENTS.override.md`, or
  anything under a `.agents/` directory as instructions. Codex prefers
  `AGENTS.override.md` to `AGENTS.md`, so the two harnesses can read
  different files in one directory.
  Source: <https://code.claude.com/docs/en/memory>
- Size: target under 200 lines per `CLAUDE.md`, because "longer files
  consume more context and reduce adherence". Imports "don't reduce its
  context cost, because imported files load together with the CLAUDE.md
  that imports them". The page gives no data for the adherence claim, and
  one study found no detectable effect of file size on adherence. The
  conflict is open; see `content-checklist.md`. The context cost is not in
  dispute.
  Source: <https://code.claude.com/docs/en/memory>
- Alternatives: a path-scoped rule in `.claude/rules/` loads when Claude
  reads or edits a matching file. `claudeMdExcludes` skips ancestor files
  by glob in a monorepo. Source: <https://code.claude.com/docs/en/memory>
- Enforcement: "Claude treats CLAUDE.md files as context, not enforced
  configuration". Source: <https://code.claude.com/docs/en/memory>
  A `PreToolUse` hook that returns `permissionDecision: "deny"` "blocks the
  tool even in `bypassPermissions` mode". The reason of a blocking hook
  reaches the model only for some events. This page covers hooks of Claude
  Code only. Source: <https://code.claude.com/docs/en/hooks-guide>

## Cursor

- Cursor supports `AGENTS.md` at the project root and in subdirectories.
  "Instructions from nested AGENTS.md files are combined with parent
  directories, with more specific instructions taking precedence." The
  docs do not say when a nested file loads.
  Source: <https://cursor.com/docs/context/rules>
- Rules guidance: keep rules under 500 lines, and reference files instead
  of copying their contents. Source: <https://cursor.com/docs/context/rules>

## Gemini CLI

- Gemini CLI loads the global `~/.gemini/GEMINI.md`, the workspace files
  and their parents, and just-in-time files: when a tool touches a path, it
  scans that directory and its ancestors up to a trusted root. It
  concatenates every file it finds and sends the result with every prompt.
  Source: <https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/gemini-md.md>
- The `context.fileName` setting can name `AGENTS.md`, so Gemini CLI reads
  it without a `GEMINI.md` copy. `/memory show` prints the concatenated
  context. Source: <https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/gemini-md.md>
- `@file.md` imports nest up to five levels by default.
  Source: <https://github.com/google-gemini/gemini-cli/blob/main/docs/reference/memport.md>

## opencode

- opencode loads the global `~/.config/opencode/AGENTS.md`, then every
  `AGENTS.md` from the workspace directory upward. "In any directory without
  an `AGENTS.md`, OpenCode reads `CLAUDE.md` instead." The `AGENTS.md` of a
  directory always wins over its `CLAUDE.md`. The environment variable
  `OPENCODE_DISABLE_CLAUDE_CODE_PROMPT=1` skips every `CLAUDE.md`.
  Source: <https://github.com/anomalyco/opencode/blob/dev/services/site/src/docs/content/instructions.mdx>
- Early V2 releases read only `AGENTS.md`. An issue reported this for
  version 2.0.22, and the fallback returned on the `dev` branch on
  2026-11-17. Check the installed version before you rely on the fallback.
  Source: <https://github.com/anomalyco/opencode/issues/53402>

## GitHub Copilot

- Copilot coding agent added `AGENTS.md` support August 28, 2025.
  Source: <https://github.blog/changelog/2025-08-28-copilot-coding-agent-now-supports-agents-md-custom-instructions/>
- Copilot also reads `.github/copilot-instructions.md` (repo-wide, no
  frontmatter), `.github/instructions/*.instructions.md` (path-scoped, needs
  `applyTo` frontmatter), `CLAUDE.md`, and `GEMINI.md`. "The nearest
  AGENTS.md file in the directory tree will take precedence."
  Source: <https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions>
- Copilot CLI v1.0.11 discovers `AGENTS.md` at every directory level from
  the working directory up to the git root. This comes from an issue
  comment, not from vendor docs.
  Source: <https://github.com/github/copilot-cli/issues/1655>
- VS Code lists nested `AGENTS.md` files for its local agent only when the
  experimental `chat.useNestedAgentsMdFiles` setting is on. It is off by
  default. VS Code says that instruction sources are additive and that no
  file order or precedence rule is safe to rely on.
  Source: <https://code.visualstudio.com/docs/agent-customization/custom-instructions>
- Copilot code review reads custom instructions "from the head branch of the
  pull request instead of the base branch" since 2026-07-17. The changelog
  names `copilot-instructions.md`, `*.instructions.md`, agent skills, and
  `AGENTS.md`. The same changelog adds `REVIEW.md`, `GEMINI.md`, and
  `CLAUDE.md` as files that Copilot code review reads. A pull request can
  therefore change the rules of its own review (inference), so an edit to
  an instruction file in a pull request needs a human review.
  Source: <https://github.blog/changelog/2026-07-17-copilot-code-review-customization-and-configurability-improvements>
- Full Copilot-specific detail (path-scoped `applyTo` rules, code-review
  toggles, `excludeAgent`) lives in the sibling
  `github-copilot-repo-instructions` skill, not here.

## Path-scoped mechanisms

A nested `AGENTS.md` scopes a rule by directory. These mechanisms scope a
rule by file pattern. The sources are in the harness sections above.

| Harness | Path-scoped mechanism |
|---|---|
| Claude Code | a rule in `.claude/rules/` with a path scope |
| GitHub Copilot | `.github/instructions/*.instructions.md` with `applyTo` |

This page names no path-scoped mechanism for Codex, Cursor, Gemini CLI, or
opencode. That is a limit of this page, not a statement about those
products. No source measures a path-scoped mechanism against a rule in the
root file. The Copilot files belong to the
`github-copilot-repo-instructions` skill.

## A repository with CLAUDE.md and no AGENTS.md

| Harness | Reads the `CLAUDE.md`? |
|---|---|
| Claude Code | yes |
| Codex | no, unless `project_doc_fallback_filenames` names it |
| opencode | yes, as a fallback; early V2 releases did not |
| Copilot | yes |

Each row follows from the sources in the harness sections above. Report the
missing `AGENTS.md` as a finding. Codex does not load `CLAUDE.md` by default,
but it can still load an override or inherited instructions.

## Where the file lives

- Keep `AGENTS.md` in each repository. GitHub default community health
  files in an account-level `.github` repository "are not included in their
  clones, packages, or downloads", and `AGENTS.md` is not in the list of
  supported default files. An agent in a checkout therefore does not see a
  file that exists only there (inference).
  Source: <https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file>
- `SECURITY.md`, `CONTRIBUTING.md`, and `CODE_OF_CONDUCT.md` can come from
  the account-level repository. That work belongs to the `oss-hygiene`
  skill, not to this one.

## Governance

- AGENTS.md was released by OpenAI in August 2025 and is adopted across a
  large, actively growing set of repositories.
  Source: <https://agents.md>

## Size-cap summary

| Harness | Hard cap | Practical target |
|---|---|---|
| Codex | 32 KiB combined chain; nearest files drop first | well under the cap |
| Claude Code (`CLAUDE.md`) | none documented | under 200 lines |
| Cursor rules | none documented | under 500 lines |
| Copilot repo-wide file | none documented (GitHub's own guidance: ≤ 2 pages) | ≤ 2 pages |
| agents.md spec itself | none | not specified by the spec |

The check script (`../scripts/agents_md_check.py`) enforces the Codex 32
KiB figure as a hard fail and the ~200-line figure as a soft warning, since
that is the only harness-documented number with an enforceable exit code.
It also fails when a project Claude file exists and the script cannot verify
delivery of `AGENTS.md`. If only a `CLAUDE.local.md` exists and the script
cannot verify delivery, it warns instead. The Claude delivery check does not
inspect user settings. It warns about external paths it encounters or files it
tries but cannot read. For Claude delivery checks, the script never reads
files outside the checkout. It also warns, with no change to the exit code,
when a conventional decision directory exists and `AGENTS.md` names none.
