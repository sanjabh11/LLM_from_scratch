# NB3-GEM v5.1 Prompt System

## Design Goal

Generate 30-slide technical decks with strong narrative continuity and deterministic quality controls.
Support two explicit profiles:

- `golden-sample`: sample-faithful style and structure.
- `nb3-strict`: model-aware constraints for Nano Banana 3 production.

## Profile Rules

### `golden-sample`

- Include top preamble blocks:
  - Chapter header
  - Critical instructions block
  - Abbreviation reference table
  - Master theme block
- Keep sample-style tokens:
  - `📖 BEGINNER'S CORNER`
  - `🦉 Bottom-right (25%), holographic owl icon:`
- Allow explicit 8K phrasing for compatibility.

### `nb3-strict`

- Keep model-facing resolution at native-max (4K-class) and add optional external upscale note.
- Keep long text/code in overlay, not in-image.
- Keep positive constraint language over negative suppression language.

## Global Output Wrapper

```text
---
### Slide N: [Descriptive Title]
**Prompt:**
VISUAL PROMPT:
[Model-facing visual instructions]

OVERLAY SPEC:
[Deterministic text/tables/code]

INSTRUCTOR NOTES:
[Optional instructor-only details]
```

## Golden-Compatible Preamble Template

```text
# 📅 CHAPTER N: [TOPIC]
## 7-Panel Isometric Diagrams | [Format]
## Slides 1-30 | [Subtitle]

> ⚠️ CRITICAL INSTRUCTIONS FOR [GENERATOR]:
> 1. Generate all 30 slides.
> 2. Keep required visual/pedagogy blocks.
> 3. Keep abbreviation expansion at first use.

---

# 📝 ABBREVIATION REFERENCE FOR BEGINNERS

| Abbreviation | Full Form |
| --- | --- |
| LLM | Large Language Model |
| GPT | Generative Pre-trained Transformer |
| ... | ... |

---

# 🎨 CHAPTER N MASTER THEME: "[Theme Name]"

> Materials: ...
> Background: ...
> Font: ...
> Metaphor: ...
> Colors: Accent1, Accent2, Accent3
```

## Per-Slide-Type Element Matrix

| Element | Concept | Title | Agenda | Lab | Code Bridge | MCQ | Hour Recap | Final Recap | Troubleshooting |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Feynman prose x2 | Required | Forbidden | Forbidden | Forbidden | Forbidden | Forbidden | Forbidden | Forbidden | Optional |
| VISUAL STORY | Required | Forbidden | Forbidden | Forbidden | Forbidden | Forbidden | Forbidden | Forbidden | Required |
| THOUGHT EXPERIMENT | About 50% | Forbidden | Forbidden | Forbidden | Forbidden | Forbidden | Forbidden | Forbidden | Optional |
| 7 panels + `- Visual:` lines | Required | Forbidden | Forbidden | Forbidden | Forbidden | Forbidden | Forbidden | Forbidden | Required |
| CALLOUTS (15) | Required | Forbidden | Forbidden | Forbidden | Forbidden | Forbidden | Forbidden | Forbidden | Forbidden |
| CALLOUTS (12) | Forbidden | Required | Required | Required | Required | Forbidden | Forbidden | Forbidden | Optional |
| BEGINNER block | Required | Required | Forbidden | Required | Required | Required | Required | Required | Required |
| Owl line | Required | Required | Required | Required | Required | Required | Required | Required | Required |
| LEFT/RIGHT split | Forbidden | Forbidden | Forbidden | Required | Required | Forbidden | Forbidden | Forbidden | Forbidden |
| OBJECTIVE | Forbidden | Forbidden | Forbidden | Required | Optional | Forbidden | Forbidden | Forbidden | Forbidden |
| ANSWER KEY | Forbidden | Forbidden | Forbidden | Forbidden | Forbidden | Required | Forbidden | Forbidden | Forbidden |

## Concept Slide Template (Detailed)

```text
---
### Slide N: [Topic]
**Prompt:**
VISUAL PROMPT:
Generate [8K or native-max per profile] 7-panel isometric technical visual for "[topic]".
[STYLE: background/accent/font - DO NOT DISPLAY]

OVERLAY SPEC:
[Feynman paragraph 1: 3-5 sentence analogy, bare prose]

[Feynman paragraph 2: 3-5 sentence first-principles prose with numbers]

VISUAL STORY:
🎯 THE PROBLEM: ...
💡 THE ANALOGY: ...
🔧 THE SOLUTION: ...
✅ THE RESULT: ...

[Optional] 🤔 THOUGHT EXPERIMENT: "..."

PANEL 1 ([name]): [>=8 substantive lines]
- Visual: [specific visual description]

PANEL 2 ([name]): [>=8 substantive lines]
- Visual: ...

PANEL 3 ([name]): [>=8 substantive lines]
- Visual: ...

PANEL 4 ([name]): [>=8 substantive lines]
- Visual: ...

PANEL 5 ([name]): [>=8 substantive lines]
- Visual: ...

PANEL 6 ([name]): [>=8 substantive lines]
- Visual: ...

PANEL 7 ([name]): [>=8 substantive lines]
NEXT: [next topic] ->
- Visual: ...

📖 BEGINNER'S CORNER:
• What this means: ...
• Why it matters: ...
• Common mistake: ...

CALLOUTS (15):
1. Core definition
2. Why this exists
3. When to use
4. When not to use
5. Common mistake
6. Compute/memory impact with numbers
7. sklearn API or N/A
8. PyTorch API reference
9. Consumer example
10. Industry example
11. Alternative comparison
12. Pro tip
13. Paper citation: Author et al. Year: "Title"
14. Debug symptom -> fix
15. Related concept: See Slide X

🦉 Bottom-right (25%), holographic owl icon:
"[One memorable line]"
```

## Agenda Rule

- Agenda must include `🔬` markers on lab items.

## Lab Rule

Lab slides must include:
- `OBJECTIVE:`
- TASKS checkboxes
- LEFT (60%) / RIGHT (40%)
- EXPECTED OUTPUT
- Hands-on anchor metadata block

## Forbidden Labels and Leaks

- `OWL BOX`
- `Defense:` / `DRDO:` unless explicitly requested
- Feynman label leakage in output text:
  - `Coffee-Shop Intuition`
  - `First-Principles Blueprint`

## Final Quality Gate Footer Template

```text
# 📊 QUALITY GATE

| Requirement | Target | Status |
| --- | --- | --- |
| Total Slides | 30 | ... |
| 7-Panel Diagrams | >=15 | ... |
| VISUAL STORY | >=12 | ... |
| THOUGHT EXPERIMENT | >=6 | ... |
| BEGINNER'S CORNER | >=24 | ... |
| Owl lines | >=28 | ... |
| CALLOUTS (15) | >=12 | ... |
| CALLOUTS (12) | >=4 | ... |
| ANSWER KEY | >=1 | ... |
| SKILLS GAINED | >=1 | ... |
| OWL BOX | 0 | ... |
```
