# Deck 18 - Hours 35-36 (30 Slides)

## Deck Metadata

- Deck ID: `Deck 18`
- Hours: `Hour 35 + Hour 36`
- Title: `Retrieval Quality Engineering: Ranking, Diagnostics, and Day 6 Debug`
- Slide count: `30` (15 per hour)
- Style: `3B1B-inspired`, ranking diagnostics + triage flow maps
- Audience: `Beginner to early practitioner`

## Global Kimi Prompt (Deck-Level)

Create a premium 30-slide animated technical deck in 3Blue1Brown-inspired style titled **"Retrieval Quality Engineering: Ranking, Diagnostics, and Day 6 Debug"**.

Hard constraints:
1. Exactly 30 slides.
2. Slides 1-15 cover Hour 35, slides 16-30 cover Hour 36.
3. Keep quality claims bounded by reproducible retrieval metrics.
4. Include explicit hands-on fallback path for ranking/debug instability.
5. Add one bottom micro-takeaway line per slide.

Visual system:
- Background: `#0B1020` to `#0F172A`
- Text: `#E2E8F0`
- Accents: cyan `#22D3EE`, blue `#3B82F6`, violet `#8B5CF6`, green `#10B981`, amber `#F59E0B`, red `#EF4444`

## Slide-by-Slide Blueprint

### Hour 35 (Slides 1-15): Retrieval Quality and Tuning Basics

1. **Slide 1 - Hour 35 Mission: Improve Retrieval Signal Quality**
Prompt instruction: Show baseline retrieval loop and quality-improvement targets.
2. **Slide 2 - Retrieval Quality Dimensions**
Prompt instruction: Relevance, coverage, diversity, and latency criteria.
3. **Slide 3 - Query Understanding and Expansion**
Prompt instruction: Rewrite/expand queries to improve candidate recall.
4. **Slide 4 - Top-k and Score Threshold Tuning**
Prompt instruction: Show precision-recall tradeoff across k settings.
5. **Slide 5 - Metadata Filtering Strategies**
Prompt instruction: Restrict search space with document/source filters.
6. **Slide 6 - Re-ranking Layer Intuition**
Prompt instruction: Two-stage retrieve then rerank architecture.
7. **Slide 7 - Hybrid Retrieval Concept**
Prompt instruction: Combine lexical and vector search for robust recall.
8. **Slide 8 - Context Window Packing for Retrieved Chunks**
Prompt instruction: Select and order chunks for downstream generation quality.
9. **Slide 9 - Retrieval Evaluation Set Design**
Prompt instruction: Build fixed query-answer pairs for objective tuning.
10. **Slide 10 - Baseline Metrics Dashboard**
Prompt instruction: Track recall@k, MRR, and latency over tuning runs.
11. **Slide 11 - Tuning Loop Blueprint**
Prompt instruction: Change one retrieval variable per run with fixed seed set.
12. **Slide 12 - Hands-On Plan: Retrieval Tuning Sprint**
Prompt instruction: Run three controlled experiments and record deltas.
13. **Slide 13 - Debug Pattern: High Recall, Low Precision**
Prompt instruction: Diagnose noisy chunks and over-broad retrieval settings.
14. **Slide 14 - Fallback Path: Re-ranker Unavailable**
Prompt instruction: Apply metadata + score heuristics as deterministic fallback.
15. **Slide 15 - Hour 35 Recap**
Prompt instruction: Summarize retrieval tuning and metric-driven iteration.

### Hour 36 (Slides 16-30): Day 6 Debug and Reinforcement

16. **Slide 16 - Hour 36 Mission: Diagnose and Harden Day 6 Pipeline**
Prompt instruction: Show ingestion-to-retrieval failure triage workflow.
17. **Slide 17 - Day 6 Failure Taxonomy**
Prompt instruction: Classify failures across parse, index, query, and ranking layers.
18. **Slide 18 - Triage Flow for Retrieval Failures**
Prompt instruction: Symptom to root-cause decision tree.
19. **Slide 19 - Case Study A: Empty Retrieval Results**
Prompt instruction: Walk from query logs to index integrity checks.
20. **Slide 20 - Case Study B: Irrelevant Top-k Results**
Prompt instruction: Trace chunking and embedding mismatch causes.
21. **Slide 21 - Case Study C: Latency Spikes**
Prompt instruction: Analyze bottlenecks in index size and query plan.
22. **Slide 22 - Observability Checklist**
Prompt instruction: Minimum logs and metrics required for robust debugging.
23. **Slide 23 - Recovery Playbook and Guardrails**
Prompt instruction: Standardized fixes and post-fix validation gates.
24. **Slide 24 - Hands-On Lab: Full Pipeline Debug Drill**
Prompt instruction: Execute staged failure scenarios and document fixes.
25. **Slide 25 - Debug Pattern: Regression After Patch**
Prompt instruction: Use rollback and diff-based isolation strategy.
26. **Slide 26 - Fallback Path: Vector Store Instability**
Prompt instruction: Switch to cached index snapshot and limited-query mode.
27. **Slide 27 - Readiness Gate for Core RAG Build**
Prompt instruction: Confirm stability before moving to Day 7 modules.
28. **Slide 28 - Transition to Core RAG Construction**
Prompt instruction: Bridge hardened retrieval stack into full RAG pipeline.
29. **Slide 29 - Day 6 Completion Snapshot**
Prompt instruction: Mark API, ingestion, and retrieval diagnostics complete.
30. **Slide 30 - Hour 36 Recap**
Prompt instruction: Confirm debug readiness and handoff to Day 7.

## Animation Prompt (Deck 18)

Create a 3Blue1Brown-style Manim animation (~30 seconds) titled **"Retrieval Tuning to Debug-Hardened Pipeline"**.
Scenes:
1. Baseline retrieval metrics show quality gaps.
2. Top-k, filters, and reranking tune retrieval outputs.
3. Failure alerts trigger triage decision tree.
4. Recovery actions restore quality and latency targets.
5. Readiness gate confirms transition to core RAG build.

## Presenter Pacing Notes

- Target `~2-4 min` per slide.
- Clip-ready slides: `4`, `18`, `24`.

## QA Checklist for This Deck

1. Slides count is exactly 30.
2. Hour boundary is exactly at slide 16.
3. Each slide centers one primary concept/action.
4. Hands-on fallback path is explicit in both hours.
5. Bottom micro-takeaway line present on all slides.

## Detailed Hands-On Plan (Execution Link)

For exact lab sequencing, checkpoints, expected outputs, and fallback paths, use:
`/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/14_day6_hands_on_runbook_detailed.md`
