# Deck 20 - Hours 39-40 (30 Slides)

## Deck Metadata

- Deck ID: `Deck 20`
- Hours: `Hour 39 + Hour 40`
- Title: `Advanced Retrieval and Tool-Augmented Post-Processing`
- Slide count: `30` (15 per hour)
- Style: `3B1B-inspired`, branching retrieval diagrams + decision gates
- Audience: `Beginner to early practitioner`

## Global Kimi Prompt (Deck-Level)

Create a premium 30-slide animated technical deck in 3Blue1Brown-inspired style titled **"Advanced Retrieval and Tool-Augmented Post-Processing"**.

Hard constraints:
1. Exactly 30 slides.
2. Slides 1-15 cover Hour 39, slides 16-30 cover Hour 40.
3. Keep advanced retrieval/tooling claims tied to measured quality improvements.
4. Include explicit hands-on fallback paths for tool/reranker failures.
5. Add one bottom micro-takeaway line per slide.

Visual system:
- Background: `#0B1020` to `#0F172A`
- Text: `#E2E8F0`
- Accents: cyan `#22D3EE`, blue `#3B82F6`, violet `#8B5CF6`, green `#10B981`, amber `#F59E0B`, red `#EF4444`

## Slide-by-Slide Blueprint

### Hour 39 (Slides 1-15): Advanced Retrieval (HyDE + Hybrids)

1. **Slide 1 - Hour 39 Mission: Increase Retrieval Recall Without Losing Precision**
Prompt instruction: Show baseline retriever versus advanced retrieval branch.
2. **Slide 2 - Why Baseline Retrieval Saturates**
Prompt instruction: Visualize query mismatch and sparse evidence coverage.
3. **Slide 3 - HyDE Intuition**
Prompt instruction: Generate hypothetical answer then retrieve using expanded semantic signal.
4. **Slide 4 - HyDE Pipeline Steps**
Prompt instruction: Query -> hypothetical doc -> embedding -> retrieval chain.
5. **Slide 5 - Hybrid Retrieval Architecture**
Prompt instruction: Blend lexical and vector channels with weighted merge.
6. **Slide 6 - Multi-Query Retrieval Strategy**
Prompt instruction: Expand one query into variants and aggregate results.
7. **Slide 7 - Re-ranking Layer for Advanced Retrieval**
Prompt instruction: Cross-encoder scoring after candidate union.
8. **Slide 8 - De-dup and Diversity Controls**
Prompt instruction: Remove near duplicates and preserve coverage diversity.
9. **Slide 9 - Score Fusion Methods**
Prompt instruction: Weighted sum and rank-based fusion comparison.
10. **Slide 10 - Latency Budget Management**
Prompt instruction: Bound added cost of multi-branch retrieval pipelines.
11. **Slide 11 - Advanced Retrieval Failure Modes**
Prompt instruction: Topic drift, over-expansion, and noisy candidate inflation.
12. **Slide 12 - Hands-On Plan: HyDE + Hybrid Benchmark**
Prompt instruction: Implement variants and compare against baseline metrics.
13. **Slide 13 - Debug Pattern: Recall Improves but Precision Drops**
Prompt instruction: Tune fusion weights and reranker thresholds.
14. **Slide 14 - Fallback Path: HyDE Generation Unstable**
Prompt instruction: Use deterministic query expansion templates instead.
15. **Slide 15 - Hour 39 Recap**
Prompt instruction: Summarize advanced retrieval tuning workflow.

### Hour 40 (Slides 16-30): Tools and Post-Processing Integration

16. **Slide 16 - Hour 40 Mission: Add Tool Use and Output Post-Processing**
Prompt instruction: Show retrieve-generate-tool-postprocess control flow.
17. **Slide 17 - Tool Invocation Decision Layer**
Prompt instruction: Determine when calculator/search/parser tools are needed.
18. **Slide 18 - Tool Contract and I/O Schemas**
Prompt instruction: Define strict argument and return formats for tools.
19. **Slide 19 - Post-Processing Pipeline Stages**
Prompt instruction: Normalize, validate, de-duplicate, and cite outputs.
20. **Slide 20 - Structured Output Enforcement**
Prompt instruction: Enforce JSON/table schema and reject malformed results.
21. **Slide 21 - Hallucination Risk Reduction via Tools**
Prompt instruction: Route numeric/factual claims through verifiable tool paths.
22. **Slide 22 - Tool Failure Handling**
Prompt instruction: Retry, timeout, fallback, and user-safe response strategy.
23. **Slide 23 - Observability for Tool-Augmented RAG**
Prompt instruction: Log tool calls, latencies, and postprocess rejection reasons.
24. **Slide 24 - Hands-On Lab: Tool-Integrated Retrieval Agent**
Prompt instruction: Add one tool and one post-processing validator to RAG app.
25. **Slide 25 - Debug Pattern: Tool Output Breaks Final Answer Schema**
Prompt instruction: Detect schema drift and repair with validation gate.
26. **Slide 26 - Fallback Path: External Tool Service Down**
Prompt instruction: Return retrieval-only answer with uncertainty notice and citations.
27. **Slide 27 - Readiness Gate for Agentic Retrieval Flows**
Prompt instruction: Confirm stable tool integration before moving to next module.
28. **Slide 28 - Transition to Agent-Assisted Retrieval**
Prompt instruction: Bridge deterministic tool flow to agent planning loops.
29. **Slide 29 - Day 7 Progress Snapshot**
Prompt instruction: Mark advanced retrieval and tool integration complete.
30. **Slide 30 - Hour 40 Recap**
Prompt instruction: Confirm robust tool-augmented retrieval pipeline readiness.

## Animation Prompt (Deck 20)

Create a 3Blue1Brown-style Manim animation (~30 seconds) titled **"HyDE Branching to Tool-Validated Output"**.
Scenes:
1. Query branches into baseline and HyDE retrieval paths.
2. Hybrid fusion and reranking select context.
3. Generator drafts answer and invokes tool when needed.
4. Post-processing enforces schema and citations.
5. Readiness gate confirms transition to agent-assisted retrieval.

## Presenter Pacing Notes

- Target `~2-4 min` per slide.
- Clip-ready slides: `5`, `17`, `25`.

## QA Checklist for This Deck

1. Slides count is exactly 30.
2. Hour boundary is exactly at slide 16.
3. Each slide centers one primary concept/action.
4. Hands-on fallback path is explicit in both hours.
5. Bottom micro-takeaway line present on all slides.

## Detailed Hands-On Plan (Execution Link)

For exact lab sequencing, checkpoints, expected outputs, and fallback paths, use:
`/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/16_day7_hands_on_runbook_detailed.md`
