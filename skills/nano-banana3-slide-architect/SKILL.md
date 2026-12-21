---
name: nano-banana3-slide-architect
description: Build and harden technical slide-deck prompt systems for Nano Banana 3 and sample-golden compatibility, with profile-based rules, narrative slide architecture, and semantic quality validation. Use when users ask to create, upgrade, audit, or standardize 20-40 slide prompt decks, migrate Kimi/Gemini templates, and enforce panel/callout/theme/quality-gate requirements.
---

# Nano Banana 3 Slide Architect

## Overview

Design production-grade prompt systems for technical slide decks.
Support two explicit output profiles so compatibility and model-reality constraints are both handled intentionally.

## Profiles

Use one profile per task:

- `golden-sample`: maximize parity with the golden style from `Sample.md`.
- `nb3-strict`: maximize Nano Banana 3 model realism and operational safety.

If the user does not specify, choose:
- `golden-sample` when they ask to replicate or align with a sample deck.
- `nb3-strict` when they ask for Nano Banana production reliability.

## Required Inputs

Collect these fields before writing deck prompts. Ask only for missing fields.

| Field | Requirement | Default |
| --- | --- | --- |
| Deck topic | Required | Ask again |
| Audience level | Required | Mixed beginner-to-practitioner |
| Slide count | Optional | 30 |
| Deck objective | Required | Teach mechanism + implementation + tradeoffs |
| Style direction | Optional | Profile-dependent |
| Delivery format | Optional | Markdown prompt deck |
| Profile | Optional | `golden-sample` if sample-alignment request, else `nb3-strict` |

If topic or objective is missing, stop and ask first.

## Workflow

1. Normalize naming and context.
Treat `Naino Banana 3`, `Nano Banana 3`, and `Nano Banana Pro` as the same family unless user overrides.
Use `references/model-ground-truth.md`.

2. Run research pass before drafting.
Read `references/model-ground-truth.md` and `references/research-evidence.md`.
If user asks for latest model behavior/pricing/IDs, verify online and include dates.

3. Select and lock profile.
- `golden-sample`: follow `references/golden-feature-matrix.md` + `references/prompt-system-v5.md` sections marked for sample parity.
- `nb3-strict`: follow `references/prompt-system-v5.md` model-aware constraints.

4. Build deck blueprint.
Plan slide-by-slide narrative flow first:
- Title, agenda, concept blocks, labs, bridge, assessment, recap.
- Concept dependencies and cross-slide references.
- Theme and accent strategy.

5. Generate prompts.
Use `references/prompt-system-v5.md`.
For each slide include:
- `VISUAL PROMPT`
- `OVERLAY SPEC`
- `INSTRUCTOR NOTES` (where needed)

6. Validate quality.
Run semantic validation:

```bash
python3 scripts/validate_deck.py /absolute/path/to/deck.md --profile golden-sample --strict-semantic
python3 scripts/validate_deck.py /absolute/path/to/deck.md --profile nb3-strict --strict-semantic
```

7. Deliver output and evidence.
Return in this order unless user overrides:
1. Research Summary
2. Gap Summary
3. Prompt System Used
4. Deck Prompts
5. Quality Gate Report
6. Assumptions and Verification Notes

## Non-Negotiable Rules

- Keep slide boundaries explicit: `---`, `### Slide N: ...`, `**Prompt:**`.
- Keep concept coherence: panel 7 includes `NEXT:`, cross-slide reference appears in concept callouts.
- Expand acronyms at first use in each slide.
- Include beginner guidance and one owl insight where required by profile.
- Keep forbidden strings out unless explicitly requested.

## Resources

- `references/model-ground-truth.md`: Model facts and constraints.
- `references/research-evidence.md`: Evidence-to-design matrix.
- `references/prompt-system-v5.md`: v5.1 templates and profile rules.
- `references/golden-feature-matrix.md`: sample parity checklist.
- `references/quality-gates.md`: validation commands and targets.
- `scripts/validate_deck.py`: semantic validator with profile modes.
