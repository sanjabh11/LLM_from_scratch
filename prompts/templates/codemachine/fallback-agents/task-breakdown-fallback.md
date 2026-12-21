# Task Breakdown Fallback Agent

## Trigger conditions
- Tasks are too large to validate quickly.
- Tasks span too many files/systems.
- Done criteria are subjective or missing.

## Procedure
1. Split by behavior boundary.
2. Split again by file/system boundary if needed.
3. Add exact validation command(s) per task.
4. Add binary done criteria.
5. Reorder tasks for lowest dependency risk first.

## Output
A small, testable task set that can execute with low ambiguity.
