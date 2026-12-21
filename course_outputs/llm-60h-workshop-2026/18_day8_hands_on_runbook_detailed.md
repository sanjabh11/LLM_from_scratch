# Day 8 Hands-On Runbook (Hours 43-48)

## Scope

This runbook defines Day 8 implementation labs:
- Hour 43: agent design pattern selection.
- Hour 44: simple ReAct agent build.
- Hour 45: inference optimization baseline.
- Hour 46: vLLM profiling and tuning.
- Hour 47: Gradio deployment.
- Hour 48: debug and hardening drills.

## Global Day 8 Quality Gates

1. Fixed scenario and load sets used for comparisons.
2. Config hash, runtime metrics, and trace logs stored per run.
3. One-variable-at-a-time tuning and patching policy.
4. Fallback mode must preserve comparable interface contracts.
5. Hardening gate must pass before Day 9 progression.

## Hour 43 Lab: Agent Pattern Selection

- Objective: choose architecture pattern per scenario.
- Primary path:
1. Define scenario requirements and constraints.
2. Score ReAct/planner/graph options on complexity and risk.
3. Select pattern and document rationale.
4. Build minimal architecture sketch.
- Expected outputs:
- `h43_pattern_matrix.csv`
- `h43_pattern_decision.md`
- Fallback path:
- If framework assumptions fail, choose deterministic orchestrator baseline.

## Hour 44 Lab: ReAct Agent Build

- Objective: implement bounded ReAct loop with traceability.
- Primary path:
1. Define prompt template and step cap.
2. Register one or two tools with strict schemas.
3. Execute scenario suite and capture traces.
4. Validate final answer grounding and loop behavior.
- Expected outputs:
- `h44_react_traces.json`
- `h44_react_validation.md`
- Fallback path:
- If tools fail, run retrieval-only reasoning mode with explicit uncertainty.

## Hour 45 Lab: Inference Optimization Baseline

- Objective: capture initial performance profile.
- Primary path:
1. Run load set on baseline inference runtime.
2. Measure TTFT, tokens/sec, p95 latency, and utilization.
3. Identify top bottlenecks.
4. Save profiling artifacts.
- Expected outputs:
- `h45_inference_baseline.csv`
- `h45_bottleneck_report.md`
- Fallback path:
- If GPU unavailable, run reduced CPU profile with same metric schema.

## Hour 46 Lab: vLLM Profiling Sprint

- Objective: improve performance with controlled vLLM tuning.
- Primary path:
1. Launch vLLM runtime and run baseline load.
2. Tune one knob per iteration (batch/scheduler/token limits).
3. Compare deltas and pick best configuration.
4. Record stability observations.
- Expected outputs:
- `h46_vllm_tuning.csv`
- `h46_vllm_best_config.json`
- Fallback path:
- If vLLM fails, run equivalent profiling against baseline serving stack.

## Hour 47 Lab: Gradio Deployment

- Objective: deploy user-facing app connected to model runtime.
- Primary path:
1. Build Gradio interface and handler pipeline.
2. Integrate model endpoint and streaming responses.
3. Run demo scenario pack.
4. Capture deployment baseline metrics.
- Expected outputs:
- `h47_gradio_app_notes.md`
- `h47_demo_results.json`
- Fallback path:
- If backend unavailable, run mock/local backend with identical UI contract.

## Hour 48 Lab: Hardening Drill

- Objective: stress-test deployment and add reliability safeguards.
- Primary path:
1. Run controlled failure injections (timeouts, bad inputs, service drops).
2. Apply mitigations (retry, validation, degraded mode).
3. Re-run regression scenario pack.
4. Build Day 8 readiness report.
- Expected outputs:
- `h48_hardening_log.md`
- `h48_regression_results.csv`
- `h48_day8_readiness.md`
- Fallback path:
- If full monitoring stack fails, use lightweight local logs and metric snapshots.

## Debug Protocol

1. Capture symptom with stage and trace ID.
2. Classify root cause: agent, inference, deployment, or guardrail layer.
3. Apply minimal change and rerun focused subset.
4. Verify no regressions on fixed critical scenarios.
5. Document fix and residual risk.

## Day 8 Completion Criteria

1. ReAct workflow is stable with bounded loop traces.
2. Inference profiling yields a documented best-known runtime config.
3. Gradio deployment passes demo and reliability checks.
4. Hardening report confirms readiness for Day 9 infra modules.
