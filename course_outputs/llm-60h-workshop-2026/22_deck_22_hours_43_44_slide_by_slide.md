# Deck 22 - Hours 43-44 (30 Slides)

## Deck Metadata

- Deck ID: `Deck 22`
- Hours: `Hour 43 + Hour 44`
- Title: `Agent Design Patterns and ReAct Build Workflow`
- Slide count: `30` (15 per hour)
- Style: `3B1B-inspired`, agent architecture maps + execution traces
- Audience: `Beginner to early practitioner`

## Global Kimi Prompt (Deck-Level)

Create a premium 30-slide animated technical deck in 3Blue1Brown-inspired style titled **"Agent Design Patterns and ReAct Build Workflow"**.

Hard constraints:
1. Exactly 30 slides.
2. Slides 1-15 cover Hour 43, slides 16-30 cover Hour 44.
3. Keep design-pattern claims tied to reproducible execution traces.
4. Include explicit hands-on fallback paths for framework/tooling failures.
5. Add one bottom micro-takeaway line per slide.

Visual system:
- Background: `#0B1020` to `#0F172A`
- Text: `#E2E8F0`
- Accents: cyan `#22D3EE`, blue `#3B82F6`, violet `#8B5CF6`, green `#10B981`, amber `#F59E0B`, red `#EF4444`

## Slide-by-Slide Blueprint

### Hour 43 (Slides 1-15): Agent Design Patterns

1. **Slide 1 - Hour 43 Mission: Choose the Right Agent Pattern**
Prompt instruction: Show pattern selection map by task complexity and risk.
2. **Slide 2 - Agent Pattern Taxonomy**
Prompt instruction: Compare ReAct, planner-executor, graph, and crew-style patterns.
3. **Slide 3 - ReAct Core Loop Refresher**
Prompt instruction: Reason-act-observe iteration with bounded steps.
4. **Slide 4 - Planner-Executor Separation**
Prompt instruction: Split global planning from tool execution responsibilities.
5. **Slide 5 - Graph-Based Agent Flows**
Prompt instruction: Node/edge state transitions with explicit retry branches.
6. **Slide 6 - Multi-Agent Collaboration Intuition**
Prompt instruction: Role-based agents exchanging structured messages.
7. **Slide 7 - State and Memory Design**
Prompt instruction: Short-term traces and long-term memory boundaries.
8. **Slide 8 - Tool Routing Policies**
Prompt instruction: Decide tool calls via intent and confidence thresholds.
9. **Slide 9 - Guardrails and Safety Policies**
Prompt instruction: Restrict actions, schemas, and external side effects.
10. **Slide 10 - Latency and Cost Budgets per Pattern**
Prompt instruction: Compare expected token and step costs across designs.
11. **Slide 11 - Failure Modes by Pattern**
Prompt instruction: Looping, tool misuse, dead-ends, and planner drift.
12. **Slide 12 - Hands-On Plan: Pattern Selection Exercise**
Prompt instruction: Map three scenarios to best-fit agent architecture.
13. **Slide 13 - Debug Pattern: Pattern-Task Misalignment**
Prompt instruction: Detect over-engineering or underpowered orchestration.
14. **Slide 14 - Fallback Path: Agent Framework Library Instability**
Prompt instruction: Use deterministic scripted orchestration with same contracts.
15. **Slide 15 - Hour 43 Recap**
Prompt instruction: Summarize practical pattern selection heuristics.

### Hour 44 (Slides 16-30): Build a Simple ReAct Agent

16. **Slide 16 - Hour 44 Mission: Implement a Production-Safe ReAct Agent**
Prompt instruction: Show full build path from prompt template to trace logs.
17. **Slide 17 - ReAct Prompt Template Contract**
Prompt instruction: Define thought/action/observation format and stop rules.
18. **Slide 18 - Tool Registry and Interfaces**
Prompt instruction: Register tools with strict argument and return schemas.
19. **Slide 19 - Execution Loop Implementation**
Prompt instruction: Iterative planner with max-step and fail-fast controls.
20. **Slide 20 - Observation Parsing and State Updates**
Prompt instruction: Parse tool outputs and update working memory safely.
21. **Slide 21 - Final Answer Synthesis**
Prompt instruction: Aggregate evidence and produce grounded response.
22. **Slide 22 - Trace Logging and Replay**
Prompt instruction: Persist every step for audit and deterministic replay.
23. **Slide 23 - Reliability Checks for ReAct Runs**
Prompt instruction: Detect malformed actions and invalid tool responses.
24. **Slide 24 - Hands-On Lab: ReAct Agent Notebook**
Prompt instruction: Build minimal agent and run scenario suite with logs.
25. **Slide 25 - Debug Pattern: Infinite or Redundant Loops**
Prompt instruction: Enforce step caps and repeated-action penalties.
26. **Slide 26 - Fallback Path: Tool Call Unavailable Mid-Run**
Prompt instruction: Switch to retrieval-only reasoning and emit uncertainty note.
27. **Slide 27 - Readiness Gate for Inference Optimization**
Prompt instruction: Confirm stable agent behavior before performance tuning.
28. **Slide 28 - Transition to Inference Optimization Module**
Prompt instruction: Bridge agent reliability into throughput and latency tuning.
29. **Slide 29 - Day 8 Progress Snapshot**
Prompt instruction: Mark agent pattern/design and ReAct build complete.
30. **Slide 30 - Hour 44 Recap**
Prompt instruction: Confirm reproducible ReAct agent implementation readiness.

## Animation Prompt (Deck 22)

Create a 3Blue1Brown-style Manim animation (~30 seconds) titled **"Pattern Selection to ReAct Execution Trace"**.
Scenes:
1. Task map selects an agent design pattern.
2. ReAct loop runs reason-act-observe steps.
3. Tool registry validates action calls.
4. Trace log captures each step and error branch.
5. Readiness gate confirms progression to inference optimization.

## Presenter Pacing Notes

- Target `~2-4 min` per slide.
- Clip-ready slides: `2`, `19`, `25`.

## QA Checklist for This Deck

1. Slides count is exactly 30.
2. Hour boundary is exactly at slide 16.
3. Each slide centers one primary concept/action.
4. Hands-on fallback path is explicit in both hours.
5. Bottom micro-takeaway line present on all slides.

## Detailed Hands-On Plan (Execution Link)

For exact lab sequencing, checkpoints, expected outputs, and fallback paths, use:
`/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/18_day8_hands_on_runbook_detailed.md`
