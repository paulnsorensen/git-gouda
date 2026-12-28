# Actions event policy for `pull_request_target`

Since 2026-12-02, GitHub blocks the `pull_request_target` event in public repositories unless an applicable Actions event policy allows it.[^changelog] Private and internal repositories are not affected, and GitHub Enterprise Server is not affected.[^changelog]

This file holds the detection, the safety check, the payload, and the verification for step 6 of the protocol.

## Recognize a blocked run

The block is easy to miss. A blocked run has the conclusion `startup_failure`, no jobs, and no logs. `gh run view` says only "This run likely failed because of a workflow file issue". The real reason is in the annotation on the web page of the run: "GitHub restricts `pull_request_target` on public repositories by default."[^observed]

In the observed repositories, these runs blocked no merge, and weeks passed before anybody saw them. Look for them actively.

## 1. Detect

Run these read-only commands from an up-to-date checkout of the default branch. GitHub reads a `pull_request_target` workflow from the default branch, not from the pull request.[^secure]

```bash
gh repo view "$REPO" --json visibility --jq '.visibility'
grep -rlE --include='*.yml' --include='*.yaml' '^[^#]*pull_request_target' .github/workflows
gh run list -R "$REPO" --event pull_request_target --limit 20 \
  --json databaseId,workflowName,conclusion,createdAt,url
```

Then read the policies. This block stops at the first failed read:

```bash
ids="$(gh api --paginate "repos/$REPO/actions/policies?per_page=100" --jq '.policies[].id')" ||
  { echo "policy state unknown: cannot read the list" >&2; exit 1; }
while read -r id; do
  [ -n "$id" ] || continue
  gh api "repos/$REPO/actions/policies/$id" ||
    { echo "policy state unknown: cannot read policy $id" >&2; exit 1; }
done <<< "$ids"
```

- Stop here if the visibility is not `PUBLIC`, or if no file has the trigger. No policy is necessary.
- `grep` finds text. Read the `on:` block of each match to confirm the trigger, and record every event in that block.
- Read each policy by id, as the loop does. The list response omits `conditions` and `rules`, although the docs schema shows them.[^observed] A list entry thus cannot show which files or events a policy allows. A missing `workflow_path` means "all workflows" only in a response by id.
- The policy list includes organization and enterprise policies by default. `source_type` names the level.[^rest]
- An HTTP 404 does not mean that there is no policy. The list endpoint also returns 404 to a token without access.[^observed] It needs the "Administration" repository permission with write access, also for `GET`.[^permission]
- If the list or one active policy cannot be read, or a policy by id has no `rules`, stop and report the policy state as unknown. This also applies to an organization or enterprise policy that the repository endpoint does not return.

## 2. Check that each workflow is safe

Check each file before you propose to allow it. Also read each local composite action and reusable workflow that it calls.

1. **Is `pull_request` sufficient?** Prefer it when the workflow needs no secrets and no write token for pull requests from forks.[^secure] Propose that trigger change and no policy.
2. **Does it get pull request code?** Look for `actions/checkout` with a `ref:` or `repository:` from the pull request, `refs/pull/`, `git fetch`, `gh pr checkout`, and a downloaded artifact from a pull request run. Do not allow such a file. GitHub accepts a checkout that is only read as data,[^secure] but this skill cannot prove that no later step runs the code.
3. **Does it put untrusted text into a script?** Look for `${{ github.event.* }}` and `${{ github.head_ref }}` inside `run:` and inside `script:`. A title, a body, or a branch name can contain a command. The text must go through `env:` first.
4. **Are the permissions minimal?** The workflow must set `permissions:` to only what it uses.

| Failed check | Result |
|---|---|
| 1 | Propose the change to `pull_request`. No policy |
| 2 or 3 | Report the line and do not allow the file. Recommend that the user removes the trigger or corrects the file |
| 4 | Propose the smaller `permissions:` block first. Allow the file after that change is on the default branch |

Do not allow a file on the promise of a later fix. Do not tell the user that the default block protects a file that you left out. Report its blocking state as unverified: see [What the docs do not say](#what-the-docs-do-not-say).

## 3. Render the policy

Name each file that passed. Never use `~ALL`, an empty `include` list, a glob, or a policy without `workflow_path`. An empty list and a missing `workflow_path` both target all workflows.[^rest]

`allowed_events` is an allowlist that applies to every workflow that the policy matches.[^labeler] List all events from the `on:` block of the file, not only `pull_request_target`. Use one policy for files with the same events, and a separate policy for a file with different events.

```bash
WORK="$(mktemp -d)" # Keep this path for step 4.
FILES='[".github/workflows/pr-auto-label.yml"]'
EVENTS='["pull_request_target", "workflow_dispatch"]' # All events of the file.
jq -n --argjson files "$FILES" --argjson events "$EVENTS" '{
  name: "allow pull_request_target for metadata-only workflows",
  enforcement: "active",
  conditions: {workflow_path: {include: $files, exclude: []}},
  rules: [{type: "restrict_action_events", parameters: {allowed_events: $events}}]
}' > "$WORK/new-policy.json"
```

Use `active` or `disabled` for `enforcement`. The value `evaluate` needs GitHub Enterprise.[^rest]

This payload shape passed a live check on 2026-12-28 with `pull_request_target` as its only event: the `POST` returned success, and the next `pull_request_target` run of the named file passed and added its label.[^live]

## 4. Ask, then apply

Show the user the payload, the files that it allows, and the result of each safety check. Wait for explicit confirmation. A request to "just fix it" is not a confirmation of the payload.

Decide from the full policies that you read by id in step 1, not from the list. Look only at policies with a `restrict_action_events` rule that targets the file. A target is broad if `include` is `~ALL`, empty, or a glob, or if `workflow_path` is missing. Use the first row that matches:

| Existing policies | Action |
|---|---|
| An active organization or enterprise policy omits the event | Do not try to work around it. Send the user to the owner of that policy |
| An active repository policy with a broad target omits the event | Do not add the event to it, because that also allows unchecked files. Report the policy. Offer to [move the file out of it](#move-a-file-out-of-a-broad-policy) |
| An active repository policy names the file but omits the event | If all its files passed step 2, show a diff and ask before a `PUT`. Otherwise, report the files that failed and let the user decide |
| At least one active policy targets the file, and all of them allow the event | No policy change. An earlier run may have stopped before the verification, so do step 5 first. Look for a different cause only if a run that is newer than the policy is blocked. If the target is broad, also report each unsafe file that it allows |
| Only a `disabled` or `evaluate` policy targets the file | Report it. Offer to activate it only if it names its files, all of them passed step 2, and it allows all their events. Otherwise, offer only a new policy |
| No policy targets the file | `POST` a new policy after confirmation |

### Write only what the user approved

A policy applies to a path, not to the version of the file that you checked. The file or the policies can change while you wait for the confirmation. Immediately before each write, read the policies again as in step 1, and check that the default branch did not move:

```bash
[ "$(gh api "repos/$REPO/commits/HEAD" --jq '.sha')" = "$(git rev-parse HEAD)" ] ||
  { echo "stop: the checkout is not the current default branch" >&2; exit 1; }
```

If the default branch moved, update the checkout and repeat step 2. If a checked file, a local action that it calls, or a policy changed, show the new state and ask again.

Create, only after the user confirms the payload:

```bash
POLICY_ID="$(gh api -X POST "repos/$REPO/actions/policies" --input "$WORK/new-policy.json" --jq '.id')"
```

Update: the docs do not say if a `PUT` keeps an omitted `rules` field. Read the policy, change only the necessary values, and send every field back. First, set `POLICY_ID` to the id of the existing policy and prepare the diff:

```bash
gh api "repos/$REPO/actions/policies/$POLICY_ID" \
  --jq '{name, enforcement, conditions, rules} | with_entries(select(.value != null))' \
  > "$WORK/existing-policy.json"
# This example adds the event to the current list. It changes nothing else.
jq '(.rules[] | select(.type == "restrict_action_events") | .parameters.allowed_events)
    |= (. + ["pull_request_target"] | unique)' \
  "$WORK/existing-policy.json" > "$WORK/updated-policy.json"
diff <(jq -S . "$WORK/existing-policy.json") <(jq -S . "$WORK/updated-policy.json")
```

Show the diff and stop. Only after the user confirms it, apply it. The `PUT` replaces the policy, so this block writes only if the policy is still the one in the diff:

```bash
gh api "repos/$REPO/actions/policies/$POLICY_ID" \
  --jq '{name, enforcement, conditions, rules} | with_entries(select(.value != null))' |
  diff "$WORK/existing-policy.json" - &&
  gh api -X PUT "repos/$REPO/actions/policies/$POLICY_ID" --input "$WORK/updated-policy.json"
```

### Move a file out of a broad policy

An `exclude` entry removes all the rules of the broad policy for that file, not only the event rule. The other rule types are `restrict_actions_actors` and `require_lockfile`.[^rest]

1. Tell the user which other rules the broad policy has.
2. Render the new policy for the file as in step 3, and copy those other rules into it without a change. If the user does not want a rule, name the protection that the file loses.
3. Show the new policy and the `exclude` diff together, and ask one time for both writes.
4. Create the new policy first. Then add the file to `exclude` with a `PUT`. If the second write does not occur, the broad policy still covers the file, so no protection is lost, but the run can stay blocked.
5. Read both policies back, and compare the other rules.

Never delete or disable an existing policy without a separate confirmation. The same settings are in the web interface under Settings > Actions > Policies.[^howto]

## 5. Verify with a real run

A success response from the API shows only that the policy exists. Read it back, then wait for a new event that the workflow listens to, such as the next pull request. Do not open a test pull request without the user's approval.

```bash
gh api "repos/$REPO/actions/policies/${POLICY_ID:?set the policy id}"
RUN_ID="$(gh run list -R "$REPO" --workflow pr-auto-label.yml --event pull_request_target \
  --limit 1 --json databaseId --jq '.[0].databaseId')"
gh run view "$RUN_ID" -R "$REPO" --json createdAt,conclusion,jobs
```

- The run must be newer than the policy, have at least one job, and not end as `startup_failure`.
- If the file has other events, check one run of each. Also check that a workflow that the policy does not name still runs.
- If you left out an unsafe file, check its next `pull_request_target` run too. If that run has jobs, the file is not blocked: tell the user immediately.
- Until such a run exists, report "policy created, not verified".

## What the docs do not say

Checked on 2026-12-28. Tell the user about a point below if the decision depends on it. Do not state it as a fact.

- Whether the default block still covers a file that no policy names. The docs say only that the default policy "does not replace an applicable event policy that you have already configured".[^secure]
- How several policies that match one file combine. The docs say only that protections "layer".[^howto] Thus avoid two event policies for one file.

## Sources

[^changelog]: GitHub Changelog, 2026-11-02: <https://github.blog/changelog/2026-11-02-pull_request_target-blocked-by-default-december-2>
[^secure]: GitHub Docs, "Securely using pull_request_target": <https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target>
[^rest]: GitHub Docs, "REST API endpoints for GitHub Actions policies": <https://docs.github.com/en/rest/actions/policies>
[^permission]: GitHub Docs, "Permissions required for fine-grained personal access tokens": <https://docs.github.com/en/rest/authentication/permissions-required-for-fine-grained-personal-access-tokens>
[^howto]: GitHub Docs, "Governing execution of GitHub Actions workflows": <https://docs.github.com/en/actions/how-tos/administer/control-workflow-execution>
[^labeler]: `actions/labeler` README, "Notes regarding `pull_request_target` event": <https://github.com/actions/labeler#notes-regarding-pull_request_target-event>
[^observed]: Observed on public repositories in December 2026. The GitHub docs do not describe it.
[^live]: The `pr-auto-label` run on <https://github.com/paulnsorensen/skillz-that-grillz/pull/949>.
