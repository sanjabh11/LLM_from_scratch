# Git Commit Workflow

## Preconditions
- Required validation checks are green.
- Diff is scoped to intended task work.

## Steps
1. Stage only relevant files.
2. Verify staged diff matches task IDs.
3. Write commit message with `scope: behavior + reason`.
4. Include short verification note in commit body.
5. Confirm clean working tree after commit.

## Commit message guideline
- Subject: imperative, scoped, <= 72 chars when possible.
- Body: what changed, why, how validated.
