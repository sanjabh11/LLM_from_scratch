# Day 7 Hands-On Runbook (Hours 37-42)

## Scope

This runbook defines Day 7 implementation labs:
- Hour 37: core RAG pipeline construction.
- Hour 38: Ragas evaluation baseline.
- Hour 39: advanced retrieval (HyDE/hybrid).
- Hour 40: tools and post-processing integration.
- Hour 41: agent-assisted retrieval loops.
- Hour 42: evaluation drills and remediation.

## Global Day 7 Quality Gates

1. Fixed scenario/query sets for all comparative runs.
2. Stage outputs saved with config hash and timestamp.
3. One-variable changes only during tuning/remediation.
4. Fallback mode must preserve comparable output schema.
5. Readiness gate required before advancing to Day 8.

## Hour 37 Lab: Core RAG Build

- Objective: assemble deterministic retrieve-then-generate pipeline.
- Primary path:
1. Load vector index and retriever.
2. Build prompt assembly with citations.
3. Run fixed query set and store outputs.
4. Validate answer format and source links.
- Expected outputs:
- `h37_rag_outputs.json`
- `h37_rag_trace.md`
- Fallback path:
- If retriever endpoint fails, use cached top-k contexts with same generator template.

## Hour 38 Lab: Ragas Baseline

- Objective: establish quantitative RAG baseline.
- Primary path:
1. Prepare eval dataset (query, reference, contexts).
2. Run Ragas metrics suite.
3. Save metric artifacts and per-example scores.
4. Build error buckets from weak examples.
- Expected outputs:
- `h38_ragas_scores.csv`
- `h38_ragas_summary.md`
- Fallback path:
- If Ragas dependency fails, run manual rubric scoring on fixed sample set.

## Hour 39 Lab: Advanced Retrieval Benchmark

- Objective: compare baseline, HyDE, and hybrid retrieval.
- Primary path:
1. Implement HyDE branch and hybrid merge branch.
2. Run same query set for each variant.
3. Compare recall/precision and latency metrics.
4. Select best retrieval configuration.
- Expected outputs:
- `h39_retrieval_variants.csv`
- `h39_best_config.json`
- Fallback path:
- If HyDE generation is unstable, replace with deterministic query expansion templates.

## Hour 40 Lab: Tool + Post-Processing Integration

- Objective: add one tool and one strict postprocess validator.
- Primary path:
1. Integrate tool invocation layer with schema validation.
2. Add output postprocess checks (JSON/citation enforcement).
3. Run controlled task set and inspect tool traces.
4. Save failure handling outcomes.
- Expected outputs:
- `h40_tool_traces.json`
- `h40_postprocess_report.md`
- Fallback path:
- If tool service is down, run retrieval-only response mode with uncertainty note.

## Hour 41 Lab: Agent-Assisted Retrieval Loop

- Objective: implement bounded plan-act-observe retrieval agent.
- Primary path:
1. Build simple planner with max-step cap.
2. Execute complex multi-hop queries.
3. Capture step traces and final answer quality.
4. Analyze loop efficiency.
- Expected outputs:
- `h41_agent_traces.json`
- `h41_agent_efficiency.csv`
- Fallback path:
- If planner framework fails, execute scripted multi-step chain with same trace schema.

## Hour 42 Lab: Drill-Based Remediation

- Objective: run failure drills and apply targeted fixes.
- Primary path:
1. Execute scenario drill set and record failures.
2. Map failures to remediation matrix.
3. Apply one fix per failure class.
4. Re-run drills and compare deltas.
- Expected outputs:
- `h42_drill_results_before_after.csv`
- `h42_remediation_log.md`
- `h42_day7_readiness.md`
- Fallback path:
- If agent loop remains unstable, switch to deterministic retrieval chain for critical scenarios.

## Debug Protocol

1. Capture symptom, stage ID, and failing artifact.
2. Classify root-cause layer: retrieval, prompt, tool, agent, or metric.
3. Apply minimal patch and rerun smallest affected scenario subset.
4. Verify metric and trace improvements before accepting patch.
5. Record remediation decision and residual risks.

## Day 7 Completion Criteria

1. Core RAG and Ragas baseline artifacts are reproducible.
2. Advanced retrieval and tool integration show measured outcomes.
3. Agent retrieval loop has bounded steps and trace quality controls.
4. Drill-based remediation report confirms readiness for Day 8.
