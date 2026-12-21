# Golden Feature Matrix (Sample.md Coverage)

Reference golden file:
`/Users/sanjayb/Documents/New project/course_outputs/llm-beginners-foundations/PPT prompts/Sample.md`

## Required Sections

| Feature | Required Pattern | Why |
| --- | --- | --- |
| Header block | `# 📅 CHAPTER...`, subtitle lines | Standardized deck identity |
| Critical instructions block | `CRITICAL INSTRUCTIONS FOR KIMI` | Hard constraints at top |
| Abbreviation reference | `ABBREVIATION REFERENCE FOR BEGINNERS` + table | Beginner accessibility |
| Master theme block | `MASTER THEME` + materials/background/font/metaphor/colors | Visual consistency |
| Slide wrappers | `---`, `### Slide N:`, `**Prompt:**` | Parser stability |
| End quality gate | `# 📊 QUALITY GATE` + table with counts | Verifiable completeness |

## Per-Slide Rules

| Slide Type | Must Include |
| --- | --- |
| Concept | Feynman prose x2, VISUAL STORY, ~50% THOUGHT EXPERIMENT, 7 panels, `- Visual:` lines, CALLOUTS (15), BEGINNER'S CORNER, owl insight, panel 7 `NEXT:` |
| Title | 8K title prompt, style line, visual elements directive, TAGLINE, CALLOUTS (12), BEGINNER'S CORNER, owl insight |
| Agenda | two-column flow, `🔬` before lab items, CALLOUTS (12), owl insight |
| Lab | code focus, TASKS checkboxes, LEFT/RIGHT split, EXPECTED OUTPUT, OBJECTIVE, hands-on anchor metadata, CALLOUTS (12), BEGINNER'S CORNER, owl insight |
| Code bridge | LEFT/RIGHT split, hands-on anchor metadata, CALLOUTS (12), BEGINNER'S CORNER, owl insight |
| MCQ | neutral options, anti-highlight rule, ANSWER KEY in instructor section, BEGINNER'S CORNER, owl insight |
| Recap | key concepts list; final recap adds SKILLS GAINED + NEXT STEPS |

## Forbidden Patterns

- `OWL BOX`
- `Defense:` / `DRDO:` (unless explicitly requested)
- Empty placeholders where dense content is required
- MCQ with visibly marked correct option

## Validation Strategy

1. Structural regex checks.
2. Per-slide semantic checks (required and forbidden blocks).
3. Panel-density checks for concept slides.
4. Narrative continuity checks (`NEXT` and cross-references).
5. End quality-gate count consistency checks.
