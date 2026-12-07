# Dependency update policy

## Keep unrelated PRs mergeable

Keep GitHub [Dependency Review](https://github.com/actions/dependency-review-action) for changes between the base and head commits.
Run the full advisory scan separately. Keep its failure visible without requiring it for merge.
A merge queue does not correct a failure on the default branch.

For Rust, keep the required `deny` job and run `cargo deny check bans` there.
Run `cargo deny check advisories` in a separate job, as the [cargo-deny action](https://github.com/EmbarkStudios/cargo-deny-action) recommends.
For an advisory without a fix, get approval before adding an exception.
With [cargo-deny 0.21.0 or later](https://github.com/EmbarkStudios/cargo-deny/blob/main/CHANGELOG.md), give each advisory ignore entry a reason and an expiry date.

## Report scheduled failures

Run the same advisory scan daily on the default branch. Keep issue-write permission out of PR jobs.
Add this job to the scheduled workflow. Replace `advisories` with the scan job ID.
Create the dedicated label first. Set the repository variable `SECURITY_OWNER` to an assignable maintainer, not an organization.

```yaml
report:
  needs: advisories
  if: failure() && github.event_name == 'schedule'
  runs-on: ubuntu-latest
  permissions:
    issues: write
  concurrency: security-recheck-issue
  steps:
    - name: Notify the maintainer
      env:
        GH_TOKEN: ${{ github.token }}
        GH_REPO: ${{ github.repository }}
        OWNER: ${{ vars.SECURITY_OWNER }}
        RUN_URL: ${{ github.server_url }}/${{ github.repository }}/actions/runs/${{ github.run_id }}
      run: |
        set -eu
        : "${OWNER:?Set SECURITY_OWNER to an assignable maintainer}"
        issue=$(gh issue list --state open --label security-recheck --limit 1 --json number --jq '.[0].number // empty')
        if [ -n "$issue" ]; then
          gh issue comment "$issue" --body "The scheduled scan failed again: $RUN_URL"
        else
          gh issue create --label security-recheck --assignee "$OWNER" \
            --title "Scheduled dependency scan failed" --body "Review the failed scan: $RUN_URL"
        fi
```

Close the issue after a successful re-check.

## Configure the version-update bot

When Renovate owns version updates, translate existing version groups and ignores into Renovate `packageRules`.
Keep security-specific rules with Dependabot. Set the [Dependabot version PR limit](https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/manage-your-dependency-security/customizing-dependabot-security-prs) to zero for every entry.

Merge these [Renovate options](https://docs.renovatebot.com/configuration-options/) into the existing configuration.
Use automerge only with the repository's approval and required checks.

```json
{
  "prConcurrentLimit": 20,
  "osvVulnerabilityAlerts": true,
  "vulnerabilityAlerts": {"labels": ["security"], "automerge": true},
  "lockFileMaintenance": {
    "enabled": true,
    "schedule": ["before 6am on monday"],
    "automerge": true
  }
}
```

The higher limit leaves more slots for fixes while other PRs wait for review.
Experimental OSV alerts cover direct dependencies only. They can surface RustSec findings without a GitHub alert.
Weekly lockfile maintenance can refresh transitive dependencies. It does not guarantee removal of a yanked version.
Check the new lockfile before closing the issue.

See the [incident fix and policy](https://github.com/paulnsorensen/hallouminate/pull/908) for the Rust example.
