# Deck 16 - Hours 31-32 (30 Slides)

## Deck Metadata

- Deck ID: `Deck 16`
- Hours: `Hour 31 + Hour 32`
- Title: `LLM Engineer Kickoff: API Foundations and Prompting Patterns`
- Slide count: `30` (15 per hour)
- Style: `3B1B-inspired`, interface maps + prompting control flows
- Audience: `Beginner to early practitioner`

## Global Kimi Prompt (Deck-Level)

Create a premium 30-slide animated technical deck in 3Blue1Brown-inspired style titled **"LLM Engineer Kickoff: API Foundations and Prompting Patterns"**.

Hard constraints:
1. Exactly 30 slides.
2. Slides 1-15 cover Hour 31, slides 16-30 cover Hour 32.
3. Keep API and prompting claims measurable with reproducible tests.
4. Include explicit hands-on fallback path for key/tooling failures.
5. Add one bottom micro-takeaway line per slide.

Visual system:
- Background: `#0B1020` to `#0F172A`
- Text: `#E2E8F0`
- Accents: cyan `#22D3EE`, blue `#3B82F6`, violet `#8B5CF6`, green `#10B981`, amber `#F59E0B`, red `#EF4444`

## Slide-by-Slide Blueprint

### Hour 31 (Slides 1-15): API and Runtime Foundations

1. **Slide 1 - Hour 31 Mission: Operate LLMs Reliably via APIs**
Prompt instruction: Show request-response lifecycle with logging and safeguards.
2. **Slide 2 - API Ecosystem Map**
Prompt instruction: Compare hosted APIs, router APIs, and local runtimes.
3. **Slide 3 - Model Endpoint Selection Criteria**
Prompt instruction: Match task needs to latency, context, and cost constraints.
4. **Slide 4 - Request Schema Anatomy**
Prompt instruction: Visualize messages, parameters, and tool fields.
5. **Slide 5 - Generation Control Parameters**
Prompt instruction: Temperature, top-p, and max tokens effects chart.
6. **Slide 6 - Determinism and Reproducibility Controls**
Prompt instruction: Seed, fixed prompts, and config hash workflow.
7. **Slide 7 - Error Handling Contract**
Prompt instruction: Retry logic, backoff, and timeout handling branches.
8. **Slide 8 - Rate Limits and Throughput Management**
Prompt instruction: Queueing and batching strategy for stable throughput.
9. **Slide 9 - Response Validation Layer**
Prompt instruction: Schema checks and guardrail filters before downstream use.
10. **Slide 10 - Observability and Cost Tracking**
Prompt instruction: Track tokens, latency, errors, and spend in one panel.
11. **Slide 11 - Security Basics for API Keys**
Prompt instruction: Key scoping, rotation, and secret storage practices.
12. **Slide 12 - Hands-On Plan: First API Integration**
Prompt instruction: Build minimal client, run prompts, and log outputs deterministically.
13. **Slide 13 - Debug Pattern: Intermittent API Failures**
Prompt instruction: Diagnose rate-limit versus timeout versus auth issues.
14. **Slide 14 - Fallback Path: API Provider Unavailable**
Prompt instruction: Switch to local model or cached responses with test harness intact.
15. **Slide 15 - Hour 31 Recap**
Prompt instruction: Summarize stable API operation and observability habits.

### Hour 32 (Slides 16-30): Zero-shot, Few-shot, and ReAct Prompting

16. **Slide 16 - Hour 32 Mission: Control Behavior with Prompt Design**
Prompt instruction: Show progression from basic prompts to structured reasoning prompts.
17. **Slide 17 - Zero-shot Prompting Pattern**
Prompt instruction: Instruction-only prompting with output format constraints.
18. **Slide 18 - Few-shot Prompting Pattern**
Prompt instruction: Demonstration examples guiding style and structure.
19. **Slide 19 - ReAct Prompting Intuition**
Prompt instruction: Reason-act-observe loop with explicit tool call boundaries.
20. **Slide 20 - Prompt Template Versioning**
Prompt instruction: Track prompt revisions with objective quality deltas.
21. **Slide 21 - Evaluation of Prompt Variants**
Prompt instruction: A/B test prompts on fixed benchmark prompt pack.
22. **Slide 22 - Failure Modes in Prompting**
Prompt instruction: Hallucination, format drift, and over-constraint examples.
23. **Slide 23 - Tool Invocation Prompt Safety**
Prompt instruction: Constrain tool arguments and sanitize model outputs.
24. **Slide 24 - Hands-On Lab: Prompt Variant Matrix**
Prompt instruction: Run zero/few/ReAct prompts and score outcomes side by side.
25. **Slide 25 - Debug Pattern: Prompt Regression After Edits**
Prompt instruction: Use prompt diffs and fixed tests to isolate breakages.
26. **Slide 26 - Fallback Path: ReAct Tooling Not Available**
Prompt instruction: Run reasoning-only chain with manual tool simulation.
27. **Slide 27 - Prompt Selection Gate**
Prompt instruction: Choose production prompt by quality, cost, and stability thresholds.
28. **Slide 28 - Transition to Data Ingestion and Chunking**
Prompt instruction: Bridge prompting outputs into retrieval pipeline inputs.
29. **Slide 29 - Day 6 Progress Snapshot**
Prompt instruction: Mark API and prompting foundations complete.
30. **Slide 30 - Hour 32 Recap**
Prompt instruction: Confirm prompt control and evaluation workflow readiness.

## Animation Prompt (Deck 16)

Create a 3Blue1Brown-style Manim animation (~30 seconds) titled **"API Call to Prompt Policy Gate"**.
Scenes:
1. Request schema enters model endpoint and returns response.
2. Retry/rate-limit and validation layers filter failures.
3. Zero-shot and few-shot paths are compared.
4. ReAct loop executes reason-act-observe cycle.
5. Prompt policy gate selects best variant for production.

## Presenter Pacing Notes

- Target `~2-4 min` per slide.
- Clip-ready slides: `5`, `19`, `27`.

## QA Checklist for This Deck

1. Slides count is exactly 30.
2. Hour boundary is exactly at slide 16.
3. Each slide centers one primary concept/action.
4. Hands-on fallback path is explicit in both hours.
5. Bottom micro-takeaway line present on all slides.

## Detailed Hands-On Plan (Execution Link)

For exact lab sequencing, checkpoints, expected outputs, and fallback paths, use:
`/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/14_day6_hands_on_runbook_detailed.md`
