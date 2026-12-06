# Draft review and sync

Use Python 3.10+ on macOS/Linux. From the target repository, run the installed helper (or provide `--root /absolute/repository` before the subcommand):

```bash
python3 .agents/skills/learning-lab/scripts/session.py start --intention 'Understand transaction isolation' --spec specifications/NNNN-task.md
python3 .agents/skills/learning-lab/scripts/session.py draft SESSION --file .learning-lab/proposal.json
python3 .agents/skills/learning-lab/scripts/session.py review SESSION
```

Replace SESSION with the returned UUID. `--spec` must reference an existing file inside the target repository's specifications directory.

## Proposal format

```json
{
  "summary": "What the session will capture",
  "side_topics": [{"topic": "Git setup", "disposition": "omit", "reason": "Outside the learning intention"}],
  "operations": [{
    "id": "main-log",
    "kind": "create",
    "database": "learning_log",
    "properties": {"Entry": "Transaction isolation", "Activity": "Reflection", "Takeaway": "User-reviewed insight"},
    "content": "## What I learned\n\nThe actual explanation reviewed by the user."
  }]
}
```

This is a format illustration, not a real record. Replace examples with actual evidence/reflection; include dates and existing relation IDs when known. The helper inserts the log Session ID before review/hash creation. No hidden operations may be added after review.

Updates require `target` (Notion page UUID/URL) and exact `properties` patch and/or approved `content`. The agent chooses the smallest non-destructive content edit, preserving unrelated text. Conflicting user edits need a revised review, not an overwrite.

Non-log creates require `reconcile`, e.g. `{ "property": "Resource Link", "value": "https://leetcode.com/problems/example/" }`. The identity must appear in the approved properties. Search it and check for ambiguity before creating. Matching identity with different content is not permission to adopt/overwrite an existing record; propose an update instead.

Order operations explicitly. This version supports concrete existing relation IDs, not references to records that have not been created yet. When creating a new activity and linking a log to it, first review/sync the activity creation, then review a new log proposal with its actual ID. Do not insert newly obtained IDs into an already-approved draft.

## Approval

`review` renders all operations, side topics, and the revision hash. Present it with friendly fetched labels for relation IDs, then wait for a response approving the draft.

```bash
python3 .agents/skills/learning-lab/scripts/session.py approve SESSION --hash HASH --evidence 'Actual user approval plus message reference'
python3 .agents/skills/learning-lab/scripts/session.py plan SESSION
```

Approval evidence is an audit note, not authentication. Only record an actual approval; local JSON cannot prove human consent. Draft changes invalidate approval. Once any operation begins, the draft remains frozen even after a confirmed pre-write failure; corrections use a new reviewed session.

## Writes and recovery

1. Fetch current schemas/targets. Query exact Session ID for log creates. Check the natural identity for other creates, with complete results/pagination where available. If identity is ambiguous or reliable lookup is unavailable, stop.
2. `begin SESSION --operation ID` saves intent before the tool call. Only the next unfinished operation can begin. Any pending operation blocks more writes. Use one worker/journal per session.
3. Make one approved Notion mutation, or reconcile an existing exact result. Inspect tool errors/warnings. On confirmed success, record `finish SESSION --operation ID --url NOTION_URL --evidence 'verified result reference'`. Uncertain results stay pending.
4. Recover by inspecting `status` and fetching/querying Notion. Use `resolve ... --outcome applied --url ... --evidence ...` for a confirmed exact match. Use `--outcome not-applied` only for a known failure before any write. An empty query or a timeout alone cannot establish non-application; leave ambiguous operations pending and report them.
5. When all receipts are saved, status is synced and `plan` has no pending work. Return real record links. Never clear receipts to repeat writes.

This prevents blind retries; it cannot provide a server-enforced distributed transaction. Secondary records have natural identities rather than dedicated sync fields, so ambiguous recovery requires inspection.

## External practice

Use the supplied platform URL, assistance level, attempts, explanations, and evidence. One queue item can have many dated log entries. Propose actual Last Practised/Next Practice dates explicitly; do not invent schedules or mastery. Missing local files are normal.
