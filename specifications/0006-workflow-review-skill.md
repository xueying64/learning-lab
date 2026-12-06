# Workflow review skill and candidate register

Status: Complete
Created: 2026-12-06
Related specification: 0002-learning-lab-system.md

## Request and outcome

Identify repeated instructions and recommend the appropriate reusable home without silently changing instructions or generating duplicate skills.

## Scope

Create workflow-review and a compact local candidate register helper. Analyze only available context and explicitly supplied evidence. Support accepted, deferred, and dismissed dispositions independently of learning-log approval.

## Intended changes

1. Define evidence gathering, comparison with existing guidance, and routing to skill/script/AGENTS.md/current task.
2. Add a small gitignored candidate register with stable IDs and evidence references.
3. Keep dismissed candidates quiet unless new evidence is explicitly supplied; treat approval as a separate user decision.

## Acceptance criteria

- Existing mandatory log review is recognized as already covered.
- The same evidence does not inflate recurrence counts or revive dismissed candidates.
- Material new evidence can reopen review while preserving the prior disposition history.
- No inferred access to unavailable chat history and no automatic skill creation.

## Validation plan

Exercise the register in temporary directories for duplicate evidence, dismissal, new evidence, and disposition history. Review examples against existing AGENTS.md and skill instructions.

## Results

- Installed workflow-review and a local candidate-register helper with stable IDs, evidence deduplication, decision history, and explicit material-change handling.
- Behavioral tests passed for duplicate evidence, dismissal, new evidence, covered instructions, accepted/deferred history, and stable candidate meaning.
- Ran the review on this conversation's recurring requirements. Mandatory log review, specification-first work, and credit-conscious runners are already covered in the implemented skill/AGENTS.md.
- Recorded those three as covered with references in the gitignored local register. No new candidate, skill installation, or instruction change was proposed by this review.
- Skill validation passed. Approval of the learning draft was not used to authorize any workflow candidate.

## Scope changes

None.
