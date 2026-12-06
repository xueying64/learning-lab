# Notion schema map

Verified 2026-12-06. Fetch live schemas before writes; use `.learning-lab.json` for data source IDs. Database IDs and data source IDs differ.

| Config key | Title | Relevant fields |
| --- | --- | --- |
| learning_goals | Goal | Domain, Status, Success Criteria, Target Date, Builds, Practice, Reading and Courses, Learning Log, Gaps to Address |
| builds | Build | Domains, Status, GitHub, Additional GitHub Links, Outcome, Learning Goals, Learning Log |
| practice | Exercise | Domains, Status, Cadence, Last Practised, Next Practice, Resource Link, Additional Links, Materials, Learning Goals, Learning Log |
| reading | Resource | Type, Domains, Status, URL, Materials, Learning Goals, Learning Log |
| learning_log | Entry | Date, Created, Domains, Activity, Takeaway, Reusable, Knowledge Gap, Gap Status, Learning Goals, Builds, Practice, Reading and Courses, Follow-up Goals, Session ID, Source Links |

Session ID and Source Links are text fields installed under specification 0004; verify them before use. Each log create gets Session ID `session-uuid:operation-id`, allowing separate side-topic entries. Source Links contains actual evidence URLs, never invented commit links for local work.

Use the current tool's encoding. Connected Notion tools may use `__YES__`/`__NO__` for checkboxes, JSON-encoded arrays of page URLs for relations, and expanded dates such as `date:Date:start`, `date:Date:end`, and `date:Date:is_datetime`. These differ from REST API JSON. Reading's URL appears as `userDefined:URL` in query schemas. Fetch before querying; bind SQL parameters rather than interpolating values.

Current Activity values: Build, Practice, Reading, Course, Reflection. Gap Status: Open, Investigating, Resolved. Reusable is a checkbox. Created is read-only. Domains are user-editable options; do not silently add options during sync.

All activity-to-goal and log-to-activity relations are multi-valued and two-way. Follow-up Goals corresponds to Gaps to Address. Update one side only, preserving existing unrelated values. A session need not address every goal linked to a build.

In the actual VS Code Codex session, discover Notion tools and fetch the configured dashboard and Learning Log data source. Record the client and successful reads. Reads do not prove write permission. If the skill is absent from the selector, reload/check discovery per Codex documentation; do not claim IDE access based on this chat.
