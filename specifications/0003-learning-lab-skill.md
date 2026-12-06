# Learning Lab skill and local session journal

Status: Complete — local implementation and current-client validation
Created: 2026-12-06
Related specification: 0002-learning-lab-system.md

## Request and outcome

Implement the approved Learning Lab workflow for Codex: project mapping, session capture, mandatory draft review, and recoverable Notion synchronization.

## Scope

Create the repository skill, focused references, project configuration, and a Python standard-library helper for local draft revisions, approvals, and operation checkpoints. Document setup and usage. Notion writes are performed through available authenticated tools by the skill; the helper does not store credentials or independently contact Notion.

## Intended changes

1. Verify current-session tool access and record separately whether VS Code access has been verified.
2. Create `.agents/skills/learning-lab/`, `.learning-lab.json`, and usage documentation.
3. Implement atomic local state storage with session IDs, exact draft hashing, explicit recorded approval, per-operation intents/results, and single-session locking.
4. Specify remote reconciliation before retries; never blindly repeat a create after an uncertain result.
5. Ignore private drafts, approval evidence, local checkpoints, and Python cache files in Git.

## Acceptance criteria

- Start and external-practice capture do not require a local practice directory or a fabricated Build record.
- Drafts include main learning, optional side topics, and all proposed Notion operations for review.
- Unapproved or changed drafts cannot produce an executable sync plan through the helper.
- A started operation survives interruption and must be reconciled before further writes.
- Completed operation IDs cannot be replayed. Draft edits cannot silently replace already-synced operations.
- Configuration stores real database IDs, but does not invent goal/build mappings.
- The skill pauses for actual user approval before any wrap-up writes.

## Validation plan

Use isolated temporary directories to exercise state transitions, stale approval, interrupted writes, duplicate completion, and pending drafts. Validate skill metadata and command examples. Verify external-practice drafts without repository activity links. Inspect the current Notion schemas and document IDE connectivity limitations.

## Results

- Installed the skill, focused schema/protocol references, UI metadata, and standard-library session journal.
- Added `.learning-lab.json` with verified database IDs and an intentionally empty builds list. No fictional Build/Goal records or mappings were created.
- Added usage documentation and ignored local state/secret/cache paths.
- All three skill validators passed; installed files matched staging; local documentation links resolved.
- Eighteen combined helper tests passed, including approval invalidation, interrupted create reconciliation, concurrent begin, and external-practice capture without a local directory.
- A real user-approved draft was synced and verified in the current chat; repeat sync was a no-op. VS Code-specific access remains a client verification item in 0007.

## Scope changes

The workspace protects `.agents/` from direct writes. Skill files were prepared and validated under `/private/tmp/learning-lab-skill-stage/`, then installed with an approved scoped filesystem escalation. No user configuration or credentials were changed.
