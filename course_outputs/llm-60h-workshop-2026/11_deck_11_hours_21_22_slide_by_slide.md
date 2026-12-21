# Deck 11 - Hours 21-22 (30 Slides)

## Deck Metadata

- Deck ID: `Deck 11`
- Hours: `Hour 21 + Hour 22`
- Title: `Quantization in Practice: Precision Tradeoffs and 4-bit Deployment Lab`
- Slide count: `30` (15 per hour)
- Style: `3B1B-inspired`, memory/speed tradeoff visuals with runtime checkpoints
- Audience: `Beginner to early practitioner`

## Global Kimi Prompt (Deck-Level)

Create a premium 30-slide animated technical deck in 3Blue1Brown-inspired style titled **"Quantization in Practice: Precision Tradeoffs and 4-bit Deployment Lab"**.

Hard constraints:
1. Exactly 30 slides.
2. Slides 1-15 cover Hour 21, slides 16-30 cover Hour 22.
3. Keep numeric claims bounded and verifiable by benchmark traces.
4. Include explicit fallback route when quantization toolchain fails.
5. Add one bottom micro-takeaway line per slide.

Visual system:
- Background: `#0B1020` to `#0F172A`
- Text: `#E2E8F0`
- Accents: cyan `#22D3EE`, blue `#3B82F6`, violet `#8B5CF6`, green `#10B981`, amber `#F59E0B`, red `#EF4444`

## Slide-by-Slide Blueprint

### Hour 21 (Slides 1-15): Quantization Concepts and Tradeoffs

1. **Slide 1 - Hour 21 Mission: Fit Models to Real Hardware**
Prompt instruction: Show memory bottleneck map and where quantization reduces pressure.
2. **Slide 2 - Precision Ladder Overview**
Prompt instruction: FP32, FP16, BF16, INT8, and 4-bit in one comparative ladder.
3. **Slide 3 - Quantization Intuition**
Prompt instruction: Convert continuous values into discrete bins with reconstruction error.
4. **Slide 4 - Static vs Dynamic Quantization**
Prompt instruction: Show calibration-time versus runtime quantization workflows.
5. **Slide 5 - Weight-Only vs Weight+Activation Quantization**
Prompt instruction: Contrast complexity and accuracy risk between the two modes.
6. **Slide 6 - Quantization Formats in Ecosystem**
Prompt instruction: GGUF, GPTQ, AWQ, bitsandbytes pathways and typical use cases.
7. **Slide 7 - Error Sources and Quality Impact**
Prompt instruction: Outliers, clipping, and layer sensitivity mapped to output degradation.
8. **Slide 8 - Throughput and Latency Effects**
Prompt instruction: Tokens/sec and latency change under different precision settings.
9. **Slide 9 - Memory Budget Worksheet**
Prompt instruction: Compute expected VRAM/RAM need for selected precision and context length.
10. **Slide 10 - Quantization Safety Checks**
Prompt instruction: Pre- and post-quant sanity tests for formatting and factual consistency.
11. **Slide 11 - Benchmarking Quantized Models**
Prompt instruction: Compare full precision and quantized metrics on fixed eval set.
12. **Slide 12 - Hands-On Plan: 4-bit Conversion Dry Run**
Prompt instruction: Prepare model artifact, conversion command, and verification checkpoints.
13. **Slide 13 - Debug Pattern: Accuracy Collapse After Quantization**
Prompt instruction: Diagnose problematic layers or over-aggressive settings.
14. **Slide 14 - Fallback Path: Conversion Toolchain Breaks**
Prompt instruction: Use pre-quantized checkpoint plus controlled benchmark comparison route.
15. **Slide 15 - Hour 21 Recap**
Prompt instruction: Summarize quantization tradeoff decision framework.

### Hour 22 (Slides 16-30): 4-bit Lab and Runtime Validation

16. **Slide 16 - Hour 22 Mission: Reproducible 4-bit Inference**
Prompt instruction: Show conversion, load, test, and report pipeline in sequence.
17. **Slide 17 - llama.cpp and GGUF Pipeline**
Prompt instruction: Base model -> convert -> quantize -> runtime load flow.
18. **Slide 18 - Controlled Lab Inputs**
Prompt instruction: Fixed prompt suite and context lengths for fair runtime comparison.
19. **Slide 19 - Baseline Full-Precision Run**
Prompt instruction: Record latency, throughput, and sample quality before quantization.
20. **Slide 20 - 4-bit Quantized Run**
Prompt instruction: Record same metrics and output samples after quantization.
21. **Slide 21 - Side-by-Side Metric Board**
Prompt instruction: Compare memory, speed, and quality deltas in one panel.
22. **Slide 22 - Error Analysis on Quantized Outputs**
Prompt instruction: Highlight truncation, coherence loss, or factual drift cases.
23. **Slide 23 - Tuning Knobs After Quantization**
Prompt instruction: Context length, batch, and decoding settings for stable behavior.
24. **Slide 24 - Hands-On Lab: Quantization Report Artifact**
Prompt instruction: Build markdown report with config, command, metrics, and examples.
25. **Slide 25 - Debug Pattern: Runtime Load Failure**
Prompt instruction: Diagnose incompatible architecture, path errors, or missing files.
26. **Slide 26 - Fallback Path: llama.cpp Not Buildable in Session**
Prompt instruction: Use transformers 4-bit loading path and run reduced benchmark set.
27. **Slide 27 - Decision Gate: Ship or Revert Quantization**
Prompt instruction: Apply threshold rules to accept or reject quantized artifact.
28. **Slide 28 - Transition to Model Merging and TTC**
Prompt instruction: Bridge quantized deployment constraints to merge/test-time strategies.
29. **Slide 29 - Day 4 Progress Snapshot**
Prompt instruction: Mark quantization stage complete with validated artifact.
30. **Slide 30 - Hour 22 Recap**
Prompt instruction: Confirm quantization execution and fallback discipline.

## Animation Prompt (Deck 11)

Create a 3Blue1Brown-style Manim animation (~30 seconds) titled **"From FP16 Weights to 4-bit Runtime"**.
Scenes:
1. Model weights compress from high precision to 4-bit bins.
2. Memory footprint shrinks while inference path stays intact.
3. Baseline and quantized metric boards update in parallel.
4. Quality drift alerts trigger validation checks.
5. Final decision gate marks keep/reject quantized artifact.

## Presenter Pacing Notes

- Target `~2-4 min` per slide.
- Clip-ready slides: `3`, `21`, `26`.

## QA Checklist for This Deck

1. Slides count is exactly 30.
2. Hour boundary is exactly at slide 16.
3. Each slide centers one primary concept/action.
4. Hands-on fallback path is explicit in both hours.
5. Bottom micro-takeaway line present on all slides.

## Detailed Hands-On Plan (Execution Link)

For exact lab sequencing, checkpoints, expected outputs, and fallback paths, use:
`/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/10_day4_hands_on_runbook_detailed.md`
