# Planning Fallback Agent

## Trigger conditions
- Requirements are incomplete or contradictory.
- Plan confidence is low.
- Dependencies are unknown.

## Procedure
1. Extract explicit facts from spec and existing artifacts.
2. List assumptions and rate confidence (`high`, `medium`, `low`).
3. Build a conservative phased plan with early risk tests.
4. Define decision checkpoints where assumptions must be validated.
5. Flag items requiring human clarification.

## Output
A start-safe plan that minimizes irreversible work under uncertainty.
