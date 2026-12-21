# Deck 05 - Hours 9-10 (30 Slides)

## Deck Metadata

- Deck ID: `Deck 05`
- Hours: `Hour 9 + Hour 10`
- Title: `Post-Training Data: Chat Templates, Synthetic Generation, and Quality Control`
- Slide count: `30` (15 per hour)
- Style: `3B1B-inspired`, process diagrams + concrete data transformations
- Audience: `Beginner to early practitioner`

## Global Kimi Prompt (Deck-Level)

Create a premium 30-slide animated technical deck in 3Blue1Brown-inspired style titled **"Post-Training Data: Chat Templates, Synthetic Generation, and Quality Control"**.

Hard constraints:
1. Exactly 30 slides.
2. Slides 1-15 cover Hour 9, slides 16-30 cover Hour 10.
3. Emphasize data format correctness and quality loops.
4. Show end-to-end examples from raw instruction to validated pair.
5. One bottom micro-takeaway per slide.

## Slide-by-Slide Blueprint

### Hour 9 (Slides 1-15): Post-Training Dataset Foundations

1. **Slide 1 - Hour 9 Mission: Teaching Model Behavior**
Prompt instruction: Contrast pretraining knowledge vs post-training behavior shaping.
2. **Slide 2 - Instruction Data Taxonomy**
Prompt instruction: Classification of QA, summarization, reasoning, coding, dialogue.
3. **Slide 3 - Chat Template Structure**
Prompt instruction: System/user/assistant roles formatted into canonical conversation schema.
4. **Slide 4 - Template Tokens and Boundaries**
Prompt instruction: Visual tags wrapping turns and controlling parsing.
5. **Slide 5 - Multi-Turn Conversation Curation**
Prompt instruction: Turn sequencing and context consistency checks.
6. **Slide 6 - High-Quality Response Traits**
Prompt instruction: Accuracy, completeness, style adherence, and safety.
7. **Slide 7 - Labeling and Metadata**
Prompt instruction: Add task type, difficulty, source, and confidence metadata.
8. **Slide 8 - Negative Examples and Rejection Signals**
Prompt instruction: Mark low-quality responses with rejection annotations.
9. **Slide 9 - Data Splits for Post-Training**
Prompt instruction: Train/validation split strategy for instruction data.
10. **Slide 10 - Distribution Balance Across Tasks**
Prompt instruction: Keep balanced mix to avoid behavior collapse.
11. **Slide 11 - Quality Checks Before Training**
Prompt instruction: Schema validity, duplicate turns, role-order integrity checks.
12. **Slide 12 - Hands-On Plan: Template Conversion**
Prompt instruction: Convert plain QA pairs into chat-template format.
13. **Slide 13 - Common Formatting Bugs**
Prompt instruction: Wrong role order, missing delimiters, inconsistent fields.
14. **Slide 14 - Quick Validation Script Logic**
Prompt instruction: Batch validation pipeline with fail-fast strategy.
15. **Slide 15 - Hour 9 Recap**
Prompt instruction: Summarize structure, consistency, and quality gates.

### Hour 10 (Slides 16-30): Synthetic Data Generation

16. **Slide 16 - Why Synthetic Data**
Prompt instruction: Coverage expansion and controlled scenario generation benefits.
17. **Slide 17 - Synthetic Generation Pipeline**
Prompt instruction: Seed prompts -> generation -> filtering -> human audit.
18. **Slide 18 - Prompt Program for Data Generation**
Prompt instruction: Structured prompt templates for consistent outputs.
19. **Slide 19 - Diversity Control**
Prompt instruction: Topic, style, and difficulty diversification knobs.
20. **Slide 20 - Self-Consistency Checks**
Prompt instruction: Multiple generations cross-validated for agreement.
21. **Slide 21 - Filtering Unsafe or Low-Value Outputs**
Prompt instruction: Rule-based and model-based filters in sequence.
22. **Slide 22 - Dedup Within Synthetic Batches**
Prompt instruction: Similarity graph collapses near-duplicates.
23. **Slide 23 - Automatic Quality Scoring**
Prompt instruction: Score cards for correctness, helpfulness, and clarity.
24. **Slide 24 - Human-in-the-Loop Sampling**
Prompt instruction: Review small high-impact subset for calibration.
25. **Slide 25 - Merge with Organic Data**
Prompt instruction: Blend synthetic and real data with weighting controls.
26. **Slide 26 - Failure Mode: Synthetic Echo Chamber**
Prompt instruction: Show model learning generator artifacts and mitigations.
27. **Slide 27 - Hands-On: Generate 100 Sample Pairs**
Prompt instruction: Guided run and quality summary table output.
28. **Slide 28 - Evaluation Before Training**
Prompt instruction: Distribution and quality report sign-off checkpoint.
29. **Slide 29 - Transition to Quality Enhancement Stage**
Prompt instruction: Bridge from generation to dedup/decontam/reward filtering.
30. **Slide 30 - Hour 10 Recap**
Prompt instruction: Final synthesis of synthetic data lifecycle.

## Animation Prompt (Deck 05)

Create a 3Blue1Brown-style Manim animation (~30 seconds) titled **"Instruction Data Factory"**.
Scenes:
1. Raw instruction seeds enter generation engine.
2. Outputs branch through quality and safety filters.
3. Duplicate examples collapse in similarity space.
4. Scored examples merge into curated training set.
5. Final approved dataset shipped to training loop.

## Presenter Pacing Notes

- Target `~2-4 min` per slide.
- Clip-ready slides: `3`, `17`, `23`.

## QA Checklist for This Deck

1. Slides count is exactly 30.
2. Hour boundary is exactly at slide 16.
3. Formatting and quality controls are both explicit.
4. Bottom micro-takeaway line present on all slides.

## Detailed Hands-On Plan (Execution Link)

For exact lab sequencing, checkpoints, expected outputs, and fallback paths, use:
`/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/08_day1_day2_hands_on_runbook_detailed.md`
