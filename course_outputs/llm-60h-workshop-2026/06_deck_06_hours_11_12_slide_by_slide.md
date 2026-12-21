# Deck 06 - Hours 11-12 (30 Slides)

## Deck Metadata

- Deck ID: `Deck 06`
- Hours: `Hour 11 + Hour 12`
- Title: `Data Quality Enhancement, Reward Filtering, and Day 2 Review Debug`
- Slide count: `30` (15 per hour)
- Style: `3B1B-inspired`, quality pipeline visuals + debug triage boards
- Audience: `Beginner to early practitioner`

## Global Kimi Prompt (Deck-Level)

Create a premium 30-slide animated technical deck in 3Blue1Brown-inspired style titled **"Data Quality Enhancement, Reward Filtering, and Day 2 Review Debug"**.

Hard constraints:
1. Exactly 30 slides.
2. Slides 1-15 cover Hour 11, slides 16-30 cover Hour 12.
3. Keep diagrams process-centric and operationally clear.
4. Include concrete debug and review workflows.
5. Add one bottom micro-takeaway per slide.

## Slide-by-Slide Blueprint

### Hour 11 (Slides 1-15): Quality Enhancement Pipelines

1. **Slide 1 - Hour 11 Mission: Quality Over Quantity**
Prompt instruction: Show quality funnel narrowing to high-value training samples.
2. **Slide 2 - Duplicate Detection Strategies**
Prompt instruction: Exact-match and semantic-near-duplicate detection pathways.
3. **Slide 3 - MinHash/Similarity Intuition**
Prompt instruction: Document sets projected to similarity signatures.
4. **Slide 4 - Decontamination Concept**
Prompt instruction: Remove benchmark leakage and copyrighted contamination risks.
5. **Slide 5 - Content Policy Filtering**
Prompt instruction: Safety and policy filters with rejection audit trail.
6. **Slide 6 - Reward Model Scoring Intro**
Prompt instruction: Candidate responses receive preference-quality scores.
7. **Slide 7 - Keep/Drop Threshold Logic**
Prompt instruction: Threshold slider changes accepted example set.
8. **Slide 8 - Multi-Objective Filtering**
Prompt instruction: Accuracy, safety, diversity weighted scoring matrix.
9. **Slide 9 - Active Error Buckets**
Prompt instruction: Route failures into remediation queues.
10. **Slide 10 - Data Cards and Provenance**
Prompt instruction: Dataset lineage card attached to every curated shard.
11. **Slide 11 - Human Spot-Review Calibration**
Prompt instruction: Small-sample review loop recalibrates automated filters.
12. **Slide 12 - Hands-On Filtering Script Blueprint**
Prompt instruction: Input raw jsonl, apply rules, output cleaned jsonl.
13. **Slide 13 - Common Filtering Mistakes**
Prompt instruction: Over-pruning, metric gaming, and domain loss.
14. **Slide 14 - Pre-Train/Finetune Readiness Gate**
Prompt instruction: Final acceptance checklist before downstream training.
15. **Slide 15 - Hour 11 Recap**
Prompt instruction: Summarize dedup, decontam, reward filtering sequence.

### Hour 12 (Slides 16-30): Review and Troubleshooting

16. **Slide 16 - Day 2 Review Objective**
Prompt instruction: Consolidated map of Hours 7-11 with dependencies.
17. **Slide 17 - Failure Taxonomy for Data Pipelines**
Prompt instruction: Collection, formatting, filtering, and monitoring failures.
18. **Slide 18 - Debug Flow: Data In -> Data Out**
Prompt instruction: Stepwise tracing from source sample to final curated record.
19. **Slide 19 - Schema Violations and Repair**
Prompt instruction: Detect malformed fields and auto-repair branches.
20. **Slide 20 - Distribution Drift Detection**
Prompt instruction: Compare expected vs observed task/language/topic distributions.
21. **Slide 21 - Quality Score Drift**
Prompt instruction: Reward-score histogram shifts and remediation actions.
22. **Slide 22 - Leakage Recheck Pass**
Prompt instruction: Final benchmark overlap scan before training.
23. **Slide 23 - Review Dashboard Walkthrough**
Prompt instruction: Unified dashboard with quality, safety, and diversity metrics.
24. **Slide 24 - Case Study A: Over-Filtered Dataset**
Prompt instruction: Diagnose low diversity and restore balance.
25. **Slide 25 - Case Study B: Under-Filtered Noise**
Prompt instruction: Diagnose high noise and tighten thresholds.
26. **Slide 26 - Mini Assessment: Pipeline Decisions**
Prompt instruction: Scenario-based decision cards on filtering and monitoring.
27. **Slide 27 - Day 2 Master Checklist**
Prompt instruction: Must-pass checks before starting SFT modules.
28. **Slide 28 - Transition to Day 3 (SFT)**
Prompt instruction: Bridge from data quality to fine-tuning strategy.
29. **Slide 29 - Team Handoff Template**
Prompt instruction: Document assumptions, data versions, and known risks.
30. **Slide 30 - Day 2 Closeout Recap**
Prompt instruction: Final summary and readiness statement.

## Animation Prompt (Deck 06)

Create a 3Blue1Brown-style Manim animation (~30 seconds) titled **"Quality Funnel and Debug Loop"**.
Scenes:
1. Raw instruction data enters a narrowing quality funnel.
2. Dedup and decontam layers remove problematic data.
3. Reward scoring ranks and selects top candidates.
4. Drift and leakage alerts trigger red diagnostic markers.
5. Clean dataset exits with full provenance and readiness tag.

## Presenter Pacing Notes

- Target `~2-4 min` per slide.
- Clip-ready slides: `2`, `7`, `18`, `22`.

## QA Checklist for This Deck

1. Slides count is exactly 30.
2. Hour boundary is exactly at slide 16.
3. Quality and troubleshooting loops are operationally clear.
4. Bottom micro-takeaway line present on all slides.

## Detailed Hands-On Plan (Execution Link)

For exact lab sequencing, checkpoints, expected outputs, and fallback paths, use:
`/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/08_day1_day2_hands_on_runbook_detailed.md`
