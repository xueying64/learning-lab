# Learning Lab

A personal learning workspace connecting development evidence with [Notion Learning Lab](https://app.notion.com/p/42ef1ae9415280be8b31e51c45a644ee).

## Start in Codex

Open this repository in VS Code with Codex. The repository skills live under `.agents/skills/`:

- `$learning-lab` — start a session, draft its learning log, and sync after your review.
- `$repo-review` — review this repository or a branch/PR using project-appropriate practices.
- `$workflow-review` — suggest reusable guidance from repeated instructions.

Example prompts:

```text
$learning-lab start a session on the sync journal's recovery behavior.
$learning-lab wrap up this session; show me the log and side topics for review.
$repo-review review this repository as a personal learning project.
$workflow-review check which repeated instructions are already covered.
```

Implementation and change tasks start with a specification in `specifications/`. Checks, reviews, and validation need no specification unless requested; see [AGENTS.md](AGENTS.md) and the [system design](specifications/0002-learning-lab-system.md).

## Notion connection

The skill needs authenticated Notion tools in the client where it runs. In VS Code, ask Codex to discover its Notion tools and fetch the dashboard and Learning Log data source from `.learning-lab.json`. Configure/authenticate the connection in that client's MCP settings if absent. Never put tokens in this repository or chat. This implementation session verified its own Notion access; a separate VS Code session still needs its own preflight.

Codex discovery and MCP setup: [skills](https://learn.chatgpt.com/docs/build-skills), [MCP](https://learn.chatgpt.com/docs/extend/mcp?surface=cli). If the new skills do not appear, reload Codex and check its skill selector. Installation in `.agents/skills/` makes them repository-scoped, not automatically available in unrelated repositories.

## Relationships and files

Notion holds goals, domains, activity relations, learning logs, reusable knowledge, and gaps. A build may support several goals; a goal may connect to several builds, practice activities, and resources. Inspect the **Relationship Map** and **Needs Activities** tabs in Learning Goals.

`.learning-lab.json` stores data source IDs and local path-to-Build mappings. The repository root (`.`) maps to the Notion **Learning Lab tooling** Build, linked to the beginner CI learning goal. Identify an actual Notion Build before adding another mapping. A mapping has this shape:

```json
{"path": "builds/my-project", "notion_build_id": "<actual Notion Build page UUID>"}
```

Use `"."` for a repository dedicated to one build. Fetch its related goals from Notion rather than duplicating them in JSON. A goal gets a directory only when it needs local files. LeetCode and other external practice use Notion links and session reflections; no local practice folder is required.

## Review and synchronization

Wrap-up presents the main log, optional side discussions, proposed relations, and every related Notion update. You choose what to keep or separate. **No wrap-up writes happen until you approve the shown revision**, even when requesting “wrap up and sync.” Workflow suggestions have a separate approval decision.

Python helpers manage private local state under `.learning-lab/`, which Git ignores. Authenticated Notion tools perform the actual writes; the helpers are not a standalone sync service. Draft edits invalidate approval. Interrupted operations remain pending until their remote result is established, preventing blind duplicate retries. The first version uses concrete existing relation IDs; a new activity can be created in one reviewed batch and linked from a subsequent reviewed log batch.

See the [sync protocol](.agents/skills/learning-lab/references/sync-protocol.md) for commands and limitations. Don't hand-edit journals or treat an approval audit note as proof that the user actually consented.

## Local validation

Requires Git and Python 3.10+ on macOS/Linux; runtime helpers and behavioral tests use only the Python standard library. File locking currently uses `fcntl`, so Windows requires a Unix-like environment or a future portability change.

```bash
python3 -m unittest discover -s tests -v
```

Tests use temporary fixtures and never contact Notion or GitHub. Private drafts, state, and test approval evidence must not be committed. See `reviews/` for the baseline assessment and `specifications/` for implementation results and remaining live validation.
