# Deck 29 - Hours 57-58 (30 Slides)

## Deck Metadata

- Deck ID: `Deck 29`
- Hours: `Hour 57 + Hour 58`
- Title: `Agent/Scientist Integration with Evaluation and Security Hardening`
- Slide count: `30` (15 per hour)
- Style: `3B1B-inspired`, integration pathways + evidence gates
- Audience: `Beginner to early practitioner`

## Global Kimi Prompt (Deck-Level)

Create a premium 30-slide animated technical deck in 3Blue1Brown-inspired style titled **"Agent/Scientist Integration with Evaluation and Security Hardening"**.

Hard constraints:
1. Exactly 30 slides.
2. Slides 1-15 cover Hour 57, slides 16-30 cover Hour 58.
3. Keep integration and hardening claims tied to test evidence.
4. Include explicit hands-on fallback paths for integration/security failures.
5. Add one bottom micro-takeaway line per slide.

Visual system:
- Background: `#0B1020` to `#0F172A`
- Text: `#E2E8F0`
- Accents: cyan `#22D3EE`, blue `#3B82F6`, violet `#8B5CF6`, green `#10B981`, amber `#F59E0B`, red `#EF4444`

## Slide-by-Slide Blueprint

### Hour 57 (Slides 1-15): Agent + Scientist Model Integration

1. **Slide 1 - Hour 57 Mission: Integrate Agent Tools with Scientist Model Output**
Prompt instruction: Show combined RAG-agent-scientist architecture.
2. **Slide 2 - Integration Boundaries and Contracts**
Prompt instruction: Define interface contracts between model, retriever, and tools.
3. **Slide 3 - Scientist Model Capability Mapping**
Prompt instruction: Identify strengths to expose in agent orchestration.
4. **Slide 4 - ReAct Tool Routing with Domain Model**
Prompt instruction: Route sub-tasks to tools and scientist model selectively.
5. **Slide 5 - Context and State Synchronization**
Prompt instruction: Keep retrieval evidence and agent state aligned.
6. **Slide 6 - Multi-Step Workflow Orchestration**
Prompt instruction: Plan-execute-validate loop with citations.
7. **Slide 7 - Output Normalization and Schema Enforcement**
Prompt instruction: Standardize integrated outputs for downstream use.
8. **Slide 8 - Integration Performance Considerations**
Prompt instruction: Analyze added latency and cost from orchestration.
9. **Slide 9 - Failure Modes in Cross-Component Integration**
Prompt instruction: Trace contract mismatch and state drift issues.
10. **Slide 10 - Observability Across Integrated Stack**
Prompt instruction: Correlate logs across retriever, model, and tool calls.
11. **Slide 11 - Baseline Integration Test Suite**
Prompt instruction: Define must-pass scenarios for integrated pipeline.
12. **Slide 12 - Hands-On Plan: Integration Build Sprint**
Prompt instruction: Connect components and run scenario-based trace validation.
13. **Slide 13 - Debug Pattern: Tool Output Breaks Model Flow**
Prompt instruction: Detect schema mismatch and enforce validators.
14. **Slide 14 - Fallback Path: Agent Integration Unstable**
Prompt instruction: Run deterministic RAG + model flow without planner.
15. **Slide 15 - Hour 57 Recap**
Prompt instruction: Summarize stable integration principles and checks.

### Hour 58 (Slides 16-30): Evaluation with Ragas + Security Hardening

16. **Slide 16 - Hour 58 Mission: Verify Quality and Security Before Final Deploy**
Prompt instruction: Show combined eval and hardening loop for integrated stack.
17. **Slide 17 - Integrated Evaluation Dataset and Scenario Set**
Prompt instruction: Build test set covering retrieval, reasoning, and tool usage.
18. **Slide 18 - Ragas Metrics for Integrated Pipeline**
Prompt instruction: Compute quality metrics on agent-assisted outputs.
19. **Slide 19 - Security Test Focus Areas**
Prompt instruction: Probe injection, tool abuse, and data leakage paths.
20. **Slide 20 - Baseline Eval + Security Run**
Prompt instruction: Execute initial pass and capture findings.
21. **Slide 21 - Findings Correlation Matrix**
Prompt instruction: Link quality regressions to security/logic issues.
22. **Slide 22 - Mitigation Action Plan**
Prompt instruction: Prioritize fixes with impact and implementation cost.
23. **Slide 23 - Re-Test and Evidence Consolidation**
Prompt instruction: Re-run key probes/metrics and compare deltas.
24. **Slide 24 - Hands-On Lab: Eval + Hardening Notebook**
Prompt instruction: Run full quality/security loop and produce decision report.
25. **Slide 25 - Debug Pattern: Security Fix Hurts Quality**
Prompt instruction: Tune controls with minimal impact and validate tradeoffs.
26. **Slide 26 - Fallback Path: Security Tooling Unavailable**
Prompt instruction: Use manual adversarial scenarios with strict scoring rubric.
27. **Slide 27 - Readiness Gate for Final Deployment**
Prompt instruction: Require pass on quality, security, and reliability thresholds.
28. **Slide 28 - Transition to Final Demo and Retrospective**
Prompt instruction: Bridge verified system to Day 10 final delivery.
29. **Slide 29 - Day 10 Progress Snapshot**
Prompt instruction: Mark integration and hardening milestones complete.
30. **Slide 30 - Hour 58 Recap**
Prompt instruction: Confirm deployment-ready integrated stack status.

## Animation Prompt (Deck 29)

Create a 3Blue1Brown-style Manim animation (~30 seconds) titled **"Integration Flow to Quality-Security Evidence Gate"**.
Scenes:
1. Agent, retriever, tools, and scientist model integrate into one loop.
2. Trace logs and schema checks validate orchestration.
3. Ragas and security probes run on integrated outputs.
4. Mitigation actions and re-tests improve system scores.
5. Final gate approves progression to deployment/demo.

## Presenter Pacing Notes

- Target `~2-4 min` per slide.
- Clip-ready slides: `4`, `18`, `25`.

## QA Checklist for This Deck

1. Slides count is exactly 30.
2. Hour boundary is exactly at slide 16.
3. Each slide centers one primary concept/action.
4. Hands-on fallback path is explicit in both hours.
5. Bottom micro-takeaway line present on all slides.

## Detailed Hands-On Plan (Execution Link)

For exact lab sequencing, checkpoints, expected outputs, and fallback paths, use:
`/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/22_day10_hands_on_runbook_detailed.md`
