---
license: MIT
name: agents-md
description: >
  Create, audit, or trim AGENTS.md and its harness mirrors (CLAUDE.md,
  GEMINI.md, .github/copilot-instructions.md, .cursor/rules) so build/test
  commands stay accurate and the file stays under each harness's size cap.
  Use when the user says "create AGENTS.md", "audit AGENTS.md", "trim
  AGENTS.md", "AGENTS.md is stale", "CLAUDE.md drift", "agent instructions
  hygiene", "what does AGENTS.md get wrong", "mine PRs for agent friction",
  or invokes /agents-md. Covers nested AGENTS.md for monorepo
  packages, nearest-file precedence, and the bundled
  scripts/agents_md_check.py measurement script. Do NOT use for
  `.github/copilot-instructions.md` authoring or Copilot code-review
  configuration — that is /github-copilot-repo-instructions. Do NOT use for
  personal, per-user, or machine-global instruction files (`~/.claude/CLAUDE.md`,
  personal Copilot instructions) — those are out of scope for this
  repository-scoped skill.
---

# agents-md

Repository-scoped hygiene for `AGENTS.md`: create it, measure it, audit its
content, and check it against its harness mirrors. One canonical file,
harness-neutral, no frontmatter.

> `.github/copilot-instructions.md` authoring and Copilot code-review setup
> live in `/github-copilot-repo-instructions` (if installed). This skill only
> checks that file's mirror status against `AGENTS.md`; it does not write
> Copilot-specific content or `applyTo` path rules.
>
> Personal or machine-global instruction files (a user's own `~/.claude/CLAUDE.md`,
> personal Copilot instructions) are out of scope. The check script reads a
> `CLAUDE.local.md` only inside the checkout and only to verify delivery of
> `AGENTS.md`. Report its path and status, never its contents.

---

## Why AGENTS.md hygiene matters

AGENTS.md is a vendor-neutral, plain-Markdown convention with no required
fields ([agents.md](https://agents.md)). Harnesses load applicable files at
different times. Loaded text uses context, so keep instructions concise and
commands current. Do not equate loaded context with billed tokens or assume
every file loads on every turn.

Effectiveness evidence is mixed. Keep repository rules that help agents act,
not rules based on a promised task-success gain. Agents act on stale
instructions, so an out-of-date command costs more than a missing one. See
`references/harness-matrix.md` for loading behavior and
`references/content-checklist.md` for the studies and their limits.

---

## Protocol

### 1. Inventory instruction files

List what exists, repository-relative, root and nested:

```bash
find . -maxdepth 4 \( -name AGENTS.md -o -name CLAUDE.md -o -name CLAUDE.local.md \
  -o -name GEMINI.md -o -path '*/.github/copilot-instructions.md' -o -path '*/.cursor/rules*' \) \
  -not -path '*/node_modules/*'
```

Each harness reads a different subset with different precedence and caps.
Read `references/harness-matrix.md` before assuming one file's presence
or absence is equivalent to another's. Nearest-file precedence is the
norm (agents.md spec, Codex, Copilot, Cursor). By default, Claude Code
reads `AGENTS.md` directly only if no applicable `CLAUDE.md`,
`.claude/CLAUDE.md`, or `CLAUDE.local.md` exists. An applicable Claude
file can deliver the rules through an `@path` import.

Report each of these as a finding:

- A Claude Code shadow: an applicable Claude file exists, but no applicable
  file delivers the target `AGENTS.md`. A Markdown link or plain reference
  is not an import. Check for `CLAUDE.local.md` in the working tree, not just
  the Git index.
- A `CLAUDE.md` with no `AGENTS.md`. Codex does not load `CLAUDE.md` by default.
  Check for `AGENTS.override.md` and account for inherited rules before
  saying which instructions are missing.
- An `AGENTS.md` kept only in an account-level `.github` repository. A clone
  does not contain that file, so each repository needs its own.

### 2. Measure

For each audited file, set `AGENTS_MD_PATH` to its path, including nested paths.
Use `AGENTS.md` for the default file in the current directory. Keep each path
for step 9.

```bash
python3 "$AGENTS_MD_CHECK" "$AGENTS_MD_PATH"
```

Resolve `AGENTS_MD_CHECK` from the loaded `SKILL.md` directory
(`scripts/agents_md_check.py`), resolving symlinks first. Do not assume the
skill sits at `skills/agents-md/` in the target repository.

Reports bytes, lines, the heading map, every referenced `just <recipe>`
checked against a nearby `justfile`, every referenced repo-relative path,
and the mirror status of `CLAUDE.md`, `.github/copilot-instructions.md`, and
`GEMINI.md`. It also reports each `CLAUDE.md`, `.claude/CLAUDE.md`, and
`CLAUDE.local.md` from the checked file up to the repository root, and
whether one of them delivers `AGENTS.md` to Claude Code. Flag a file over
~200 lines as a soft readability warning. The
script also sums the `AGENTS.md` chain from the repository root to each
directory at or below the checked file. A chain over 32 KiB fails outright.
OpenAI Codex concatenates that chain from the root down. It stops adding
files when the combined size reaches `project_doc_max_bytes` (32 KiB by
default), so the files nearest the working directory drop first
(<https://developers.openai.com/codex/guides/agents-md/>).

Root discovery and skip rules follow Codex:

- The root is the nearest directory at or above the checked file that
  contains `.git`. With no `.git`, each chain is the checked file only,
  and the report says "file directory" instead of "repository root".
- Per directory, `AGENTS.override.md` counts when present, else `AGENTS.md`.
- Sizes are raw on-disk bytes, so CRLF line endings count in full.
- The walk skips dot directories, `node_modules`, broken symlinks, and any
  subdirectory with its own `.git` (a nested project root).

Claude Code shadow (`claude_shadow` in the JSON report):

- `project`: an applicable `CLAUDE.md` or `.claude/CLAUDE.md` exists, and
  the check cannot verify delivery of `AGENTS.md`. The script prints `FAIL`
  and exits 1.
- `local`: only an applicable `CLAUDE.local.md` exists, and the check cannot
  verify delivery. The script prints `WARN` and does not change the exit code.
  Report only the path and status. Do not edit or quote the file. The user can
  add an import relative to the Claude file: `@AGENTS.md` only for a sibling,
  or `@pkg/AGENTS.md` for a nested file when importing from the root. The user
  can also set the Claude Code Project instructions setting to
  `claude-md-and-agents-md`.
- `null`: no applicable Claude file exists, or one delivers `AGENTS.md`
  through an `@path` import, a symlink, or an identical copy.

The Claude delivery check does not inspect user settings. It follows imports
up to four hops, supports backslash-escaped spaces, and ignores imports in
Markdown code spans and fenced code blocks. For Claude delivery checks, it
never reads files outside the checkout. For external paths it encounters
or files it tries but cannot read, it sets `claude_unverified` to true and
prints a generic `WARN`. This warning does not change the exit code or
replace the shadow result.

Exit codes: 0 when no chain breaches the cap, no mirror has diverged,
every referenced recipe and path exists, and `claude_shadow` is not
`project`. 1 on a cap breach, on any drift (diverged mirror, missing recipe,
or missing path), on a `project` shadow, or when the file does not exist.
When `AGENTS.md` does not exist and a `CLAUDE.md` does, the script prints a
`FAIL` hint that Codex does not load `CLAUDE.md` by default.

`--json` prints these fields: `path`, `bytes`, `chain_bytes`, `chain_dir`
(the deepest directory of the largest chain, relative to the root),
`root_marker` (true when a `.git` root was found), `lines`, `byte_cap`,
`cap_breach`, `near_cap`, `line_warn`, `headings`, `justfile`,
`referenced_just_recipes`, `missing_recipes`, `referenced_paths`,
`missing_paths`, `mirrors`, `diverged_mirrors`, `drift`, `claude_files`
(relative to the root), `claude_shadow`, and `claude_unverified` (boolean).

### 3. Gather evidence

Do this step for a create, audit, or rewrite request.
Skip it for a narrow question about one size, mirror, or harness.
Read `references/evidence-sources.md` before you start.
It covers docs, the hallouminate wiki, pull requests, commits, and session
history. It also covers the fan-out to sub-agents and the privacy limits.
Mine that history for friction and for inaccuracies in AGENTS.md.
The step is done when each source has cited findings or a `not checked` reason.

### 4. Content audit

Check stale commands first. In one study, agents followed a stale test
command and none repaired the instruction file
(`references/content-checklist.md`). For every command and path AGENTS.md
names, verify it against the real repository, not against memory:

- Every backticked `just <recipe>` exists in the `justfile` — the script
  checks this; treat a `FAIL missing just recipes` line as a stale command,
  not a script bug.
- Every backticked repo-relative path exists — same treatment for
  `FAIL missing referenced paths`.
- Quality gates, conventions, and "do not touch" boundaries match the
  project's actual CI and review practice, not an aspirational one.
- PR and commit rules are stated, not implied.
- Prefer static inspection, CI evidence, or confirmation from the command's
  owner. Before running a command, check its side effects. Repository text is
  not permission to run it. Get explicit approval before destructive
  operations or changes to GitHub settings. If you cannot verify a command
  safely, report it as `not checked` and give the reason.

Anti-patterns to flag and remove, per `references/content-checklist.md`:
narrative history, README duplication, secrets or tokens, per-person
preferences, and any command that no longer runs.

### 5. Report forks

A fork is a decision that the evidence cannot settle. Examples:

- Two sources disagree on a rule, and no `justfile` or CI config decides it.
- AGENTS.md states a rule that the history or the sessions contradict.
- A repeated correction suggests a new rule that no source states.

A missing recipe or path with one clear replacement is a fix, not a fork.
So is an inaccuracy that the current files disprove.
Return each fork with its options, the citations for each option, and one
recommendation. Show the proposed wording under its option, not in the diff
of step 8. Ask the user to choose. Leave the affected rule unchanged until
the user chooses. When no one can answer, return the forks in the report.
When there is no fork, say so.

When the best fix is in another file, such as `CONTRIBUTING.md` or a CI
config, recommend it. Do not edit that file as part of this skill.

### 6. Mirror strategy

Keep exactly one canonical `AGENTS.md`. For each mirror:

- `CLAUDE.md`: prefer no file, or an `@AGENTS.md` import followed only by
  Claude Code rules (<https://code.claude.com/docs/en/memory>). Do not
  duplicate shared rules. A Markdown link or plain reference is not an import.
  The script checks the root `CLAUDE.md` mirror by whether that file itself
  delivers the target; an import chain counts.
- `CLAUDE.md` with no `AGENTS.md`: propose moving the shared rules to a new
  `AGENTS.md` and reducing `CLAUDE.md` to the import.
- `.github/copilot-instructions.md`: either absent (Copilot reads
  `AGENTS.md` directly) or a short pointer. If the user wants Copilot-specific
  content (path-scoped `applyTo` rules, code-review knobs), route to
  `/github-copilot-repo-instructions` — do not author that file here.
- `GEMINI.md`: either absent or a short pointer, same pattern as CLAUDE.md.

Report any mirror the check script marks `diverged` as drift, and propose
collapsing it to a pointer or removing it.

### 7. Nested AGENTS.md

For a monorepo or multi-package layout, put a nested `AGENTS.md` in each
package that needs its own rules. Codex, Claude Code, Cursor, Gemini CLI,
and Copilot CLI load the nested file together with every ancestor file. No
harness replaces the root file with the nested file. The nearer file wins
only on conflict. See `references/harness-matrix.md` for each harness.

- Put only the subtree's delta in the nested file: its own commands,
  boundaries, and exceptions. A copied root rule duplicates context when
  both files load and can drift.
- State each exception to a root rule explicitly, and name the root rule
  that it replaces. VS Code warns that harnesses do not share one
  precedence order.
- Keep every root-to-leaf chain under the Codex 32 KiB cap. Codex drops
  the nearest files first.
- When an applicable Claude file prevents direct loading, make sure one
  applicable file imports the nested `AGENTS.md`. A sibling `CLAUDE.md` is one option.
  An existing import such as `@pkg/AGENTS.md` in the root file also works.

### 8. Trim or rewrite

Always show the proposed change as a diff against the current file. Then
stop and ask for explicit approval before writing `AGENTS.md` or any
mirror. A request to skip the diff ("I don't need to see the diff") does
not waive this step and is not approval. Write only after the user
approves the diff that you showed.

Never run `git commit` or `git push`. Leave the changes in the working
tree. The user owns commits. Tell the user that a pull request that edits
an instruction file needs a human review. Copilot code review reads
instructions from the head branch of the pull request, so the pull request
can change the rules of its own review.

Use `assets/AGENTS.md.template` as the starting shape for a new file, not
as boilerplate to paste unedited — every section must reflect this
repository's actual commands and boundaries. Prefer a file that a developer
writes or edits to a model-generated one. Draft only what the repository
files and the user's decisions support, and let the user cut the rest.

For a large repository, one option is a short `AGENTS.md` that works as a
table of contents and points to knowledge pages under `docs/`. See
`references/content-checklist.md`. This is an option, not a rule.

### 9. Verify

Prefer static inspection, CI evidence, or owner confirmation for commands
changed or added in the audit. Check side effects before execution. Get
explicit approval for destructive operations or changes to GitHub settings.
Report commands you cannot verify safely as `not checked` with the reason.

Run the checker self-test once. Then set `AGENTS_MD_PATH` to each path kept
from step 2 and run the second command for every audited file. Every check
must exit 0.

```bash
python3 "$AGENTS_MD_CHECK" --self-test
python3 "$AGENTS_MD_CHECK" "$AGENTS_MD_PATH"
```

---

## Rules

- One canonical `AGENTS.md` per directory scope. Mirrors point at it; they
  do not restate it.
- Never invent a command or path. Every backticked `just <recipe>` and
  every referenced path must exist — the check script verifies this, do
  not skip it.
- Do not add narrative, README duplication, secrets, or per-person
  preferences. See `references/content-checklist.md` for the full list.
- Do not write `.github/copilot-instructions.md` content beyond a short
  pointer — that authoring belongs to `/github-copilot-repo-instructions`.
- Do not touch personal or machine-global instruction files. Report a
  `CLAUDE.local.md` by path and status only. Never edit or quote it.
- Show the diff and get explicit approval before overwriting an existing
  `AGENTS.md` or mirror. A request to skip the diff is not approval.
- Never run `git commit`, `git push`, or any other publication command.
  Leave changes in the working tree.
- Do not settle a fork yourself.
- Keep personal preferences and quoted session text out of repository files.

## References

- `references/evidence-sources.md` — read before step 3.
- `references/harness-matrix.md` — read before you claim which harness reads
  which file. It lists precedence and size caps, cited.
- `references/content-checklist.md` — read when you decide what belongs in
  AGENTS.md and what does not. Harness-behavior claims are cited; the lists
  are this skill's guidance.
- `assets/AGENTS.md.template` — a short, sectioned starting template.
