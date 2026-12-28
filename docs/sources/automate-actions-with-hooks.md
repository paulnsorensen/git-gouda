# Automate actions with hooks

The Claude Code documentation page on hooks, last verified 2026-12-28, supports the claim that a hook can block a tool call in every permission mode and can return its reason to the model.
Canonical source: [Automate actions with hooks](https://code.claude.com/docs/en/hooks-guide)

## How a Claude Code hook blocks an action

The Automate actions with hooks page describes two ways for a hook to block an action.

- A `PreToolUse` hook that returns `permissionDecision: "deny"` "blocks the tool even in `bypassPermissions` mode". Such hooks run before any permission-mode check.
- A hook can "exit 2 to block the action" and write a reason to stderr.

## Where the reason of a Claude Code hook goes

The Automate actions with hooks page says that the stderr text of a blocking hook goes to different places. "Depending on the event, Claude receives it as feedback so it can adjust, the user sees it, or no message appears".

## Limits of Claude Code hooks

The Automate actions with hooks page names these limits.

- Some events cannot be blocked.
- A `PostToolUse` hook cannot undo an action, because the tool has already run.
- Without managed settings and a team or enterprise login, a mod can approve a call that a `PreToolUse` hook blocked.

The page describes Claude Code only. The research run of 2026-12-28 read no hook documentation for other harnesses.

The wiki uses this source in [rule enforcement evidence](../rule-enforcement-evidence.md).

_Source: capture of the canonical source, fetched 2026-12-28 · Updated: 2026-12-28 · Supersedes: none._
