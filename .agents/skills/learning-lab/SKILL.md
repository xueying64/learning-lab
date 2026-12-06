---
name: learning-lab
description: Start learning sessions, prepare reviewed learning logs, and sync approved Notion updates from development or external practice such as LeetCode. Use for learning capture and wrap-up; repository audits and recurring-instruction analysis have separate skills.
---

# Learning Lab

Read AGENTS.md and follow its specification rules. Checks and connectivity validation need no specification unless requested; implementation and changes do. Locate the target repository explicitly; pass it as `--root` to this skill's `scripts/session.py`. Read `.learning-lab.json` for the database IDs and directory-to-Build mappings. This skill uses authenticated Notion tools; the helper only manages local review and recovery state.

## Start

1. Verify tools in this client by discovering Notion fetch and reading the configured dashboard and relevant data sources. Another chat's access is not proof of VS Code access. Without tools, prepare locally and report sync pending. Never ask for tokens in chat.
2. Map the working path to its most specific configured build path, fetch the Build, and read its Learning Goals relation. Notion owns these relationships. An empty mapping is valid; identify an actual Build before registering it or proceed as an unlinked reflection/external-practice session. Do not infer relations from names or require a goal directory.
3. Establish the learning intention and available evidence. Run `session.py start --intention ... --spec specifications/NNNN-task.md` and keep the returned UUID. It snapshots HEAD/status, not file contents. At a late start, explicitly state that no earlier checkpoint exists.
4. External practice uses the supplied activity record/link, attempts, reflections, solutions, or results. No local practice folder is needed. Never invent acceptance results or infer independent mastery from generated code.

## Wrap-up

Read [sync protocol](references/sync-protocol.md) and [schema map](references/notion-schema.md).

- Gather relevant available conversation, selected diffs, actual test results, commits, and PRs. Label uncommitted evidence as local and ask for reflection where it cannot be inferred reliably.
- Draft the main learning entry. List side discussions with proposed include/separate/omit dispositions. Separate topics need separate operations; omitted topics must not leak into content or related writes.
- Include every proposed Notion change: content, dates, relations, reusable status, gaps, goal/build changes, and practice updates. Use current Notion property encoding/Markdown documentation.
- Save with `draft`, render with `review`, and show the complete readable proposal and revision hash. Resolve relation IDs to titles for the user without changing the reviewed IDs.
- **Stop for user review. "Wrap up and sync" is not approval of an unseen draft.** After a real response approving that revision, record it with `approve --hash ... --evidence ...`. Changed proposals must be shown and approved again. Never record implementation authorization as log approval.
- Present workflow-review suggestions separately when relevant. Log approval never authorizes new skills or instruction changes.

## Sync

1. `plan` checks approval. Fetch current schemas and targets; reconcile every create remotely before writing. Preserve unrelated user edits.
2. `begin --operation ID` records intent before one remote mutation. A pending operation blocks additional writes; inspect and reconcile it instead of retrying blindly.
3. Apply only the approved operation through available Notion tools. Record a confirmed receipt with `finish`; keep ambiguous results pending.
4. Follow the protocol's `resolve` procedure for interrupted calls. Empty search results alone are not proof that a timed-out write failed.
5. Return verified links and remaining work. Completed sessions produce no new writes. Once any operation begins, the draft is frozen; corrections need a new reviewed session with targeted updates.

Keep credentials and private session state out of Git. This journal is not a standalone synchronization service or a distributed exactly-once guarantee.
