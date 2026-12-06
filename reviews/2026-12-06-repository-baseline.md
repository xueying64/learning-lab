# Learning Lab repository baseline

Reviewed: 2026-12-06 (Asia/Singapore)
Specification: [0005](../specifications/0005-repository-review-skill.md)
Scope: personal learning workflow repository, local implementation and published GitHub state assessed separately.

## Findings

### Medium: the behavior tests have no automated GitHub check

Evidence: local `tests/test_workflow_state.py` contains 18 passing behavioral tests, but no local `.github/workflows/` exists. The complete published tree at `b9de5a20f4b3758fcc4de0c1986a118050e2d6f9` contains only `.gitignore` and `Learning Plan.drawio`. GitHub's workflow-runs endpoint returned `total_count: 0`.

Consequence: once helper changes are published, a future change to approval or recovery behavior can be merged without those tests running automatically.

Recommendation: in a separate scoped change, add a small PR/push workflow running `python3 -m unittest discover -s tests -v` on a supported Unix runner. Use read-only contents permission, a bounded timeout, and current securely pinned/locked action dependencies. No deployment job is needed for this repository. Follow [GitHub's Actions security guidance](https://docs.github.com/en/actions/reference/security/secure-use).

Validation: observe a real passing PR run, then a controlled failing-test branch to confirm test failures fail the check. No workflow or run was created during this review.

### Low: main currently has no protection or required checks

Evidence: the accessible [main branch endpoint](https://api.github.com/repos/xueying64/learning-lab/branches/main) reported `protected: false` and protection disabled. The [rulesets endpoint](https://api.github.com/repos/xueying64/learning-lab/rulesets) returned an empty list.

Consequence: direct updates to main can bypass review and future checks. The impact is currently limited by the repository's personal learning scope.

Recommendation: after establishing a stable CI check, consider a small ruleset requiring that check and blocking accidental force pushes. Choose review requirements that work for a solo maintainer. Rulesets are a configurable control, not proof of overall code quality; see [GitHub's ruleset documentation](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets).

Validation: inspect the resulting ruleset and test enforcement on a disposable branch/PR. No remote settings were changed during this review.

## Verified implementation properties

- Three skills have valid metadata and resolvable local references; installed files match the validated staging copies.
- Eighteen isolated tests pass for draft approval, stale revisions, interrupted creates, no-op completed sessions, sequential operations, concurrency, external practice, and candidate dispositions.
- `.learning-lab/`, `.env`, and Python cache files are ignored. Git status does not expose the live private session journal or workflow candidate register.
- Helpers use standard-library code, atomic replacement, and advisory locks; they contain no Notion/GitHub credentials or direct network client.
- The approval field is an audit record of a real user response, not a cryptographic authorization system. The skill must enforce the human review boundary.
- A live user-approved log was created, its body matched the approved draft, and a second sync plan contained no operations. A remote Session ID query returned exactly one entry.
- New activity relations require concrete existing IDs in this version. Creating an activity and then linking a new log uses two reviewed batches.

## Access and validation limits

- Reviewed local base: `b9de5a20f4b3758fcc4de0c1986a118050e2d6f9`, plus the uncommitted implementation in this working directory. The implementation has not been pushed and is not part of the published commit.
- GitHub connector metadata reports read access, without admin/push permissions for this connection. Settings not exposed by accessible endpoints remain unknown.
- The connector rejected the workflow-list endpoint as unsupported. Absence of workflow files was established from the complete published tree instead, and the workflow-runs endpoint was accessible.
- Local `gh auth status` failed with DNS resolution errors. Its summary also called the token invalid; network failure means credential validity was not established. No reauthentication is recommended based on that output alone.
- Actions settings, security alerts, and account-specific security-feature configuration were not verified. No claim is made that these are disabled.
- This chat's Notion access worked. Skill discovery and Notion access in a separate VS Code client remain unverified.
- Tests ran on Python 3.14.2/macOS. The documented 3.10+ baseline has not been exercised as a version matrix. `fcntl` makes the helpers Unix-specific.

## Optional future work

After first use in VS Code, consider a personal installation if the same skills need to be available in independent build repositories. Keep one maintained source. A license decision is appropriate if distributing these skills publicly for reuse. Neither requires changing the learning workflow now.
