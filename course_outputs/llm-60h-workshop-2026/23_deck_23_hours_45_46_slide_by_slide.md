# Deck 23 - Hours 45-46 (30 Slides)

## Deck Metadata

- Deck ID: `Deck 23`
- Hours: `Hour 45 + Hour 46`
- Title: `Inference Optimization and vLLM Profiling Practice`
- Slide count: `30` (15 per hour)
- Style: `3B1B-inspired`, throughput-latency curves + runtime maps
- Audience: `Beginner to early practitioner`

## Global Kimi Prompt (Deck-Level)

Create a premium 30-slide animated technical deck in 3Blue1Brown-inspired style titled **"Inference Optimization and vLLM Profiling Practice"**.

Hard constraints:
1. Exactly 30 slides.
2. Slides 1-15 cover Hour 45, slides 16-30 cover Hour 46.
3. Keep optimization claims bounded by measured profiling artifacts.
4. Include explicit hands-on fallback paths for runtime stack failures.
5. Add one bottom micro-takeaway line per slide.

Visual system:
- Background: `#0B1020` to `#0F172A`
- Text: `#E2E8F0`
- Accents: cyan `#22D3EE`, blue `#3B82F6`, violet `#8B5CF6`, green `#10B981`, amber `#F59E0B`, red `#EF4444`

## Slide-by-Slide Blueprint

### Hour 45 (Slides 1-15): Inference Optimization Fundamentals

1. **Slide 1 - Hour 45 Mission: Optimize Inference for Real Workloads**
Prompt instruction: Show request throughput and latency targets with constraints.
2. **Slide 2 - Inference Performance Metrics**
Prompt instruction: Define TTFT, tokens/sec, p95 latency, and utilization.
3. **Slide 3 - Bottleneck Taxonomy**
Prompt instruction: Compute, memory bandwidth, and scheduling bottlenecks.
4. **Slide 4 - KV Cache Mechanics**
Prompt instruction: Explain token reuse and memory growth with sequence length.
5. **Slide 5 - Batching Strategies**
Prompt instruction: Compare static, dynamic, and continuous batching effects.
6. **Slide 6 - Parallelism Overview**
Prompt instruction: Tensor/model/data parallel tradeoffs for inference.
7. **Slide 7 - Precision and Quantization Effects**
Prompt instruction: Relate precision mode to speed/memory/quality.
8. **Slide 8 - Speculative Decoding Intuition**
Prompt instruction: Draft-and-verify flow to reduce decoding latency.
9. **Slide 9 - Request Scheduling Policies**
Prompt instruction: Queue policy effects on fairness and tail latency.
10. **Slide 10 - Throughput vs Cost Frontier**
Prompt instruction: Plot optimized operating points for deployment decisions.
11. **Slide 11 - Inference Failure Modes**
Prompt instruction: OOM, latency spikes, and unstable tail behavior.
12. **Slide 12 - Hands-On Plan: Baseline Profiling Run**
Prompt instruction: Capture baseline metrics on fixed request load.
13. **Slide 13 - Debug Pattern: High Throughput, Poor P95 Latency**
Prompt instruction: Diagnose queue and batch policy mismatch.
14. **Slide 14 - Fallback Path: GPU Runtime Unavailable**
Prompt instruction: Run reduced CPU profile and preserve metric schema.
15. **Slide 15 - Hour 45 Recap**
Prompt instruction: Summarize measurable inference optimization workflow.

### Hour 46 (Slides 16-30): vLLM Practical Profiling

16. **Slide 16 - Hour 46 Mission: Profile and Tune vLLM Runtime**
Prompt instruction: Show vLLM setup, load generation, and profile loop.
17. **Slide 17 - vLLM Architecture Essentials**
Prompt instruction: Paged attention and scheduler internals at high level.
18. **Slide 18 - Environment and Model Setup for vLLM**
Prompt instruction: Start server with controlled model and parameters.
19. **Slide 19 - Load Generation Methodology**
Prompt instruction: Create reproducible request patterns and concurrency levels.
20. **Slide 20 - Baseline vLLM Metrics Capture**
Prompt instruction: Record latency, throughput, and memory under baseline load.
21. **Slide 21 - Tuning Knobs in vLLM**
Prompt instruction: Adjust max tokens, batch size, and scheduling parameters.
22. **Slide 22 - Comparative Profiling Board**
Prompt instruction: Before/after tuning metrics with confidence notes.
23. **Slide 23 - Stability and Error Monitoring**
Prompt instruction: Detect saturation, dropped requests, and OOM signals.
24. **Slide 24 - Hands-On Lab: vLLM Tuning Sprint**
Prompt instruction: Execute two tuning iterations and log delta results.
25. **Slide 25 - Debug Pattern: Throughput Regression After Tuning**
Prompt instruction: Roll back one variable at a time and re-measure.
26. **Slide 26 - Fallback Path: vLLM Install/Runtime Failure**
Prompt instruction: Use transformers server baseline with matching metrics.
27. **Slide 27 - Readiness Gate for Deployment Stage**
Prompt instruction: Confirm performance and stability thresholds before deploy.
28. **Slide 28 - Transition to Gradio Deployment Module**
Prompt instruction: Bridge tuned runtime into user-facing deployment layer.
29. **Slide 29 - Day 8 Progress Snapshot**
Prompt instruction: Mark inference optimization and profiling complete.
30. **Slide 30 - Hour 46 Recap**
Prompt instruction: Confirm vLLM profiling and fallback discipline readiness.

## Animation Prompt (Deck 23)

Create a 3Blue1Brown-style Manim animation (~30 seconds) titled **"Inference Bottlenecks to vLLM Tuning Gate"**.
Scenes:
1. Request load reveals compute/memory bottlenecks.
2. KV cache and batching controls adjust throughput.
3. vLLM runtime metrics are profiled under load.
4. Tuning iterations update latency/throughput board.
5. Performance gate approves deployment transition.

## Presenter Pacing Notes

- Target `~2-4 min` per slide.
- Clip-ready slides: `4`, `20`, `25`.

## QA Checklist for This Deck

1. Slides count is exactly 30.
2. Hour boundary is exactly at slide 16.
3. Each slide centers one primary concept/action.
4. Hands-on fallback path is explicit in both hours.
5. Bottom micro-takeaway line present on all slides.

## Detailed Hands-On Plan (Execution Link)

For exact lab sequencing, checkpoints, expected outputs, and fallback paths, use:
`/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/18_day8_hands_on_runbook_detailed.md`
