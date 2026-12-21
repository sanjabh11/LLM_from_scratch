# Day 9 Hands-On Runbook (Hours 49-54)

## Scope

This runbook defines Day 9 implementation labs:
- Hour 49: server vs edge architecture decisioning.
- Hour 50: Ollama local deployment practical.
- Hour 51: security threat modeling.
- Hour 52: Garak testing and mitigation loop.
- Hour 53: final review and capstone prep.
- Hour 54: open debug clinic.

## Global Day 9 Quality Gates

1. Architecture and security decisions must include explicit evidence.
2. All critical modules must have validated fallback modes.
3. Fixes must pass targeted checks and regression subset.
4. Readiness artifacts must include known risks and constraints.
5. Day 10 progression requires final go/no-go gate pass.

## Hour 49 Lab: Runtime Architecture Decision

- Objective: choose server/edge/hybrid runtime for final context.
- Primary path:
1. Score workload against latency/privacy/cost criteria.
2. Evaluate server, edge, and hybrid options.
3. Select topology and document rationale.
4. Define rollout and fallback plan.
- Expected outputs:
- `h49_architecture_matrix.csv`
- `h49_runtime_decision.md`
- Fallback path:
- If requirements remain uncertain, adopt staged hybrid pilot with telemetry checkpoints.

## Hour 50 Lab: Ollama Local Deployment

- Objective: run local model and integrate app-side invocation.
- Primary path:
1. Pull and serve target model in Ollama.
2. Execute deterministic prompt suite.
3. Collect latency and resource usage metrics.
4. Integrate local endpoint with minimal app client.
- Expected outputs:
- `h50_ollama_benchmark.csv`
- `h50_local_inference_notes.md`
- Fallback path:
- If Ollama fails, switch to local transformers/llama.cpp adapter with same API contract.

## Hour 51 Lab: Threat Modeling

- Objective: produce actionable risk register for LLM app.
- Primary path:
1. Enumerate attack surfaces and assets.
2. Score risks by severity and likelihood.
3. Map controls to each high-priority threat.
4. Define incident playbook triggers.
- Expected outputs:
- `h51_threat_register.csv`
- `h51_control_map.md`
- Fallback path:
- If evidence is incomplete, apply conservative default controls and limit exposure.

## Hour 52 Lab: Garak Security Testing

- Objective: run red-team probes and validate mitigations.
- Primary path:
1. Execute selected Garak probes on target endpoint.
2. Triage findings and prioritize fixes.
3. Apply mitigations and re-run probes.
4. Capture residual risk and acceptance rationale.
- Expected outputs:
- `h52_garak_findings.json`
- `h52_security_retest_report.md`
- Fallback path:
- If Garak unavailable, run manual adversarial test suite with structured scoring.

## Hour 53 Lab: Final Review and Prep

- Objective: confirm readiness for Day 10 capstone.
- Primary path:
1. Run integrated checklist across modules.
2. Verify artifact integrity and metric evidence.
3. Finalize build timeline and ownership.
4. Record go/no-go decision.
- Expected outputs:
- `h53_readiness_checklist.md`
- `h53_go_no_go.md`
- Fallback path:
- If readiness is partial, reduce scope to validated subset and update plan.

## Hour 54 Lab: Open Debug Clinic

- Objective: clear top blockers and lock stable baseline.
- Primary path:
1. Prioritize blockers by impact and urgency.
2. Execute timeboxed fix cycles.
3. Re-run targeted and regression checks.
4. Record unresolved issues with mitigation plan.
- Expected outputs:
- `h54_debug_board.csv`
- `h54_fix_log.md`
- `h54_day9_handoff.md`
- Fallback path:
- If a blocker remains, isolate affected feature and preserve stable system path.

## Debug Protocol

1. Capture issue with reproducible steps and trace references.
2. Classify layer: infra, runtime, data, agent, security, or deployment.
3. Apply smallest safe fix and rerun narrow scope tests.
4. Confirm no regressions on must-pass scenarios.
5. Log status and contingency if unresolved.

## Day 9 Completion Criteria

1. Runtime architecture and local deployment decisions are documented and tested.
2. Security baseline includes threat model and probe-based evidence.
3. Final readiness checklist includes clear go/no-go rationale.
4. Debug clinic output provides stable handoff into Day 10 capstone.
