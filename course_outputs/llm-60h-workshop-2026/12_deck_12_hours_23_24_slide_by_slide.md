# Deck 12 - Hours 23-24 (30 Slides)

## Deck Metadata

- Deck ID: `Deck 12`
- Hours: `Hour 23 + Hour 24`
- Title: `Model Merging and Test-Time Compute: SLERP Lab and Capstone Readiness`
- Slide count: `30` (15 per hour)
- Style: `3B1B-inspired`, geometric merge intuition and operational checklists
- Audience: `Beginner to early practitioner`

## Global Kimi Prompt (Deck-Level)

Create a premium 30-slide animated technical deck in 3Blue1Brown-inspired style titled **"Model Merging and Test-Time Compute: SLERP Lab and Capstone Readiness"**.

Hard constraints:
1. Exactly 30 slides.
2. Slides 1-15 cover Hour 23, slides 16-30 cover Hour 24.
3. Keep merge and test-time compute claims tied to measurable outcomes.
4. Include explicit fallback path when merge workflow fails.
5. Add one bottom micro-takeaway line per slide.

Visual system:
- Background: `#0B1020` to `#0F172A`
- Text: `#E2E8F0`
- Accents: cyan `#22D3EE`, blue `#3B82F6`, violet `#8B5CF6`, green `#10B981`, amber `#F59E0B`, red `#EF4444`

## Slide-by-Slide Blueprint

### Hour 23 (Slides 1-15): Merging and Test-Time Compute Foundations

1. **Slide 1 - Hour 23 Mission: Combine Strengths Safely**
Prompt instruction: Show objective map for merge gains versus regression risk.
2. **Slide 2 - Why Merge Instead of Retrain**
Prompt instruction: Compare cost/time of retraining against checkpoint composition.
3. **Slide 3 - Merge Prerequisites**
Prompt instruction: Architecture compatibility, tokenizer parity, and config matching.
4. **Slide 4 - Linear Merge Intuition**
Prompt instruction: Weighted average of parameter tensors with alpha control.
5. **Slide 5 - SLERP Geometric Intuition**
Prompt instruction: Interpolate along spherical path between model vectors.
6. **Slide 6 - Task-Vector Framing**
Prompt instruction: Represent fine-tune deltas as vectors added to a base model.
7. **Slide 7 - Merge Risk Catalog**
Prompt instruction: Catastrophic forgetting, style conflict, and capability dilution map.
8. **Slide 8 - Test-Time Compute (TTC) Overview**
Prompt instruction: Extra inference compute strategies for quality improvements.
9. **Slide 9 - TTC Methods Snapshot**
Prompt instruction: Self-consistency, reranking, and verifier loops comparison.
10. **Slide 10 - Cost-Quality Frontier**
Prompt instruction: Plot quality gain vs latency/cost for TTC settings.
11. **Slide 11 - Evaluation Plan for Merge Candidates**
Prompt instruction: Fixed benchmark/prompt suite used for fair candidate comparison.
12. **Slide 12 - Hands-On Plan: SLERP Candidate Build**
Prompt instruction: Define merge weights, build artifacts, and name/version strategy.
13. **Slide 13 - Debug Pattern: Merge Regression**
Prompt instruction: Detect which capability dropped and isolate likely source checkpoint.
14. **Slide 14 - Fallback Path: Merge Tool Failure**
Prompt instruction: Run side-by-side model routing instead of physical merge.
15. **Slide 15 - Hour 23 Recap**
Prompt instruction: Summarize merge mechanics and TTC tradeoff principles.

### Hour 24 (Slides 16-30): SLERP Practical, TTC Validation, and Day 4 Closeout

16. **Slide 16 - Hour 24 Mission: Validate Merge in Practice**
Prompt instruction: Show full practical pipeline from merge artifact to evaluation readout.
17. **Slide 17 - Build Two Merge Candidates**
Prompt instruction: Create candidate A/B with different SLERP ratios.
18. **Slide 18 - Smoke Test Each Candidate**
Prompt instruction: Quick generation checks for syntax, stability, and role adherence.
19. **Slide 19 - Formal Eval on Merge Candidates**
Prompt instruction: Run same benchmark subset and prompt pack used on source models.
20. **Slide 20 - TTC Overlay on Best Candidate**
Prompt instruction: Apply one TTC strategy and measure incremental gain.
21. **Slide 21 - Candidate Comparison Board**
Prompt instruction: Quality, latency, memory, and failure count in one matrix.
22. **Slide 22 - Error Analysis for Merge Failures**
Prompt instruction: Bucket errors into capability loss, format drift, and hallucination.
23. **Slide 23 - Hands-On Lab: SLERP + Eval Report**
Prompt instruction: Create reproducible report with merge params and eval deltas.
24. **Slide 24 - Debug Pattern: Incompatible Tokenizer or Chat Template**
Prompt instruction: Diagnose and fix mismatch before rerunning eval.
25. **Slide 25 - Fallback Path: No Stable Merge Candidate**
Prompt instruction: Keep source checkpoints and route requests by task policy.
26. **Slide 26 - Day 4 Readiness Gate for Capstone**
Prompt instruction: Checklist for evaluation, quantization, and merge artifact quality.
27. **Slide 27 - Mini Assessment: Merge Decision Scenario**
Prompt instruction: Select best deployment decision from candidate metrics table.
28. **Slide 28 - Transition to Day 5 Capstone Build**
Prompt instruction: Bridge validated artifacts into end-to-end capstone plan.
29. **Slide 29 - Day 4 Progress Snapshot**
Prompt instruction: Mark completion of evaluation, quantization, and merge modules.
30. **Slide 30 - Hour 24 Recap**
Prompt instruction: Confirm capstone readiness with explicit fallback options.

## Animation Prompt (Deck 12)

Create a 3Blue1Brown-style Manim animation (~30 seconds) titled **"SLERP Merge to Test-Time Compute Decision"**.
Scenes:
1. Two checkpoint vectors and spherical interpolation path.
2. Candidate models are produced at different merge ratios.
3. Eval board compares quality and latency.
4. TTC reranking layer improves selected responses.
5. Decision gate chooses deploy candidate or fallback routing.

## Presenter Pacing Notes

- Target `~2-4 min` per slide.
- Clip-ready slides: `5`, `20`, `21`.

## QA Checklist for This Deck

1. Slides count is exactly 30.
2. Hour boundary is exactly at slide 16.
3. Each slide centers one primary concept/action.
4. Hands-on fallback path is explicit in both hours.
5. Bottom micro-takeaway line present on all slides.

## Detailed Hands-On Plan (Execution Link)

For exact lab sequencing, checkpoints, expected outputs, and fallback paths, use:
`/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/10_day4_hands_on_runbook_detailed.md`
