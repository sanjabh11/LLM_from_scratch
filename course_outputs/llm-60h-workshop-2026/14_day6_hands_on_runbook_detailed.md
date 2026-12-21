# Day 6 Hands-On Runbook (Hours 31-36)

## Scope

This runbook defines Day 6 execution labs:
- Hour 31: API integration and runtime controls.
- Hour 32: zero-shot/few-shot/ReAct prompting.
- Hour 33: ingestion and chunking pipeline.
- Hour 34: embeddings and vector DB build.
- Hour 35: retrieval tuning experiments.
- Hour 36: debug and reinforcement drills.

## Global Day 6 Quality Gates

1. Fixed prompt/query sets are used for all comparisons.
2. Every experiment logs config hash, runtime stats, and outputs.
3. Changes are one-variable-at-a-time during tuning.
4. Each hour has a defined fallback execution mode.
5. Readiness gate must pass before moving to Day 7.

## Hour 31 Lab: API Client + Observability

- Objective: build robust API client with retries and logging.
- Primary path:
1. Configure API credentials and endpoint settings.
2. Implement client with timeout, retry, and backoff.
3. Run deterministic prompt set and log latency/tokens/errors.
4. Save baseline report.
- Expected outputs:
- `h31_api_runs.json`
- `h31_api_observability.md`
- Fallback path:
- If provider is unavailable, switch to local model or cached response fixture mode.

## Hour 32 Lab: Prompt Pattern Matrix

- Objective: compare zero-shot, few-shot, and ReAct prompt variants.
- Primary path:
1. Define common task set and output schema.
2. Execute three prompt families on same tasks.
3. Score format accuracy, correctness, and latency.
4. Select best prompt policy.
- Expected outputs:
- `h32_prompt_matrix.csv`
- `h32_prompt_policy.md`
- Fallback path:
- If tool integration fails, run reasoning-only template with manual observation step.

## Hour 33 Lab: Ingestion + Chunking Build

- Objective: convert raw docs into validated chunks.
- Primary path:
1. Parse source corpus and normalize text.
2. Apply chunking with overlap and metadata tags.
3. Run chunk quality checks and sample audit.
4. Save chunk dataset artifact.
- Expected outputs:
- `h33_chunks.json`
- `h33_chunk_quality_report.md`
- Fallback path:
- If parser fails on formats, use plain-text conversion and manual metadata fill.

## Hour 34 Lab: Embeddings + Chroma Index

- Objective: build vector index and run smoke retrieval tests.
- Primary path:
1. Generate embeddings for chunk dataset.
2. Create Chroma collection and upsert vectors.
3. Execute fixed query benchmark.
4. Save retrieval baseline metrics.
- Expected outputs:
- `h34_index_manifest.json`
- `h34_retrieval_baseline.csv`
- Fallback path:
- If vector DB dependency fails, run in-memory nearest-neighbor baseline.

## Hour 35 Lab: Retrieval Tuning Sprint

- Objective: improve retrieval quality with controlled tuning.
- Primary path:
1. Run baseline metrics (recall@k, MRR, latency).
2. Tune one parameter per run (k, filters, rerank).
3. Compare deltas and select tuned configuration.
4. Save tuning log and final config.
- Expected outputs:
- `h35_tuning_log.csv`
- `h35_best_retrieval_config.json`
- Fallback path:
- If re-ranker unavailable, apply deterministic heuristic reranking.

## Hour 36 Lab: Debug Drill + Reinforcement

- Objective: stress-test and harden Day 6 pipeline.
- Primary path:
1. Execute failure scenarios: empty results, irrelevant hits, latency spikes.
2. Run triage and apply minimal-fix remediation.
3. Re-run baseline benchmark to confirm recovery.
4. Document root causes and guardrails.
- Expected outputs:
- `h36_debug_cases.md`
- `h36_postfix_metrics.csv`
- `h36_day6_readiness.md`
- Fallback path:
- If index is unstable, load cached snapshot and run reduced query set.

## Debug Protocol

1. Record exact failure symptom and step ID.
2. Classify failure layer: API, prompt, ingestion, index, retrieval, or metrics.
3. Apply smallest fix and rerun minimal reproducible subset.
4. Confirm expected output schema and metric recovery.
5. Log decision and update guardrail checklist.

## Day 6 Completion Criteria

1. API and prompting baseline runs are reproducible.
2. Ingestion + vector index pipeline passes smoke tests.
3. Retrieval tuning shows documented metric improvement or justified limit.
4. Debug drill report includes resolved failures and remaining risks.
