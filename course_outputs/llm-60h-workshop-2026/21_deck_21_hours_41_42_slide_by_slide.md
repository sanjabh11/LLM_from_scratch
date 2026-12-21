# Deck 21 - Hours 41-42 (30 Slides)

## Deck Metadata

- Deck ID: `Deck 21`
- Hours: `Hour 41 + Hour 42`
- Title: `Agent-Assisted Retrieval and Evaluation Drills`
- Slide count: `30` (15 per hour)
- Style: `3B1B-inspired`, agent loop maps + remediation boards
- Audience: `Beginner to early practitioner`

## Global Kimi Prompt (Deck-Level)

Create a premium 30-slide animated technical deck in 3Blue1Brown-inspired style titled **"Agent-Assisted Retrieval and Evaluation Drills"**.

Hard constraints:
1. Exactly 30 slides.
2. Slides 1-15 cover Hour 41, slides 16-30 cover Hour 42.
3. Keep agent performance claims testable with fixed evaluation drills.
4. Include explicit hands-on fallback paths for agent loop instability.
5. Add one bottom micro-takeaway line per slide.

Visual system:
- Background: `#0B1020` to `#0F172A`
- Text: `#E2E8F0`
- Accents: cyan `#22D3EE`, blue `#3B82F6`, violet `#8B5CF6`, green `#10B981`, amber `#F59E0B`, red `#EF4444`

## Slide-by-Slide Blueprint

### Hour 41 (Slides 1-15): Agent-Assisted Retrieval Flows

1. **Slide 1 - Hour 41 Mission: Add Planning to Retrieval Workflows**
Prompt instruction: Show agent planning loop around retrieval and tool usage.
2. **Slide 2 - Deterministic Pipeline vs Agentic Pipeline**
Prompt instruction: Compare fixed flow against adaptive planning behavior.
3. **Slide 3 - Agent Loop Anatomy**
Prompt instruction: Plan, act, observe, reflect, and finalize stages.
4. **Slide 4 - Retrieval-First Planning Strategy**
Prompt instruction: Agent decides when to retrieve, reretrieve, or stop.
5. **Slide 5 - Multi-Step Query Decomposition**
Prompt instruction: Break complex user question into sub-queries.
6. **Slide 6 - Tool and Retriever Coordination**
Prompt instruction: Route steps between retriever, tools, and synthesis model.
7. **Slide 7 - Memory and State Tracking**
Prompt instruction: Track intermediate findings and citation provenance.
8. **Slide 8 - Loop Termination Criteria**
Prompt instruction: Define stop conditions to avoid infinite reasoning loops.
9. **Slide 9 - Guardrails for Agent Actions**
Prompt instruction: Restrict tool scope and enforce safe action policies.
10. **Slide 10 - Latency and Cost Controls in Agent Loops**
Prompt instruction: Budget planning for multi-step execution.
11. **Slide 11 - Agent Failure Modes**
Prompt instruction: Looping, irrelevant actions, and tool misuse patterns.
12. **Slide 12 - Hands-On Plan: Build Retrieval Agent Loop**
Prompt instruction: Implement simple planner with capped iterations.
13. **Slide 13 - Debug Pattern: Agent Over-Planning**
Prompt instruction: Detect unnecessary steps and tune stop thresholds.
14. **Slide 14 - Fallback Path: Agent Planner Unstable**
Prompt instruction: Revert to deterministic retrieval chain with tool hooks.
15. **Slide 15 - Hour 41 Recap**
Prompt instruction: Summarize controllable agent-assisted retrieval design.

### Hour 42 (Slides 16-30): Evaluation Drills and Remediation

16. **Slide 16 - Hour 42 Mission: Stress-Test and Improve Agent Retrieval**
Prompt instruction: Show drill cycle from scenario test to remediation.
17. **Slide 17 - Evaluation Drill Set Design**
Prompt instruction: Create scenario bank with known expected evidence.
18. **Slide 18 - Drill Metrics and Scoring Rubric**
Prompt instruction: Track success rate, step efficiency, and grounding quality.
19. **Slide 19 - Running Baseline Agent Drill**
Prompt instruction: Execute baseline scenarios and log action traces.
20. **Slide 20 - Failure Trace Analysis**
Prompt instruction: Map failed outcomes to specific loop steps.
21. **Slide 21 - Remediation Strategy Matrix**
Prompt instruction: Match each failure class to targeted fixes.
22. **Slide 22 - Post-Fix Drill Re-Run**
Prompt instruction: Re-evaluate with same scenarios and compare deltas.
23. **Slide 23 - Regression Guardrails**
Prompt instruction: Prevent fixes from harming previously passing scenarios.
24. **Slide 24 - Hands-On Lab: Agent Drill Notebook**
Prompt instruction: Run drills, apply one fix, and produce before/after report.
25. **Slide 25 - Debug Pattern: Hidden Tool Errors in Agent Trace**
Prompt instruction: Surface silent tool failures and enforce explicit trace checks.
26. **Slide 26 - Fallback Path: Agent Framework Library Breakage**
Prompt instruction: Execute scripted multi-step chain with equivalent logging fields.
27. **Slide 27 - Readiness Gate for Day 8 Agent Patterns**
Prompt instruction: Confirm stability and evaluation rigor before progression.
28. **Slide 28 - Transition to Agent Design Patterns Module**
Prompt instruction: Bridge drill insights into structured agent frameworks.
29. **Slide 29 - Day 7 Completion Snapshot**
Prompt instruction: Mark RAG, advanced retrieval, and agent drills complete.
30. **Slide 30 - Hour 42 Recap**
Prompt instruction: Confirm evaluated and debuggable agent retrieval readiness.

## Animation Prompt (Deck 21)

Create a 3Blue1Brown-style Manim animation (~30 seconds) titled **"Agent Retrieval Loop to Drill-Based Remediation"**.
Scenes:
1. Agent plan-act-observe loop controls retrieval actions.
2. Tool/retriever traces accumulate evidence state.
3. Evaluation drills reveal failure classes.
4. Remediation matrix applies targeted fixes.
5. Post-fix gate confirms readiness for next module.

## Presenter Pacing Notes

- Target `~2-4 min` per slide.
- Clip-ready slides: `3`, `18`, `24`.

## QA Checklist for This Deck

1. Slides count is exactly 30.
2. Hour boundary is exactly at slide 16.
3. Each slide centers one primary concept/action.
4. Hands-on fallback path is explicit in both hours.
5. Bottom micro-takeaway line present on all slides.

## Detailed Hands-On Plan (Execution Link)

For exact lab sequencing, checkpoints, expected outputs, and fallback paths, use:
`/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/16_day7_hands_on_runbook_detailed.md`
