# Deck 13 - Hours 25-26 (30 Slides)

## Deck Metadata

- Deck ID: `Deck 13`
- Hours: `Hour 25 + Hour 26`
- Title: `Scientist Capstone Kickoff: Scope Lock, Data Plan, and Dataset Readiness`
- Slide count: `30` (15 per hour)
- Style: `3B1B-inspired`, system maps + capstone decision checkpoints
- Audience: `Beginner to early practitioner`

## Global Kimi Prompt (Deck-Level)

Create a premium 30-slide animated technical deck in 3Blue1Brown-inspired style titled **"Scientist Capstone Kickoff: Scope Lock, Data Plan, and Dataset Readiness"**.

Hard constraints:
1. Exactly 30 slides.
2. Slides 1-15 cover Hour 25, slides 16-30 cover Hour 26.
3. Keep capstone decisions concrete and auditable.
4. Include explicit hands-on fallback path for data/tooling issues.
5. Add one bottom micro-takeaway line per slide.

Visual system:
- Background: `#0B1020` to `#0F172A`
- Text: `#E2E8F0`
- Accents: cyan `#22D3EE`, blue `#3B82F6`, violet `#8B5CF6`, green `#10B981`, amber `#F59E0B`, red `#EF4444`

## Slide-by-Slide Blueprint

### Hour 25 (Slides 1-15): Capstone Scope and Execution Architecture

1. **Slide 1 - Hour 25 Mission: Build Scientist Capstone Systematically**
Prompt instruction: Show full capstone flow from scope to final model artifact.
2. **Slide 2 - Capstone Objective and Deliverables**
Prompt instruction: Define required outputs, constraints, and success criteria.
3. **Slide 3 - Problem Scope Lock Framework**
Prompt instruction: Narrow task domain, user profile, and target behavior.
4. **Slide 4 - Baseline Model Selection Criteria**
Prompt instruction: Compare candidate base models under Colab constraints.
5. **Slide 5 - Capability and Risk Matrix**
Prompt instruction: Map expected gains versus safety/quality risks.
6. **Slide 6 - Pipeline Architecture Overview**
Prompt instruction: Data -> SFT -> DPO -> quant -> merge -> eval chain.
7. **Slide 7 - Resource Budget Planning**
Prompt instruction: Estimate runtime, VRAM, and storage per stage.
8. **Slide 8 - Experiment Tracking Contract**
Prompt instruction: Define artifact naming, config hashes, and run logs.
9. **Slide 9 - Milestone Gates for Day 5**
Prompt instruction: Must-pass checks at each capstone stage.
10. **Slide 10 - Team/Role Split for Lab Execution**
Prompt instruction: Assign responsibilities for data, train, eval, and debug.
11. **Slide 11 - Failure Taxonomy for Capstone Start**
Prompt instruction: Environment, data, model, and metric failure buckets.
12. **Slide 12 - Hands-On Plan: Scope-to-Config Setup**
Prompt instruction: Build initial config manifest and baseline checkpoint test.
13. **Slide 13 - Debug Pattern: Scope Creep During Build**
Prompt instruction: Detect moving targets and re-lock acceptance criteria.
14. **Slide 14 - Fallback Path: Baseline Model Unusable**
Prompt instruction: Switch to smaller validated model while preserving pipeline.
15. **Slide 15 - Hour 25 Recap**
Prompt instruction: Summarize scope lock and capstone architecture discipline.

### Hour 26 (Slides 16-30): Dataset Preparation and Formatting

16. **Slide 16 - Hour 26 Mission: Produce Training-Ready Dataset**
Prompt instruction: Show raw sources to validated training set pipeline.
17. **Slide 17 - Data Source Selection Rules**
Prompt instruction: Curate sources aligned to scope and quality requirements.
18. **Slide 18 - Data Collection Workflow**
Prompt instruction: Ingest, normalize, and record provenance metadata.
19. **Slide 19 - Chat Template Formatting Standard**
Prompt instruction: Convert records into strict instruction-response schema.
20. **Slide 20 - Train/Validation Split Strategy**
Prompt instruction: Build leakage-safe splits for reliable model evaluation.
21. **Slide 21 - Data Quality Checks and Filters**
Prompt instruction: Schema, duplication, contamination, and safety checks.
22. **Slide 22 - Preference Data Precursor Tags**
Prompt instruction: Add fields needed for later chosen/rejected alignment stage.
23. **Slide 23 - Dataset Versioning and Sign-off**
Prompt instruction: Freeze dataset version with reproducibility hash.
24. **Slide 24 - Hands-On Lab: Dataset Build Script**
Prompt instruction: Execute scripted data prep and export validated JSON artifacts.
25. **Slide 25 - Debug Pattern: Format Mismatch in Template Conversion**
Prompt instruction: Diagnose role-order and delimiter errors quickly.
26. **Slide 26 - Fallback Path: Insufficient High-Quality Data**
Prompt instruction: Use synthetic augmentation with strict filtering and audit.
27. **Slide 27 - Readiness Gate: SFT Input Acceptance**
Prompt instruction: Verify mandatory checks before training begins.
28. **Slide 28 - Transition to Capstone SFT Execution**
Prompt instruction: Bridge validated dataset to controlled SFT run.
29. **Slide 29 - Day 5 Progress Snapshot**
Prompt instruction: Mark kickoff and dataset preparation complete.
30. **Slide 30 - Hour 26 Recap**
Prompt instruction: Confirm dataset quality and reproducibility readiness.

## Animation Prompt (Deck 13)

Create a 3Blue1Brown-style Manim animation (~30 seconds) titled **"Capstone Scope Lock to Dataset Readiness"**.
Scenes:
1. Capstone objective map and stage gates.
2. Model/resource selection and risk matrix.
3. Raw records flow through formatting and quality filters.
4. Dataset version hash and acceptance gate.
5. Handoff to SFT stage.

## Presenter Pacing Notes

- Target `~2-4 min` per slide.
- Clip-ready slides: `6`, `21`, `27`.

## QA Checklist for This Deck

1. Slides count is exactly 30.
2. Hour boundary is exactly at slide 16.
3. Each slide centers one primary concept/action.
4. Hands-on fallback path is explicit in both hours.
5. Bottom micro-takeaway line present on all slides.

## Detailed Hands-On Plan (Execution Link)

For exact lab sequencing, checkpoints, expected outputs, and fallback paths, use:
`/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/12_day5_hands_on_runbook_detailed.md`
