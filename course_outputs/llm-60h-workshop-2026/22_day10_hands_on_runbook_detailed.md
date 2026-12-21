# Day 10 Hands-On Runbook (Hours 55-60)

## Scope

This runbook defines Day 10 implementation labs:
- Hour 55: engineer capstone kickoff and architecture lock.
- Hour 56: RAG build on custom docs.
- Hour 57: ReAct tools + scientist model integration.
- Hour 58: Ragas evaluation + security hardening.
- Hour 59: deployment with runtime checks.
- Hour 60: final demo, assessment, and retrospective.

## Global Day 10 Quality Gates

1. Every stage produces versioned artifacts with config hashes.
2. Must-pass scenarios are fixed before final integration.
3. Changes during final phase are minimal and traceable.
4. Fallback paths are pre-tested before live demo.
5. Final go/no-go requires quality, reliability, and security evidence.

## Hour 55 Lab: Capstone Kickoff and Architecture

- Objective: lock architecture and execution milestones.
- Primary path:
1. Confirm scope and target user outcomes.
2. Freeze architecture diagram and interfaces.
3. Define stage checkpoints and owners.
4. Validate starter scaffold health.
- Expected outputs:
- `h55_capstone_architecture.md`
- `h55_stage_plan.csv`
- Fallback path:
- If architecture is unstable, cut non-critical components and lock minimal baseline.

## Hour 56 Lab: Build RAG on Custom Docs

- Objective: build reproducible custom-doc RAG baseline.
- Primary path:
1. Ingest and index custom corpus.
2. Run retrieval and generation loop.
3. Capture baseline quality and latency.
4. Save traces and example outputs.
- Expected outputs:
- `h56_rag_baseline.json`
- `h56_rag_metrics.csv`
- Fallback path:
- If index build fails, load cached index and proceed with same query set.

## Hour 57 Lab: Agent + Scientist Integration

- Objective: integrate tools and model into orchestrated flow.
- Primary path:
1. Connect ReAct loop with scientist model route.
2. Validate tool schemas and state transitions.
3. Run integration scenarios with traces.
4. Capture failures and patch critical issues.
- Expected outputs:
- `h57_integration_traces.json`
- `h57_integration_issues.md`
- Fallback path:
- If planner is unstable, run deterministic retrieval + model path.

## Hour 58 Lab: Eval + Security Hardening

- Objective: verify quality and security before final deployment.
- Primary path:
1. Execute Ragas metrics on integrated outputs.
2. Run adversarial/security probe subset.
3. Apply top mitigations and retest.
4. Produce readiness scorecard.
- Expected outputs:
- `h58_quality_security_report.md`
- `h58_retest_deltas.csv`
- Fallback path:
- If tooling fails, use manual rubric/adversarial suites with structured scoring.

## Hour 59 Lab: Final Deployment

- Objective: deploy final stack and verify runtime health.
- Primary path:
1. Promote validated artifact bundle.
2. Run health, load-smoke, and safety checks.
3. Confirm observability and rollback path.
4. Capture deployment readiness snapshot.
- Expected outputs:
- `h59_deploy_checklist.md`
- `h59_runtime_smoke.csv`
- Fallback path:
- If production endpoint fails, switch to verified backup/local endpoint.

## Hour 60 Lab: Final Demo + Retrospective

- Objective: deliver final demo and close with evidence-backed assessment.
- Primary path:
1. Run final demo script on must-pass scenarios.
2. Present evidence board (metrics, traces, security outcomes).
3. Complete assessment rubric scoring.
4. Document retrospective and next-step backlog.
- Expected outputs:
- `h60_final_demo_log.md`
- `h60_assessment_scores.csv`
- `h60_retrospective.md`
- Fallback path:
- If live demo fails, present pre-validated outputs with transparent incident note.

## Debug Protocol

1. Capture issue with stage, trace id, and reproduction steps.
2. Classify layer: architecture, retrieval, agent, eval, security, deploy, or demo.
3. Apply minimal fix and rerun targeted must-pass scenario.
4. Run short regression subset to prevent new breakage.
5. Log outcome and residual risk status.

## Day 10 Completion Criteria

1. Final integrated system is deployed and reproducibly testable.
2. Quality and security evidence meet defined thresholds.
3. Demo and assessment artifacts are complete and traceable.
4. Retrospective includes concrete next iteration plan.
