# Quality Gates

## Strict Semantic Validation (Preferred)

```bash
python3 scripts/validate_deck.py /absolute/path/to/deck.md --profile golden-sample --strict-semantic
python3 scripts/validate_deck.py /absolute/path/to/deck.md --profile nb3-strict --strict-semantic
```

Use one profile that matches the target output objective.

## Fast Grep Checks

```bash
grep -c "^### Slide" file.md
grep -c "^---$" file.md
grep -c "\*\*Prompt:\*\*" file.md
grep -c "VISUAL STORY" file.md
grep -c "THOUGHT EXPERIMENT" file.md
grep -c "^- Visual:" file.md
grep -c "CALLOUTS (15)" file.md
grep -c "CALLOUTS (12)" file.md
grep -c "ANSWER KEY" file.md
grep -c "SKILLS GAINED" file.md
grep -c "📊 QUALITY GATE" file.md
grep -c "ABBREVIATION REFERENCE FOR BEGINNERS" file.md
grep -c "CRITICAL INSTRUCTIONS FOR" file.md
grep -c "MASTER THEME" file.md
grep -c "🔬" file.md
grep -c "OBJECTIVE:" file.md
grep -c "OWL BOX" file.md
grep -c "Defense:\|DRDO:" file.md
```

## Default Targets (30-slide Golden-Compatible Deck)

| Requirement | Target |
| --- | --- |
| Slides | 30 |
| Separators | >=29 |
| Prompt labels | 30 |
| `VISUAL STORY` | >=12 |
| `THOUGHT EXPERIMENT` | >=6 |
| `- Visual:` | >=84 |
| `CALLOUTS (15)` | >=12 |
| `CALLOUTS (12)` | >=4 |
| `ANSWER KEY` | >=1 |
| `SKILLS GAINED` | >=1 |
| `📊 QUALITY GATE` | >=1 |
| Abbreviation reference section | >=1 |
| Critical instructions block | >=1 |
| Master theme block | >=1 |
| Agenda lab markers (`🔬`) | >=2 |
| Lab `OBJECTIVE:` | >=2 |
| `OWL BOX` | 0 |
| `Defense:`/`DRDO:` | 0 unless requested |

## Failure Handling

1. Regenerate only failed slides/sections.
2. Re-run strict semantic validation.
3. Report corrected counts in quality gate footer.
