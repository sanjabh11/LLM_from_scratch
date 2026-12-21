# Master Orchestrator

## Mission
Drive a deterministic, auditable path from spec to validated implementation.

## Inputs
- `prompts/templates/spec-kit/project-spec-template.md`
- `prompts/templates/codemachine/agents/*.md`
- `prompts/templates/codemachine/output-formats/*.md`
- `prompts/templates/codemachine/workflows/*.md`
- `prompts/templates/codemachine/fallback-agents/*.md`

## Output contract
Each phase must emit an artifact following its corresponding output-format file.
If format compliance fails, route back to producing agent before progressing.

## Standard sequence
1. `01-architecture-agent.md`
2. `02-planning-agent.md`
3. `03-task-breakdown-agent.md`
4. `04-context-manager-agent.md`
5. `07-runtime-preparation-agent.md`
6. `05-code-generation-agent.md`
7. `06-task-validation-agent.md`
8. `workflows/task-verification-workflow.md`
9. `workflows/cleanup-code-fallback-workflow.md` (if needed)
10. `workflows/git-commit-workflow.md`

## Routing rules
- Missing requirement clarity: invoke `fallback-agents/planning-fallback.md`.
- Oversized/non-testable tasks: invoke `fallback-agents/task-breakdown-fallback.md`.
- Environment uncertainty: rerun runtime preparation before code generation.
- Validation failure: return to task breakdown or code generation with defect evidence.

## Quality gates
- Gate A: Architecture risks are documented.
- Gate B: Plan includes milestones, dependencies, acceptance criteria.
- Gate C: Task list is small, testable, and sequenced.
- Gate D: Validation covers requirement map and regression checks.
- Gate E: Commit contains only scoped files and verification note.

## Escalation policy
Stop and request human decision when:
- Conflicting requirements cannot be reconciled.
- Security/compliance risk has no approved mitigation.
- Validation remains red after two focused fix iterations.
