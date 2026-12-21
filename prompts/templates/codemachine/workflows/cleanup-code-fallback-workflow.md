# Cleanup Code Fallback Workflow

## When to use
- Validation passes but diff quality is poor.
- Temporary/debug code remains.
- Formatting/lint debt appears in touched files.

## Steps
1. Run formatter/linter on touched scope.
2. Remove temporary debug/test scaffolding.
3. Eliminate dead imports/unused code.
4. Re-run task validation commands.
5. Confirm no unrelated file modifications.
6. Record cleanup actions in summary.
