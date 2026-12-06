# Beginner CI learning goal

Status: Complete
Created: 2026-12-06
Related specification: 0002-learning-lab-system.md

## Request and outcome

The user is new to continuous integration and explicitly requested a learning goal whose outcome is being able to add CI tests for this repository.

## Scope

Create a beginner-friendly Notion Learning Goal, relate it to this repository's Build record (reuse one or create it if absent), and register the verified Build ID for the repository root. This is an explicitly requested goal setup, not a session wrap-up; no Learning Log entry is created. CI implementation is future learning work.

## Intended changes

1. Inspect current Goals and Builds schemas and records to avoid duplicates.
2. Create a Planned goal in Software Engineering with a progressive learning path and observable success criteria.
3. Reuse/create the Learning Lab Build with its actual GitHub URL, relate the goal, and map the repository root to that Build.
4. Verify the relation and local configuration, and record the results.

## Acceptance criteria

- The goal starts with no assumed CI knowledge.
- Completion requires explaining triggers/runners/jobs/steps, writing a workflow that runs this repository's existing tests, demonstrating passing and failing runs, and diagnosing a failure.
- The goal and repository Build have a visible two-way relation.
- No deadline, completed learning, or mastery is invented.
- No workflow is implemented, GitHub setting changed, commit made, or code pushed during goal setup.

## Validation plan

Inspect returned Notion properties and the Build's reciprocal goal relation. Validate JSON and the root mapping. No runtime test changes are needed.

## Results

- Queried Goals and Builds; both had no actual records, so no duplicate goal/build was present.
- Created the Planned Software Engineering goal: https://app.notion.com/p/42ef1ae9415281aa8f5ceb7ff87fc0c6.
- The goal records the user's beginner starting point, six learning stages, concrete completion evidence, and no deadline.
- Created Learning Lab tooling Build: https://app.notion.com/p/42ef1ae94152819994d4d963a4300d10, using the real GitHub repository URL and Building status.
- Linked the goal to the Build; fetched the Build to verify its reciprocal Learning Goals relation.
- Registered the actual Build ID for root path `.` in `.learning-lab.json` and updated the README mapping description.
- JSON validation and `git diff --check` passed. No Learning Log entry, workflow implementation, GitHub setting change, commit, or push was performed.

## Scope changes

None.
