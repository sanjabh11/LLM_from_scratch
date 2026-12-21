# Deck 17 - Hours 33-34 (30 Slides)

## Deck Metadata

- Deck ID: `Deck 17`
- Hours: `Hour 33 + Hour 34`
- Title: `RAG Input Stack: Ingestion, Chunking, Embeddings, and Vector DB Build`
- Slide count: `30` (15 per hour)
- Style: `3B1B-inspired`, data-flow visuals + indexing checkpoints
- Audience: `Beginner to early practitioner`

## Global Kimi Prompt (Deck-Level)

Create a premium 30-slide animated technical deck in 3Blue1Brown-inspired style titled **"RAG Input Stack: Ingestion, Chunking, Embeddings, and Vector DB Build"**.

Hard constraints:
1. Exactly 30 slides.
2. Slides 1-15 cover Hour 33, slides 16-30 cover Hour 34.
3. Keep retrieval pipeline claims tied to measurable indexing/retrieval outputs.
4. Include explicit hands-on fallback path for parser/index failures.
5. Add one bottom micro-takeaway line per slide.

Visual system:
- Background: `#0B1020` to `#0F172A`
- Text: `#E2E8F0`
- Accents: cyan `#22D3EE`, blue `#3B82F6`, violet `#8B5CF6`, green `#10B981`, amber `#F59E0B`, red `#EF4444`

## Slide-by-Slide Blueprint

### Hour 33 (Slides 1-15): Ingestion and Chunking Strategy

1. **Slide 1 - Hour 33 Mission: Convert Raw Documents into Retrieval Units**
Prompt instruction: Show source documents to chunked indexable units pipeline.
2. **Slide 2 - Source Document Taxonomy**
Prompt instruction: Classify PDFs, markdown, web pages, and structured records.
3. **Slide 3 - Ingestion Pipeline Stages**
Prompt instruction: Parse, normalize, clean, and metadata-enrich flow.
4. **Slide 4 - Text Extraction Pitfalls**
Prompt instruction: OCR noise, encoding issues, and layout loss examples.
5. **Slide 5 - Metadata Design Contract**
Prompt instruction: Attach source, section, timestamp, and version identifiers.
6. **Slide 6 - Chunking Objectives and Tradeoffs**
Prompt instruction: Balance context completeness with retrieval precision.
7. **Slide 7 - Chunking Strategies Compared**
Prompt instruction: Fixed-size, semantic, and recursive chunking side by side.
8. **Slide 8 - Overlap and Boundary Tuning**
Prompt instruction: Visualize overlap impact on recall and duplication.
9. **Slide 9 - Pre-Index Quality Checks**
Prompt instruction: Remove empty/noisy chunks and verify metadata consistency.
10. **Slide 10 - Chunk Preview and Audit Workflow**
Prompt instruction: Sample chunks and validate readability and coverage.
11. **Slide 11 - Ingestion Performance Monitoring**
Prompt instruction: Track parse speed, failure rate, and chunk counts.
12. **Slide 12 - Hands-On Plan: Build Chunking Pipeline**
Prompt instruction: Ingest sample corpus and export chunked dataset with metadata.
13. **Slide 13 - Debug Pattern: Broken PDF Parsing**
Prompt instruction: Detect parser failure class and apply fallback extractor.
14. **Slide 14 - Fallback Path: Unreliable Ingestion Library**
Prompt instruction: Use plain-text conversion and manual metadata enrichment.
15. **Slide 15 - Hour 33 Recap**
Prompt instruction: Summarize robust ingestion and chunking principles.

### Hour 34 (Slides 16-30): Embeddings and Vector Database Build

16. **Slide 16 - Hour 34 Mission: Build Searchable Semantic Index**
Prompt instruction: Show chunk embeddings flowing into vector store.
17. **Slide 17 - Embedding Model Selection Criteria**
Prompt instruction: Compare dimension, speed, quality, and cost tradeoffs.
18. **Slide 18 - Embedding Generation Workflow**
Prompt instruction: Batch encode chunks and persist vectors with metadata keys.
19. **Slide 19 - Vector Similarity Intuition**
Prompt instruction: Geometric nearest-neighbor retrieval in vector space.
20. **Slide 20 - Chroma DB Core Concepts**
Prompt instruction: Collections, IDs, metadata filters, and query pipeline.
21. **Slide 21 - Index Build and Persistence Steps**
Prompt instruction: Create collection, upsert vectors, and save index artifacts.
22. **Slide 22 - Retrieval Smoke Tests**
Prompt instruction: Query test prompts and inspect top-k relevance.
23. **Slide 23 - Basic Retrieval Metrics**
Prompt instruction: Track hit rate, precision@k, and latency baselines.
24. **Slide 24 - Hands-On Lab: End-to-End Chroma Build**
Prompt instruction: Build collection and run deterministic query benchmark.
25. **Slide 25 - Debug Pattern: Empty or Irrelevant Retrievals**
Prompt instruction: Check embedding mismatch, chunk quality, and query settings.
26. **Slide 26 - Fallback Path: Vector DB Dependency Failure**
Prompt instruction: Use in-memory nearest-neighbor search with same interfaces.
27. **Slide 27 - Readiness Gate: Move to Retrieval Tuning**
Prompt instruction: Validate index health before advanced RAG stages.
28. **Slide 28 - Transition to Retrieval Quality Module**
Prompt instruction: Bridge index baseline to ranking and tuning loop.
29. **Slide 29 - Day 6 Progress Snapshot**
Prompt instruction: Mark ingestion and vector index stages complete.
30. **Slide 30 - Hour 34 Recap**
Prompt instruction: Confirm embedding and vector DB pipeline readiness.

## Animation Prompt (Deck 17)

Create a 3Blue1Brown-style Manim animation (~30 seconds) titled **"Document Ingestion to Vector Retrieval"**.
Scenes:
1. Raw documents pass through parsing and chunking layers.
2. Chunks gain metadata and quality checks.
3. Embeddings map chunks into vector space.
4. Chroma index stores and serves nearest-neighbor results.
5. Retrieval smoke test and readiness gate complete.

## Presenter Pacing Notes

- Target `~2-4 min` per slide.
- Clip-ready slides: `7`, `19`, `25`.

## QA Checklist for This Deck

1. Slides count is exactly 30.
2. Hour boundary is exactly at slide 16.
3. Each slide centers one primary concept/action.
4. Hands-on fallback path is explicit in both hours.
5. Bottom micro-takeaway line present on all slides.

## Detailed Hands-On Plan (Execution Link)

For exact lab sequencing, checkpoints, expected outputs, and fallback paths, use:
`/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/14_day6_hands_on_runbook_detailed.md`
