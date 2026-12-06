---
name: workflow-review
description: Identify repeated user instructions and suggest whether they belong in a new skill, an existing skill, AGENTS.md, or a script. Use during session wrap-up or an explicit workflow review; keep suggestions separate from learning-log approval and remember dismissed candidates.
---

# Workflow review

Read AGENTS.md. Workflow checks and reviews, including their local candidate bookkeeping, need no specification unless requested. Approved instruction or skill changes require a specification before implementation. Work with available conversation context, explicitly supplied history, and the local candidate register. Never assume access to all chats. Do not continuously monitor during development.

## Identify and route

1. Extract repeated instructions and corrections with concrete examples and context. Repetition suggests a candidate; a single explicit request to preserve a workflow also matters. Do not manufacture counts by restating the same instruction.
2. Read existing AGENTS.md, relevant skill descriptions/bodies, and candidate dispositions. If the requirement is already covered, report it as covered rather than suggesting a duplicate. For this repo, specification-first work and credit conservation are in AGENTS.md; draft review and side-topic selection are in learning-lab.
3. Recommend the smallest appropriate home:
   - A reusable multi-step procedure -> new skill, if no suitable existing skill exists.
   - A refinement of an existing workflow -> update that skill.
   - A standing repository convention -> AGENTS.md.
   - A deterministic recurring operation -> script, with a skill only if orchestration adds value.
   - A one-off preference -> current task context.
4. Show the candidate, supporting examples, proposed destination, concrete benefit, and proposed scope. Avoid extrapolating a temporary preference into a universal rule.

## Candidate register

Use `scripts/candidates.py --root TARGET ...`. Its JSON register lives at `.learning-lab/workflow-candidates.json`, outside Git. Save concise instruction summaries and evidence references, not raw chat transcripts. Choose a stable semantic candidate ID.

```bash
python3 .agents/skills/workflow-review/scripts/candidates.py observe --id experiment-runner --summary 'Resumable experiment execution' --destination skill --evidence 'session UUID/message reference: bounded retries and checkpoints'
python3 .agents/skills/workflow-review/scripts/candidates.py list
```

Duplicate evidence does not increase the count or resurface a dismissal. If new evidence is merely a new reference to the same request, do not submit it as a new occurrence. Substantive new context may set `--material-change`; explain it in the evidence. The helper preserves the earlier disposition/history and marks a dismissed/deferred candidate for reconsideration only when this flag accompanies new evidence. Accepted candidates remain accepted; propose a distinct follow-up for genuinely new requirements.

After the user's decision, record it with `decide --id ID --status accepted|deferred|dismissed --reason 'actual user decision/reference'`. For already-covered instructions use `--status covered` with the existing file reference. This records a decision; it does not create or modify a skill.

## Approval and implementation

Present workflow suggestions separately from the learning log. Approval of a log is never approval to install a skill, change AGENTS.md, or alter this register's disposition. Do not record accepted/dismissed/deferred without the user's decision; marking an instruction covered is an evidence-based finding.

For an approved skill change, invoke the available skill-creator guidance and prepare a concrete specification before implementation. If it is unavailable, state that limitation rather than pretending to use it. Validate resulting skills and scripts proportionately. Do not add compatibility layers, schedules, or automatic publishing unless requested.
