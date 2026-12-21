# Deck 19 - Hours 37-38 (30 Slides)

## Deck Metadata

- Deck ID: `Deck 19`
- Hours: `Hour 37 + Hour 38`
- Title: `Core RAG Construction and Ragas Evaluation Foundations`
- Slide count: `30` (15 per hour)
- Style: `3B1B-inspired`, pipeline-first visuals and metric traces
- Audience: `Beginner to early practitioner`

## Global Kimi Prompt (Deck-Level)

Create a premium 30-slide animated technical deck in 3Blue1Brown-inspired style titled **"Core RAG Construction and Ragas Evaluation Foundations"**.

Hard constraints:
1. Exactly 30 slides.
2. Slides 1-15 cover Hour 37, slides 16-30 cover Hour 38.
3. Keep architecture and evaluation claims tied to measurable outputs.
4. Include explicit hands-on fallback paths for retrieval/eval tooling instability.
5. Add one bottom micro-takeaway line per slide.

Visual system:
- Background: `#0B1020` to `#0F172A`
- Text: `#E2E8F0`
- Accents: cyan `#22D3EE`, blue `#3B82F6`, violet `#8B5CF6`, green `#10B981`, amber `#F59E0B`, red `#EF4444`

## Slide-by-Slide Blueprint

### Hour 37 (Slides 1-15): Core RAG Pipeline Build

1. **Slide 1 - Hour 37 Mission: Build End-to-End Core RAG**
Prompt instruction: Show query-to-answer architecture with retrieval context injection.
2. **Slide 2 - RAG Problem Framing**
Prompt instruction: Contrast parametric memory with external knowledge retrieval.
3. **Slide 3 - Core RAG Components**
Prompt instruction: Query parser, retriever, context packer, generator, and response filter.
4. **Slide 4 - Query Processing Flow**
Prompt instruction: Normalize user query and prepare retrieval-ready form.
5. **Slide 5 - Retriever Invocation and Top-k Selection**
Prompt instruction: Retrieve candidate chunks and score/rank them.
6. **Slide 6 - Context Packing Strategy**
Prompt instruction: Select/order chunks to maximize useful context within token limits.
7. **Slide 7 - Prompt Assembly for RAG**
Prompt instruction: Compose system + query + citations + constraints template.
8. **Slide 8 - Answer Generation and Post-Checks**
Prompt instruction: Generate output then validate format and grounding requirements.
9. **Slide 9 - Citation and Traceability Design**
Prompt instruction: Attach source IDs and spans to generated claims.
10. **Slide 10 - Latency and Cost Hotspots**
Prompt instruction: Visualize where time/tokens accumulate in pipeline.
11. **Slide 11 - Core RAG Failure Modes**
Prompt instruction: Missing evidence, wrong chunk, context overflow, and hallucination.
12. **Slide 12 - Hands-On Plan: Build Minimal RAG App**
Prompt instruction: Implement retrieval + generation with deterministic test queries.
13. **Slide 13 - Debug Pattern: Good Retrieval, Bad Answer**
Prompt instruction: Diagnose prompt assembly and context ordering defects.
14. **Slide 14 - Fallback Path: Retrieval Service Unavailable**
Prompt instruction: Use cached top-k context snapshots with same generation pipeline.
15. **Slide 15 - Hour 37 Recap**
Prompt instruction: Summarize reproducible core RAG build principles.

### Hour 38 (Slides 16-30): Ragas Evaluation Workflow

16. **Slide 16 - Hour 38 Mission: Evaluate RAG Quality Systematically**
Prompt instruction: Show RAG outputs flowing into structured quality metrics.
17. **Slide 17 - Evaluation Dataset Design for RAG**
Prompt instruction: Build query-reference-context test set with coverage balance.
18. **Slide 18 - Ragas Metric Families**
Prompt instruction: Faithfulness, answer relevance, context precision, context recall overview.
19. **Slide 19 - Metric Computation Pipeline**
Prompt instruction: Inputs, judge models, and metric outputs in one flow.
20. **Slide 20 - Baseline Metric Run**
Prompt instruction: Execute first full pass and persist score artifacts.
21. **Slide 21 - Interpreting Metric Interactions**
Prompt instruction: Analyze tradeoffs between relevance and faithfulness scores.
22. **Slide 22 - Error Bucketization from Ragas Signals**
Prompt instruction: Map weak scores to likely retrieval or prompting causes.
23. **Slide 23 - Improvement Loop Planning**
Prompt instruction: Convert metric findings into targeted next experiments.
24. **Slide 24 - Hands-On Lab: Ragas Evaluation Notebook**
Prompt instruction: Run full metric suite and generate comparison report.
25. **Slide 25 - Debug Pattern: Metric Instability Across Runs**
Prompt instruction: Control randomness and test set drift before interpreting changes.
26. **Slide 26 - Fallback Path: Ragas Dependency Failure**
Prompt instruction: Use manual faithfulness/relevance rubric on fixed sample set.
27. **Slide 27 - Readiness Gate for Advanced Retrieval**
Prompt instruction: Confirm baseline metrics and reproducibility thresholds pass.
28. **Slide 28 - Transition to HyDE and Hybrid Retrieval**
Prompt instruction: Bridge Ragas findings into advanced retrieval strategy.
29. **Slide 29 - Day 7 Progress Snapshot**
Prompt instruction: Mark core RAG build and baseline evaluation complete.
30. **Slide 30 - Hour 38 Recap**
Prompt instruction: Confirm RAG evaluation workflow readiness.

## Animation Prompt (Deck 19)

Create a 3Blue1Brown-style Manim animation (~30 seconds) titled **"Core RAG Loop to Ragas Evidence"**.
Scenes:
1. Query enters retriever and returns top-k context.
2. Context is packed and fed to generator.
3. Output and citations are produced with traceability.
4. Ragas metrics evaluate faithfulness/relevance.
5. Evidence gate selects next optimization action.

## Presenter Pacing Notes

- Target `~2-4 min` per slide.
- Clip-ready slides: `6`, `18`, `25`.

## QA Checklist for This Deck

1. Slides count is exactly 30.
2. Hour boundary is exactly at slide 16.
3. Each slide centers one primary concept/action.
4. Hands-on fallback path is explicit in both hours.
5. Bottom micro-takeaway line present on all slides.

## Detailed Hands-On Plan (Execution Link)

For exact lab sequencing, checkpoints, expected outputs, and fallback paths, use:
`/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/16_day7_hands_on_runbook_detailed.md`
