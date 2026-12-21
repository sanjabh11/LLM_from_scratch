# Deck 10 - Hours 19-20 (30 Slides)

## Deck Metadata

- Deck ID: `Deck 10`
- Hours: `Hour 19 + Hour 20`
- Title: `Evaluation Systems: Benchmarks, Human Review, and Error Analysis Lab`
- Slide count: `30` (15 per hour)
- Style: `3B1B-inspired`, metric-first diagrams and decision flows
- Audience: `Beginner to early practitioner`

## Global Kimi Prompt (Deck-Level)

Create a premium 30-slide animated technical deck in 3Blue1Brown-inspired style titled **"Evaluation Systems: Benchmarks, Human Review, and Error Analysis Lab"**.

Hard constraints:
1. Exactly 30 slides.
2. Slides 1-15 cover Hour 19, slides 16-30 cover Hour 20.
3. Keep claims testable with measurable evaluation criteria.
4. Include explicit hands-on fallback path for free-Colab instability.
5. Add one bottom micro-takeaway line per slide.

Visual system:
- Background: `#0B1020` to `#0F172A`
- Text: `#E2E8F0`
- Accents: cyan `#22D3EE`, blue `#3B82F6`, violet `#8B5CF6`, green `#10B981`, amber `#F59E0B`, red `#EF4444`

## Slide-by-Slide Blueprint

### Hour 19 (Slides 1-15): Evaluation Foundations and Metrics

1. **Slide 1 - Hour 19 Mission: Evaluate Before You Iterate**
Prompt instruction: Show closed-loop map from model output to measurable quality signals.
2. **Slide 2 - Why Evaluation Is a First-Class System**
Prompt instruction: Compare blind tuning vs evidence-driven tuning outcomes.
3. **Slide 3 - Evaluation Layers Overview**
Prompt instruction: Benchmark metrics, human review, and task-level checks stacked.
4. **Slide 4 - Benchmark Families for LLMs**
Prompt instruction: Group reasoning, QA, coding, safety, and domain-specific benchmarks.
5. **Slide 5 - Offline vs Online Evaluation**
Prompt instruction: Contrast static test sets with live user-facing telemetry.
6. **Slide 6 - Metric Taxonomy**
Prompt instruction: Exact match, F1, win-rate, rubric score, and pass@k comparison chart.
7. **Slide 7 - Dataset and Split Hygiene**
Prompt instruction: Show leakage risks between train, validation, and test partitions.
8. **Slide 8 - Baseline and Delta Reporting**
Prompt instruction: Baseline model versus candidate model with confidence intervals.
9. **Slide 9 - Human Review Protocol**
Prompt instruction: Rater instructions, rubric anchors, and disagreement resolution flow.
10. **Slide 10 - Model-Based Graders and Risks**
Prompt instruction: Judge-model speed benefits and bias/audit requirements.
11. **Slide 11 - Error Bucket Framework**
Prompt instruction: Categorize failures into factuality, formatting, reasoning, and safety.
12. **Slide 12 - Hands-On Plan: Minimal Eval Harness**
Prompt instruction: Build a small reproducible eval script with 20 fixed prompts and scored outputs.
13. **Slide 13 - Debug Pattern: Metric Drift Over Runs**
Prompt instruction: Detect accidental prompt/test changes and restore comparability.
14. **Slide 14 - Fallback Path: No GPU or Package Failure**
Prompt instruction: CPU-only micro-eval route using frozen cached outputs and local scoring.
15. **Slide 15 - Hour 19 Recap**
Prompt instruction: Summarize reliable evaluation design principles.

### Hour 20 (Slides 16-30): LM-Eval Practical and Error Analysis

16. **Slide 16 - Hour 20 Mission: Reproducible Eval Run**
Prompt instruction: Show end-to-end evaluation execution with artifact checkpoints.
17. **Slide 17 - LM-Eval Harness Architecture**
Prompt instruction: Task loader, model adapter, scorer, and report writer components.
18. **Slide 18 - Task Selection for Classroom Constraints**
Prompt instruction: Choose lightweight tasks that run on free Colab budgets.
19. **Slide 19 - Running Baseline Checkpoint**
Prompt instruction: Execute baseline eval and store immutable report artifact.
20. **Slide 20 - Running Fine-Tuned Checkpoint**
Prompt instruction: Execute same tasks/settings on tuned checkpoint for delta comparison.
21. **Slide 21 - Score Comparison and Significance**
Prompt instruction: Compare task-level deltas with variance-aware interpretation.
22. **Slide 22 - Error Analysis Workflow**
Prompt instruction: Sample failed items and assign each to a root-cause bucket.
23. **Slide 23 - Failure Pattern Prioritization**
Prompt instruction: Rank buckets by frequency and impact to plan next training step.
24. **Slide 24 - Hands-On Lab: Error Triage Sheet**
Prompt instruction: Fill structured triage table with issue, hypothesis, and fix candidate.
25. **Slide 25 - Debug Pattern: Tokenizer/Template Mismatch in Eval**
Prompt instruction: Diagnose formatting mismatch causing false metric drops.
26. **Slide 26 - Fallback Path: LM-Eval Unavailable**
Prompt instruction: Use deterministic custom scoring notebook with saved generations.
27. **Slide 27 - Readout Template for Team Handoff**
Prompt instruction: Standard report including config hash, scores, and top failure modes.
28. **Slide 28 - Transition to Quantization Decisions**
Prompt instruction: Bridge eval evidence to memory/speed optimization priorities.
29. **Slide 29 - Day 4 Progress Snapshot**
Prompt instruction: Mark evaluation stack complete and quantization-ready.
30. **Slide 30 - Hour 20 Recap**
Prompt instruction: Confirm reproducible evaluation and error-analysis readiness.

## Animation Prompt (Deck 10)

Create a 3Blue1Brown-style Manim animation (~30 seconds) titled **"Evaluation Loop: Benchmark to Error Buckets"**.
Scenes:
1. Baseline and tuned checkpoints enter an eval harness.
2. Task metrics are computed and compared side by side.
3. Failed samples route into structured error buckets.
4. Priority matrix selects next optimization target.
5. Report artifact is exported with reproducibility hash.

## Presenter Pacing Notes

- Target `~2-4 min` per slide.
- Clip-ready slides: `6`, `21`, `22`.

## QA Checklist for This Deck

1. Slides count is exactly 30.
2. Hour boundary is exactly at slide 16.
3. Each slide centers one primary concept/action.
4. Hands-on fallback path is explicit in both hours.
5. Bottom micro-takeaway line present on all slides.

## Detailed Hands-On Plan (Execution Link)

For exact lab sequencing, checkpoints, expected outputs, and fallback paths, use:
`/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/10_day4_hands_on_runbook_detailed.md`
