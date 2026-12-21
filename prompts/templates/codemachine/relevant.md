# Relevance: Codemachine Template

## Applicability
This template is broadly applicable to backend, frontend, infra, data, and multi-service repos.
It should be your default operating model unless the task is trivial.

## Why it improves outcomes
- Reduces ambiguity with role separation.
- Improves consistency with output contracts.
- Reduces rework through explicit validation.
- Makes large changes easier to coordinate.

## Use modes
- `light`: bugfixes/small refactors.
- `standard`: new features and moderate system changes.
- `enterprise`: multi-team, compliance-sensitive, high-risk changes.

## Adoption rule
If change touches multiple files, modules, or systems, use at least `standard` mode.
