# Deck 28 - Hours 55-56 (30 Slides)

## Deck Metadata

- Deck ID: `Deck 28`
- Hours: `Hour 55 + Hour 56`
- Title: `Engineer Capstone Kickoff and RAG Build`
- Slide count: `30` (15 per hour)
- Style: `3B1B-inspired`, capstone architecture maps + build checkpoints
- Audience: `Beginner to early practitioner`

## Global Kimi Prompt (Deck-Level)

Create a premium 30-slide animated technical deck in 3Blue1Brown-inspired style titled **"Engineer Capstone Kickoff and RAG Build"**.

Hard constraints:
1. Exactly 30 slides.
2. Slides 1-15 cover Hour 55, slides 16-30 cover Hour 56.
3. Keep capstone build claims tied to reproducible artifacts.
4. Include explicit hands-on fallback paths for RAG build blockers.
5. Add one bottom micro-takeaway line per slide.

Visual system:
- Background: `#0B1020` to `#0F172A`
- Text: `#E2E8F0`
- Accents: cyan `#22D3EE`, blue `#3B82F6`, violet `#8B5CF6`, green `#10B981`, amber `#F59E0B`, red `#EF4444`

## Slide-by-Slide Blueprint

### Hour 55 (Slides 1-15): Engineer Capstone Kickoff and Architecture

1. **Slide 1 - Hour 55 Mission: Launch Engineer Capstone with Clear Architecture**
Prompt instruction: Show full capstone path from ingestion to deployment and evaluation.
2. **Slide 2 - Capstone Problem and User Scope**
Prompt instruction: Define target users, tasks, and constraints for solution.
3. **Slide 3 - System Architecture Baseline**
Prompt instruction: Map UI, retriever, generator, and tool integration layers.
4. **Slide 4 - Data and Document Scope Lock**
Prompt instruction: Select corpus boundaries and document quality criteria.
5. **Slide 5 - RAG Component Selection Matrix**
Prompt instruction: Compare retriever, embedding, and model options.
6. **Slide 6 - Runtime and Cost Budget Planning**
Prompt instruction: Estimate resources for build, eval, and demo workload.
7. **Slide 7 - Security and Reliability Requirements**
Prompt instruction: Set guardrails and failure-handling requirements early.
8. **Slide 8 - Milestones and Acceptance Gates**
Prompt instruction: Define stage-wise success criteria and pass/fail gates.
9. **Slide 9 - Experiment Tracking Contract**
Prompt instruction: Standardize artifact IDs, config hashes, and logs.
10. **Slide 10 - Risk Register for Capstone Build**
Prompt instruction: List top integration and performance risks.
11. **Slide 11 - Team Workflow and Ownership Map**
Prompt instruction: Assign responsibilities across build, eval, and debug tracks.
12. **Slide 12 - Hands-On Plan: Architecture Setup Sprint**
Prompt instruction: Build starter scaffold and verify end-to-end skeleton.
13. **Slide 13 - Debug Pattern: Architecture Over-Complexity**
Prompt instruction: Detect unnecessary components and simplify flow.
14. **Slide 14 - Fallback Path: Missing Critical Dependency**
Prompt instruction: Replace with minimal baseline component to keep progress.
15. **Slide 15 - Hour 55 Recap**
Prompt instruction: Summarize kickoff decisions and architecture lock.

### Hour 56 (Slides 16-30): Build RAG on Custom Docs

16. **Slide 16 - Hour 56 Mission: Deliver Working RAG over Custom Corpus**
Prompt instruction: Show custom docs ingestion to answer generation pipeline.
17. **Slide 17 - Corpus Ingestion and Normalization**
Prompt instruction: Parse custom docs and attach metadata.
18. **Slide 18 - Chunking and Index Build for Capstone Data**
Prompt instruction: Produce chunked dataset and searchable vector index.
19. **Slide 19 - Retrieval Pipeline Assembly**
Prompt instruction: Query processing, top-k selection, and context packing flow.
20. **Slide 20 - Generation Prompt Contract for RAG**
Prompt instruction: Build consistent prompt template with citation constraints.
21. **Slide 21 - End-to-End Query Execution**
Prompt instruction: Execute scenario prompts and inspect retrieved evidence.
22. **Slide 22 - Initial Quality and Latency Checks**
Prompt instruction: Measure baseline relevance and response timings.
23. **Slide 23 - Failure Cases from Custom Corpus**
Prompt instruction: Highlight low-recall and stale-context examples.
24. **Slide 24 - Hands-On Lab: Custom RAG Build Notebook**
Prompt instruction: Build complete RAG loop and export baseline report.
25. **Slide 25 - Debug Pattern: Good Retrieval, Weak Synthesis**
Prompt instruction: Tune context ordering and answer prompt constraints.
26. **Slide 26 - Fallback Path: Index Build Instability**
Prompt instruction: Use cached index snapshot and continue evaluation.
27. **Slide 27 - Readiness Gate for Agent Integration**
Prompt instruction: Confirm stable RAG baseline before tool/agent step.
28. **Slide 28 - Transition to ReAct + Scientist Integration**
Prompt instruction: Bridge RAG baseline into agent-enabled workflow.
29. **Slide 29 - Day 10 Progress Snapshot**
Prompt instruction: Mark kickoff and RAG build milestones complete.
30. **Slide 30 - Hour 56 Recap**
Prompt instruction: Confirm custom-doc RAG baseline readiness.

## Animation Prompt (Deck 28)

Create a 3Blue1Brown-style Manim animation (~30 seconds) titled **"Capstone Architecture Lock to Custom RAG Baseline"**.
Scenes:
1. Capstone architecture and milestone gates are established.
2. Custom docs flow through ingestion, chunking, and indexing.
3. Retrieval context feeds generation prompt.
4. Baseline quality and latency board is produced.
5. Readiness gate advances to agent integration stage.

## Presenter Pacing Notes

- Target `~2-4 min` per slide.
- Clip-ready slides: `3`, `19`, `25`.

## QA Checklist for This Deck

1. Slides count is exactly 30.
2. Hour boundary is exactly at slide 16.
3. Each slide centers one primary concept/action.
4. Hands-on fallback path is explicit in both hours.
5. Bottom micro-takeaway line present on all slides.

## Detailed Hands-On Plan (Execution Link)

For exact lab sequencing, checkpoints, expected outputs, and fallback paths, use:
`/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/22_day10_hands_on_runbook_detailed.md`
