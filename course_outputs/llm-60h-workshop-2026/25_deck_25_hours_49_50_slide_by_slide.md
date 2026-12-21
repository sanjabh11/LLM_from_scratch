# Deck 25 - Hours 49-50 (30 Slides)

## Deck Metadata

- Deck ID: `Deck 25`
- Hours: `Hour 49 + Hour 50`
- Title: `Server vs Edge Architecture and Ollama Local Deployment`
- Slide count: `30` (15 per hour)
- Style: `3B1B-inspired`, infrastructure maps + runtime decision boards
- Audience: `Beginner to early practitioner`

## Global Kimi Prompt (Deck-Level)

Create a premium 30-slide animated technical deck in 3Blue1Brown-inspired style titled **"Server vs Edge Architecture and Ollama Local Deployment"**.

Hard constraints:
1. Exactly 30 slides.
2. Slides 1-15 cover Hour 49, slides 16-30 cover Hour 50.
3. Keep architecture/deployment claims tied to measurable runtime characteristics.
4. Include explicit hands-on fallback paths for local runtime failures.
5. Add one bottom micro-takeaway line per slide.

Visual system:
- Background: `#0B1020` to `#0F172A`
- Text: `#E2E8F0`
- Accents: cyan `#22D3EE`, blue `#3B82F6`, violet `#8B5CF6`, green `#10B981`, amber `#F59E0B`, red `#EF4444`

## Slide-by-Slide Blueprint

### Hour 49 (Slides 1-15): Server vs Edge Runtime Architecture

1. **Slide 1 - Hour 49 Mission: Select the Right Runtime Topology**
Prompt instruction: Show decision tree for server, edge, and hybrid deployments.
2. **Slide 2 - Centralized Server Architecture**
Prompt instruction: Map client requests to shared inference clusters.
3. **Slide 3 - Edge/On-Device Architecture**
Prompt instruction: Show local inference path with offline capabilities.
4. **Slide 4 - Hybrid Runtime Pattern**
Prompt instruction: Route sensitive/low-latency tasks locally and heavy tasks remotely.
5. **Slide 5 - Latency Tradeoff Comparison**
Prompt instruction: Compare network-bound versus compute-bound response curves.
6. **Slide 6 - Privacy and Data Residency Considerations**
Prompt instruction: Contrast data exposure profiles by runtime choice.
7. **Slide 7 - Cost Model by Topology**
Prompt instruction: CAPEX/OPEX and utilization profiles across options.
8. **Slide 8 - Scaling Characteristics**
Prompt instruction: Horizontal server scaling versus distributed edge fleet management.
9. **Slide 9 - Reliability and Failure Domains**
Prompt instruction: Analyze outage blast radius for each architecture.
10. **Slide 10 - Observability Requirements**
Prompt instruction: Define minimum logging/metrics for server and edge.
11. **Slide 11 - Architecture Selection Matrix**
Prompt instruction: Score topology options against business and technical constraints.
12. **Slide 12 - Hands-On Plan: Runtime Topology Decision Exercise**
Prompt instruction: Evaluate three scenarios and select architecture with rationale.
13. **Slide 13 - Debug Pattern: Topology Mismatch to Workload**
Prompt instruction: Identify symptoms of wrong runtime placement.
14. **Slide 14 - Fallback Path: Uncertain Requirements**
Prompt instruction: Start with hybrid pilot and collect telemetry before commitment.
15. **Slide 15 - Hour 49 Recap**
Prompt instruction: Summarize architecture decision heuristics.

### Hour 50 (Slides 16-30): Ollama Local Deployment Practical

16. **Slide 16 - Hour 50 Mission: Run Local LLM Inference with Ollama**
Prompt instruction: Show local model pull, serve, and client invocation flow.
17. **Slide 17 - Ollama Runtime Components**
Prompt instruction: Explain model storage, server process, and API endpoint.
18. **Slide 18 - Model Selection for Local Hardware**
Prompt instruction: Match model size and quantization to device memory.
19. **Slide 19 - Local Model Pull and Serve Steps**
Prompt instruction: Run pull, serve, and health check commands in sequence.
20. **Slide 20 - API Integration with Local Ollama Endpoint**
Prompt instruction: Send deterministic prompts and parse local responses.
21. **Slide 21 - Local Performance Benchmarking**
Prompt instruction: Measure latency and throughput on fixed prompt set.
22. **Slide 22 - Resource Monitoring on Local Machine**
Prompt instruction: Track CPU/RAM/GPU usage and thermal behavior.
23. **Slide 23 - Reliability Controls for Local Serving**
Prompt instruction: Add retries, timeout policy, and model fallback list.
24. **Slide 24 - Hands-On Lab: Build Local Inference Demo**
Prompt instruction: Integrate Ollama into minimal app and run smoke tests.
25. **Slide 25 - Debug Pattern: Model Pull/Serve Failures**
Prompt instruction: Diagnose network, disk, and unsupported model format issues.
26. **Slide 26 - Fallback Path: Ollama Unavailable**
Prompt instruction: Use local transformers/llama.cpp path with same API wrapper.
27. **Slide 27 - Readiness Gate for Security Module**
Prompt instruction: Confirm stable local runtime before security testing stage.
28. **Slide 28 - Transition to LLM Security Threat Modeling**
Prompt instruction: Bridge local deployment insights into security controls.
29. **Slide 29 - Day 9 Progress Snapshot**
Prompt instruction: Mark architecture and local deployment milestones complete.
30. **Slide 30 - Hour 50 Recap**
Prompt instruction: Confirm local deployment workflow readiness.

## Animation Prompt (Deck 25)

Create a 3Blue1Brown-style Manim animation (~30 seconds) titled **"Runtime Topology Decision to Ollama Local Serve"**.
Scenes:
1. Workload routes across server, edge, and hybrid paths.
2. Decision matrix picks topology by latency/privacy/cost.
3. Ollama model pull and local serve pipeline executes.
4. Local benchmark and resource monitor update.
5. Readiness gate advances to security module.

## Presenter Pacing Notes

- Target `~2-4 min` per slide.
- Clip-ready slides: `5`, `19`, `25`.

## QA Checklist for This Deck

1. Slides count is exactly 30.
2. Hour boundary is exactly at slide 16.
3. Each slide centers one primary concept/action.
4. Hands-on fallback path is explicit in both hours.
5. Bottom micro-takeaway line present on all slides.

## Detailed Hands-On Plan (Execution Link)

For exact lab sequencing, checkpoints, expected outputs, and fallback paths, use:
`/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/20_day9_hands_on_runbook_detailed.md`
