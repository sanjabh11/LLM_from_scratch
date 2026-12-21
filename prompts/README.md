# Multi-Agent Prompt System

A reusable prompt operating model for software delivery.

## What this gives you
- A single spec entrypoint.
- Specialized agents with clear responsibilities.
- Consistent output contracts for every phase.
- Fallback paths when tasks are ambiguous or blocked.
- Delivery workflows for verification, cleanup, and commit hygiene.

## Folder map
- `orchestration/`: orchestrator logic and run sequence.
- `templates/codemachine/agents/`: phase-specific agent instructions.
- `templates/codemachine/fallback-agents/`: recovery playbooks.
- `templates/codemachine/output-formats/`: standardized output contracts.
- `templates/codemachine/workflows/`: execution/verification/commit routines.
- `templates/spec-kit/`: single source of truth spec template.

## Fast start
1. Fill `prompts/templates/spec-kit/project-spec-template.md`.
2. Run using `prompts/orchestration/master-orchestrator.md`.
3. Require each phase output to match output format files.
4. Apply fallback agents when confidence drops.
5. Run verification + cleanup + commit workflow.

## Scale modes
- `light`: small change, reduced planning depth, still validate.
- `standard`: default mode for most features.
- `enterprise`: stricter controls, risk logs, extended validation evidence.

## Non-goals
- Replacing project architecture decisions.
- Replacing test suites or CI pipelines.
- Forcing one language or framework.
