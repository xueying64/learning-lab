# Review areas

Use relevant checks, not a mandatory list of technologies. Record what was actually observed and how current it is.

| Area | Evidence to inspect |
| --- | --- |
| Setup | README instructions, runtime versions, reproducible dependency installation, lockfiles where appropriate, runnable examples |
| Code | Boundaries, error paths, input handling, concurrency, persistence, maintenance complexity, user-visible behavior |
| Tests | Meaningful assertions on behavior and failures; tests for changed critical paths; documented commands; no arbitrary coverage target |
| Repository hygiene | Ignore rules, generated output, accidental secrets, licenses if distribution requires one, large artifacts and appropriate storage |
| Git collaboration | Focused commits/PRs, useful descriptions, review expectations suitable for the team, current default branch, rulesets and required checks when accessible |
| CI reliability | Appropriate pull_request/push triggers, required jobs that actually run, conditions that can skip checks, failure propagation, timeouts, cancellation, cache correctness |
| Actions security | Minimum GITHUB_TOKEN permissions, handling of untrusted expressions/code, third-party action versions and immutable references or supported locking, secret scope, fork PR behavior, runner isolation |
| Maintenance | Dependency/action updates, security alerts when accessible, release/deployment needs, current workflow run failures |

For this repository, Python helper correctness, reviewed-write boundaries, private state exclusion, skill discovery, and clear setup matter most. Docker, deployments, CODEOWNERS, or elaborate branching are not automatic requirements.

## Read-only remote examples

Prefer the connected GitHub plugin when its tools support the requested read. If using gh, these are examples to adapt to the known repository and default branch:

```bash
gh repo view OWNER/REPO --json nameWithOwner,visibility,defaultBranchRef
gh api repos/OWNER/REPO/actions/workflows
gh api 'repos/OWNER/REPO/actions/runs?per_page=10'
gh api repos/OWNER/REPO/rulesets
gh api repos/OWNER/REPO/branches/BRANCH/protection
```

Access errors must be reported accurately. CLI DNS failures do not establish invalid credentials even if a summary also says the token is invalid. A 404 from a permission-gated endpoint can be ambiguous. Do not expose credential values or print authentication config files.

## Primary sources

- Actions security: https://docs.github.com/en/actions/reference/security/secure-use
- Workflow syntax: https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax
- Repository rulesets: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets
- Security features and availability: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-security-and-analysis-settings-for-your-repository

Open current documentation when a recommendation depends on product behavior. Do not copy stale action versions or guess commit hashes.
