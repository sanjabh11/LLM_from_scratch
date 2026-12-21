# Batch A (Deck 01-06) - Brutally Honest Adverse Analysis + Fixes

## Scope Reviewed

- `/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/01_deck_01_hours_01_02_slide_by_slide.md`
- `/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/02_deck_02_hours_03_04_slide_by_slide.md`
- `/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/03_deck_03_hours_05_06_slide_by_slide.md`
- `/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/04_deck_04_hours_07_08_slide_by_slide.md`
- `/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/05_deck_05_hours_09_10_slide_by_slide.md`
- `/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/06_deck_06_hours_11_12_slide_by_slide.md`
- `/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/Animation_codes/Deck01_Hours01_02_FoundationsToAttentionAnimation.py`
- `/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/Animation_codes/Deck02_Hours03_04_TransformerCoreAnimation.py`
- `/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/Animation_codes/Deck03_Hours05_06_DebugSamplingAnimation.py`
- `/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/Animation_codes/Deck04_Hours07_08_PretrainingPipelineAnimation.py`
- `/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/Animation_codes/Deck05_Hours09_10_PostTrainingDataAnimation.py`
- `/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/Animation_codes/Deck06_Hours11_12_QualityDebugAnimation.py`

## Findings (Adverse)

### P1 - Hands-on plan was under-specified for delivery execution

Impact:
- Original requirement included guided hands-on details; deck files had slide ideas but not full operator-grade runbooks.
- Instructor could not run sessions consistently without additional prep.

Where observed:
- All deck prompt files listed above, especially Deck 02-06.

Fix applied:
- Added dedicated runbook file with step-by-step lab operations, minute blocks, checkpoints, expected outputs, and fallback paths.

### P1 - Prompt depth was good for structure but not enough for deterministic lab delivery

Impact:
- Slide-level prompts were clear, but not tied to exact lab execution sequence in the same artifact.
- Risk of presentation/lab drift across instructors.

Where observed:
- All deck prompt files listed above.

Fix applied:
- Appended a mandatory "Detailed Hands-On Plan" section in each deck file, mapped to the runbook.

### P2 - Animation scripts had implicit dependency on `np` from wildcard import

Impact:
- Usually works under Manim import patterns, but brittle and less explicit.

Where observed:
- `/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/Animation_codes/Deck02_Hours03_04_TransformerCoreAnimation.py`
- `/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/Animation_codes/Deck04_Hours07_08_PretrainingPipelineAnimation.py`

Fix applied:
- Added explicit `import numpy as np` to these scripts.

### P2 - Animation deliverables lacked direct Colab render instructions per script

Impact:
- Slower handoff to execution when moving from prompt to render.

Where observed:
- Animation scripts Deck 02-06.

Fix applied:
- Added standardized Colab render command block to runbook with class names mapped by script.

## What Was Preserved (Intentionally)

- 30-slide hard cap and 15+15 split per deck.
- 3B1B-inspired visual language and low-text design.
- Debug-centric framing in Deck 03 and Deck 06.

## Residual Risks

1. Some slides are still concise by design; if you want fully copy-paste slide bodies per slide (long-form), we should generate Deck v3 files.
2. Animation timing is approximate; exact 30-second runtime should be validated by rendering each script once and tuning run_time/waits.
