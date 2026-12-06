# Repository working instructions

## Specification-first work

Implementation and change tasks must be covered by a specification in `specifications/` describing the intended work before it begins. This applies to implementation, fixes, experiments, and related changes to Notion or GitHub. Checks, reviews, and validation do not need a specification unless the user explicitly requests one, including their normal findings and local review bookkeeping. Implementing fixes found during a check is a separate change task.

- First read applicable instructions and relevant existing specifications to establish the task context. For work requiring a specification, create one or update the relevant existing one before implementation. Do not create or update a specification solely to perform a check unless requested.
- Use `specifications/TEMPLATE.md`. Name new task specifications `NNNN-short-description.md`, using the next available number.
- State the request, scope, intended changes, acceptance criteria, and validation plan. Link a broader design specification when applicable, but make the current task's scope explicit.
- When a specification is required, identify it in the opening progress update or as soon as it has been created.
- Keep specifications proportional to the task. One specification can cover its related edits, checks, and follow-ups; a separate file is not needed for every command.
- Update the specification before executing a material scope change. Preserve enough history to explain the change.
- Record actual validation, outcomes, and unfinished work. Mark complete only when the stated acceptance criteria are met.
- A specification describes work; it does not itself grant permission for unrelated actions. Follow the user's authorized scope without introducing a separate specification-approval gate unless requested.
- Learning Lab wrap-ups require user review of the log draft, side topics, proposed relations, and related Notion changes before syncing. A request to "wrap up and sync" still pauses for this review. Approval of a learning log does not approve workflow or skill changes.

The agreed system design and current implementation status are in `specifications/0002-learning-lab-system.md`. Read its results and the phase specifications to distinguish implemented behavior from remaining client verification.

## Standing working principles

### Conserve credits during long-running work

Use model reasoning where it adds value: preparation, diagnosis, decisions, and result review. Let scripts manage repetitive execution and waiting.

- For long experiments, training, batch processing, or similar jobs, establish the scope and completion criteria, validate a representative run, then use a resumable background runner with logs, checkpoints, explicit status, and bounded retries. Reuse completed work.
- Verify the job can continue independently of the agent turn. Save the process/job identifier, output locations, and commands for checking, stopping, and resuming it. Once safely launched, finish the turn and clearly state that results are still pending. Review when the user returns or an already-authorized completion mechanism triggers.
- Avoid repeated model-driven polling, short sleep/check loops, and automatic goal continuations whose only purpose is to wait or inspect unchanged progress. Put necessary monitoring in a lightweight script; prefer completion/failure events or meaningful milestones.
- Interpret requests to keep experiments running or avoid idle time as a requirement for reliable job execution, not continuous model activity. Create an automatically continuing goal only when explicitly requested; even then, avoid model polling as the monitoring mechanism.
- Prefer an available cheaper model for routine monitoring or clerical work when model choice is authorized and supported. Reserve expensive/high-reasoning models for difficult analysis. Never claim to have switched models without actually doing so.
- Keep status summaries concise and durable so later review does not require repeatedly processing a huge conversation. Validate results before making a consolidated report update.
- Retry clearly transient failures at most twice by default; preserve diagnostics for substantive failures. Do not silently change experiment design or expand scope to keep a run moving.

These defaults apply unless the user explicitly requests a different workflow. They do not authorize lowering result quality or reporting an unfinished job as complete.
