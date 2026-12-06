---
name: repo-review
description: Review repository quality, Git and GitHub practices, and GitHub Actions definitions and runs against project-appropriate guidance. Use for baseline repository audits or branch and PR reviews, with evidence-based findings and explicitly identified access gaps.
---

# Repository review

Read AGENTS.md. Checks and reviews need no specification unless the user requests one. Before implementing fixes, create or update the relevant change specification. Establish the project purpose and maturity from available context; ask only when a material choice remains unclear. A learning repository need not have every production control.

## Scope

- Baseline: local structure/setup, relevant source and tests, dependency files, documentation, Git conventions, available repository settings, Actions definitions and recent runs.
- Change review: identify base/head, use their merge-base diff, and include affected callers/tests/workflows. Distinguish tracked commits, staged changes, and working-tree edits. Review shared dependencies when the change warrants it.
- A review produces findings. Fix requested findings within the user's scope, validate appropriately, and do not treat a review request as permission to change repository settings or publish changes.

Read [review checklist](references/checklist.md) for detailed areas and authoritative sources. Use the connected GitHub tools where sufficient; use authenticated CLI/API reads as a fallback. Fetch the exact repository before assuming visibility or permissions. Git metadata can be stale; distinguish local tracking refs from live remote evidence.

## Evidence and execution

1. Inventory files using rg and read applicable instructions. Identify actual test/build commands and whether workflows exist.
2. Inspect code and tests appropriate to the scope. Run meaningful existing checks. Do not execute downloaded PR scripts with secrets or elevated privileges simply to audit them.
3. Inspect workflow triggers, permissions, dependencies, job conditions, concurrency, timeouts, and the actual results of relevant runs. Existing workflow YAML does not prove enabled execution or passing checks.
4. Inspect available branch/ruleset and security metadata. Report forbidden/unavailable settings as unknown, not absent. An empty accessible list is different from an authorization failure. Redact secrets if logs contain them.
5. Verify current platform-dependent advice using primary sources; link the relevant guidance. Separate recommendations, documented requirements, and project conventions. Avoid numerical quality scores without a defined rubric.

## Report

Lead with consequential findings. For each give priority (high/medium/low), exact file/line or remote evidence, practical consequence, smallest appropriate fix, and how to verify it. Then list optional improvements, checks actually run, and unavailable evidence. State the reviewed revision and whether working-tree changes were included. Do not label a repo compliant or secure merely because selected checks passed.

Save a requested baseline report under `reviews/` with a date and repository label. Keep observed facts distinct from hypothetical scenarios. When a finding has learning value, offer it to learning-lab's review draft; never write it directly into the Learning Log or infer mastery from a fix.
