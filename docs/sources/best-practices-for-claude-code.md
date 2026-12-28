# Best practices for Claude Code

The Claude Code documentation page on best practices, last verified 2026-12-28, supports the claim that a rule which cannot bend belongs in a hook or a deny rule, and that an instruction file holds only what the code cannot show.
Canonical source: [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices)

## What the best practices page says an instruction file holds

The Best practices for Claude Code page says that `CLAUDE.md` works best when it holds only what Claude could not work out from the code. It lists four kinds of content.

- How to confirm work in the repository: the exact test, typecheck, and lint commands.
- Places where the code is misleading, such as an old pattern that new code must not copy.
- "Decisions that aren't in the repo", such as which error helper the team settled on.
- Anything that the author has corrected twice already.

## What the best practices page says about enforcement

The Best practices for Claude Code page separates guidelines from rules. "For a rule you don't want left to Claude's judgment, use a hook, a deny rule, or a managed setting." It adds that `CLAUDE.md` is for guidelines, "and Claude is allowed to decide a guideline doesn't apply".

## Advice that the best practices page withdraws

The Best practices for Claude Code page has a table of old advice and the reason that each item is gone.

- Old advice: add IMPORTANT or capitals to an instruction that Claude keeps missing. Reason: "piling on emphasis mostly makes Claude over-apply the rule. If it's a rule that can't bend, turn it into a hook or a deny rule."
- Old advice: describe the architecture and file layout in `CLAUDE.md`. Reason: "Claude reads the repo itself. Only write down what isn't in there."

## Limits of the best practices page

The Best practices for Claude Code page is vendor documentation. It gives recommendations and no measurements. The research run of 2026-12-28 found no measurement of emphasis markers.

The wiki uses this source in [rule enforcement evidence](../rule-enforcement-evidence.md), [instruction file content evidence](../instruction-file-content-evidence.md), and [rule wording evidence](../rule-wording-evidence.md).

_Source: capture of the canonical source, fetched 2026-12-28 · Updated: 2026-12-28 · Supersedes: none._
