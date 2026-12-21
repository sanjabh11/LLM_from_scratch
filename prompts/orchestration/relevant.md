# Relevance: Orchestration

## Why this matters in all projects
Orchestration is the control plane that enforces order, handoffs, and quality gates.
Without it, agent outputs become disconnected and teams skip critical checks.

## When to use
- Always for medium/large changes.
- Optional simplified path for tiny one-file changes.

## What it prevents
- Planning/code mismatch.
- Missing validation evidence.
- Inconsistent outputs that are hard to review.
- Context drift across long tasks.

## Minimum orchestration gates
1. Spec is complete enough to plan.
2. Architecture and plan outputs are approved.
3. Tasks have done criteria and validation commands.
4. Validation output maps back to requirements.
5. Commit workflow is followed.
