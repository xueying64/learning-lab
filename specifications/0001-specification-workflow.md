# Specification-first repository workflow

Status: Complete
Created: 2026-12-06

## Request and outcome

Implementation and change tasks in this repository need a written specification describing the intended work before it begins. Checks, reviews, and validation need no specification unless the user requests one. Establish the specification directory and durable agent instructions, and capture the agreed Learning Lab implementation plan.

## Scope

- Create `specifications/` and write this specification before other repository changes.
- Add root `AGENTS.md` instructions for specification-first work, preserving the user's standing principles for conserving credits.
- Add a reusable specification template.
- Record the agreed Learning Lab design as a planned specification for subsequent implementation.

## Intended changes

1. Write this setup specification.
2. Add the repository instructions and specification template.
3. Capture the three-skill architecture, reviewed Notion synchronization, external practice, relationships, and implementation sequence.
4. Review the resulting changes and record the outcome here.

## Acceptance criteria

- Repository instructions require a task specification before implementation, fixes, experiments, or external mutations performed for a repository task. Checks, reviews, and validation are exempt unless the user requests a specification.
- Related follow-up work can update an existing specification, with changes recorded before execution.
- Specifications distinguish planned work from completed work and contain scope, intended changes, acceptance criteria, validation, and results.
- The agreed plan preserves mandatory user review before learning-log synchronization.
- The setup does not implement skills, change Notion, commit, or push.

## Validation plan

Inspect the files and Git diff for consistency, missing requirements, and whitespace errors. No runtime tests are needed for these documentation changes.

## Results

- Created this specification before adding the remaining repository documentation.
- Added root `AGENTS.md` with specification-first instructions, mandatory Learning Lab draft review, and the user's standing credit-conservation principles.
- Added `TEMPLATE.md` and captured the agreed system design in `0002-learning-lab-system.md`, explicitly marked Planned.
- Reviewed the documentation against the agreed requirements. Checked all four Markdown files for trailing whitespace and final newlines; all passed. `git diff --check` reported no errors for tracked changes; the explicit file checks also covered the new untracked files.
- Git status showed only the new `AGENTS.md` and `specifications/` additions. No existing project files were changed, and no Notion updates, commits, or pushes were performed.
- Runtime tests were not applicable. Skill implementation and behavioral validation remain pending under the system design specification.
- Later clarification applied on 2026-12-06: checks, reviews, and validation are exempt unless a specification is requested. Updated AGENTS.md, README, system acceptance criteria, and all three skill entry instructions; removed the unfinished commit-readiness specification. The three skill validators and documentation checks passed after this amendment.

## Scope changes

2026-12-06: The user clarified that checks do not need specifications unless requested. Update AGENTS.md, the README, and skill entry instructions to preserve that exemption; remove the just-created, unfinished 0009 commit-readiness specification. Checks may produce their normal findings or local review bookkeeping without a specification. Implementing fixes identified by a review remains change work and requires a specification. This amendment covers the instruction edits; the continuing commit-readiness check itself needs no specification.
