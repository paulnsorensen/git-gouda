# Dependency update policy

## Keep unrelated PRs mergeable

Keep GitHub [Dependency Review](https://github.com/actions/dependency-review-action) for changes between the base and head commits.
Run the full advisory scan separately. Keep its failure visible without requiring it for merge.
A merge queue does not correct a failure on the default branch.

For Rust, keep the required `deny` job and run every enforced non-advisory check there, such as `cargo deny check bans licenses sources`.
Run `cargo deny check advisories` in a separate job, as the [cargo-deny action](https://github.com/EmbarkStudios/cargo-deny-action) recommends.
For an advisory without a fix, get approval before adding an exception.
With [cargo-deny 0.21.0 or later](https://github.com/EmbarkStudios/cargo-deny/blob/main/CHANGELOG.md), give each advisory ignore entry a reason and an expiry date.

## Report scheduled failures

Run the same advisory scan daily on the default branch. Do not set `continue-on-error` on its job or step; the reporter needs its failure result. Keep issue-write permission out of PR jobs.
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
          gh issue comment "$issue" --body "@$OWNER The scheduled scan failed again: $RUN_URL"
        else
          gh issue create --label security-recheck --assignee "$OWNER" \
            --title "Scheduled dependency scan failed" --body "Review the failed scan: $RUN_URL"
        fi
```

Close the issue after a successful re-check.

## Keep Dependabot security updates

When Renovate owns version updates, set the [Dependabot version PR limit](https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/manage-your-dependency-security/customizing-dependabot-security-prs) to zero in each entry.
Keep security-specific rules with Dependabot. Route version groups and ignores to /bot-dependency-automerge before disabling Dependabot version updates.

See the [incident fix and policy](https://github.com/paulnsorensen/hallouminate/pull/908) for the Rust example.
