# Learning Lab system

Status: In progress — implementation delivered; VS Code client verification remains
Created: 2026-12-06

## Request and outcome

Create a systematic Codex workflow connecting development in VS Code and GitHub with the user's Notion Learning Lab. Support reviewed learning capture, repository reviews, and suggestions for reusable workflows. All implementation tasks must first have a specification in this directory.

## Existing foundation

The following records the starting state before implementation. Current outcomes are recorded under Results.

- GitHub repository: https://github.com/xueying64/learning-lab
- Notion Learning Lab: https://app.notion.com/p/42ef1ae9415280be8b31e51c45a644ee
- Notion already contains Learning Goals, Builds, Practice Queue, Reading and Courses, and Learning Log databases with two-way relations.
- Knowledge Base displays log entries marked Reusable. Open Knowledge Gaps displays unresolved gaps from the log.
- Notion access is available in the current chat; access from the intended VS Code session still needs verification.
- The three custom skills, local mappings, sync checkpoints, and additional relationship views are not implemented.

## Scope and architecture

### Locations and relationships

- Notion owns goal status, domains, goal/activity relationships, learning logs, reusable knowledge, and gaps.
- GitHub and local files hold code, experiments, tests, scripts, and development evidence.
- Builds can live in subdirectories or separate repositories. A goal gets a directory only when it has local work to store.
- External practice, including LeetCode, stays on its platform. Track its links, cadence, next practice date, goals, and session history in Notion without requiring a practice directory.
- A small `.learning-lab.json` maps local build paths to stable Notion Build page IDs. Resolve the related goals from Notion rather than maintaining a second authoritative goal/build relationship list locally.
- Relations are many-to-many: a build can apply several goals and a goal can connect to several builds, exercises, and resources.

### Skill: learning-lab

Implement under `.agents/skills/learning-lab/`, with focused references and helpers where justified.

- Start: identify the activity and goals, establish a learning intention, and save a session checkpoint.
- Wrap-up: use available conversation context, relevant code changes, test results, and available commit or PR evidence to draft a learning entry. Ask for the user's reflection where understanding cannot be inferred.
- Separate main-topic learning from optional side discussions. Suggest including, omitting, or making separate entries for side topics.
- Present proposed relations, practice changes, reusable insights, knowledge gaps, and goal updates for review with the draft.
- Sync only the approved revision. Even an explicit request to "wrap up and sync" must stop for review first. If the proposed content changes, obtain review of the changed proposal before syncing it.
- Do not infer mastery from passing tests, generated code, or a merged PR alone.
- Support practice wrap-up using user-supplied attempts, reflections, solutions, or results when platform evidence is unavailable.
- Return links to records actually changed and distinguish pending or failed updates from completed updates.

### Recoverable synchronization

- Add Session ID and Source Links properties to Learning Log as part of the scoped sync implementation.
- Use a stable session identifier, revision information, and a gitignored local checkpoint to track the draft, approved content, and completed writes.
- Check for an existing session before creating a log entry; persist identifiers for related writes so a resumed sync does not duplicate exercises or other records.
- Keep prepared updates pending if Notion is unavailable. Preserve user edits and fetch current records before applying targeted updates.
- Do not treat a local checkpoint as evidence of approval unless approval was actually given for that revision.

### Skill: repo-review

Implement under `.agents/skills/repo-review/`.

- Support a baseline repository review and a scoped branch/PR review.
- Review organization and setup, maintainability, meaningful tests, dependencies, Git/GitHub practices, Actions definitions and available run results, and relevant security settings.
- Calibrate recommendations to the repository's purpose, stack, and maturity. Consult current primary guidance when recommendations depend on changing platform behavior.
- Report priority, specific evidence, practical impact, recommended change, and validation for each finding.
- Distinguish defects from optional improvements and inaccessible settings from confirmed missing controls.
- A review produces findings. Implement fixes when requested within the authorized scope and validate the changes.
- Offer learning takeaways through the Learning Lab draft review; do not automatically publish findings as learning entries.

### Skill: workflow-review

Implement under `.agents/skills/workflow-review/`.

- Run at wrap-up or on request, rather than repeatedly during development.
- Inspect available conversation context and a concise local candidate register; do not assume access to all historical chats.
- Identify recurring instructions with supporting examples and a clear benefit from preserving them.
- Check existing skills and instructions before proposing new ones. Route suggestions to a new skill, an existing-skill update, AGENTS.md, a script, or current-task context as appropriate.
- Track accepted, deferred, and dismissed suggestions. Do not resurface dismissed suggestions without meaningful new evidence.
- Present workflow suggestions separately from learning-log approval.
- Use the existing skill-creator for approved skill creation or revision. Keep the workflow-review skill focused on detection and recommendations.

### Inspectable relationships

- Preserve the existing two-way Notion relations.
- Add a Relationship Map table view showing goals, domains, builds, practice, and reading/courses.
- Add a Needs Activities view for goals with no linked builds, practice, or reading/courses.
- Keep repository-to-build mapping readable in VS Code.

## Intended implementation sequence

For each phase, create a focused specification referencing this design before doing its work.

1. Verify authenticated Notion access in the intended Codex VS Code environment and inspect the current database schemas.
2. Implement learning-lab, project mapping, draft review, and recoverable approved-only sync.
3. Add the Notion relationship views.
4. Implement repo-review and run a proportionate baseline review on this repository.
5. Implement workflow-review and its separate wrap-up suggestions.
6. Validate through a real learning session and refine based on observed behavior.

## Acceptance criteria

- The skills are discoverable in Codex, with no Claude compatibility layer required.
- A session can produce a reviewed log linked to the correct goals and activities, including external practice.
- Optional side discussions can be omitted or separated by the user before any associated Notion writes.
- Retry and interrupted-sync recovery do not duplicate the session's records.
- Goal/build relationships are inspectable in Notion and local mappings identify builds without duplicating those relationships.
- Repository findings are evidence-based and appropriately scoped.
- Workflow suggestions require their own user decision before instruction or skill changes.
- Each implementation task has a specification written before its work and updated with actual validation and results. Standalone checks, reviews, and validation are exempt unless the user requests a specification.

## Validation plan

- Validate skill format and referenced resources using the available skill-creator guidance.
- Test a real session with user edits to the draft and exclusion or separation of a side topic.
- Verify the resulting Notion relations and approved content, and repeat sync to check duplicate prevention.
- Exercise interrupted-sync recovery with a controlled failure or isolated fixture.
- Check external-practice capture without relying on a local exercise directory.
- Review the repository with repo-review, distinguishing observed findings from unavailable evidence.
- Check that workflow-review recognizes an existing instruction and does not suggest a duplicate skill or repeat a dismissed candidate without new evidence.
- Use meaningful validation proportional to each phase; avoid repetitive model-driven monitoring.

## Results

- Implemented learning-lab, repo-review, and workflow-review under `.agents/skills/`; see phase specifications 0003–0007.
- Added local mapping, reviewed session journal, candidate register helper, usage documentation, and 18 passing behavior tests.
- Added Notion Session ID / Source Links properties and Relationship Map / Needs Activities views.
- Completed a baseline repository review in `reviews/2026-12-06-repository-baseline.md`.
- User approved the first real learning draft. It was saved as Notion page `42ef1ae9-4152-817f-a943-ef5af99c75c4`, matched the reviewed content, and a second sync returned no operations with one remote entry for the Session ID.
- User review and side-topic omission were exercised live. Draft edits and interrupted recovery were exercised with isolated fixtures. No live goal/build relationships were invented for this reflection entry.
- Remaining: skill discovery and authenticated Notion preflight in the intended VS Code session, followed by use on a real mapped build or external practice record when one is selected. This chat's access is not proof of another client's access.
- No commits, pushes, GitHub settings changes, or new CI workflows were performed.

## Scope changes

None since this specification was written. It incorporates the user's agreed corrections: mandatory wrap-up review, optional side topics, Codex-only skills, external practice, explicit inspectable relations, and specification-first repository work.
