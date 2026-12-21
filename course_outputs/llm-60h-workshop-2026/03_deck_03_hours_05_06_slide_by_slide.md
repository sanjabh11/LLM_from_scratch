# Deck 03 - Hours 5-6 (30 Slides)

## Deck Metadata

- Deck ID: `Deck 03`
- Hours: `Hour 5 + Hour 6`
- Title: `Day 1 Consolidation: Decoder Deep Dive, Sampling Practice, and Debug Clinic`
- Slide count: `30` (15 per hour)
- Style: `3B1B-inspired`, dark theme, high-clarity debugging visuals
- Audience: `Beginner to early practitioner`

## Global Kimi Prompt (Deck-Level)

Create a premium 30-slide animated technical deck in 3Blue1Brown-inspired style titled **"Day 1 Consolidation: Decoder Deep Dive, Sampling Practice, and Debug Clinic"**.

Hard constraints:
1. Exactly 30 slides.
2. Slides 1-15 cover Hour 5, slides 16-30 cover Hour 6.
3. Minimal text, visual-first troubleshooting and concept synthesis.
4. Include explicit debug pathways and fix verification patterns.
5. Keep one bottom micro-takeaway per slide.

## Slide-by-Slide Blueprint

### Hour 5 (Slides 1-15): Decoder + Sampling Applied Consolidation

1. **Slide 1 - Hour 5 Goal: Build Operational Intuition**
Prompt instruction: Show "concept to runtime behavior" bridge diagram.
2. **Slide 2 - Decoder Block Reconstruction**
Prompt instruction: Rebuild decoder from memory using animated component cards.
3. **Slide 3 - Mask + Position Interaction**
Prompt instruction: Overlay mask and positional cues on a toy sequence.
4. **Slide 4 - Multi-Head Comparative Roles**
Prompt instruction: Heads focusing on syntax, semantics, and long-distance dependency.
5. **Slide 5 - Generation Loop with State Update**
Prompt instruction: Show KV-style memory idea conceptually across steps.
6. **Slide 6 - Sampling Decision Tree**
Prompt instruction: Flowchart for choosing greedy, top-k, or top-p.
7. **Slide 7 - Temperature Sweep Visualization**
Prompt instruction: Same prompt outputs across low/medium/high temperature.
8. **Slide 8 - Coherence vs Diversity Frontier**
Prompt instruction: Curve chart where settings move outputs along frontier.
9. **Slide 9 - Practical Demo Plan**
Prompt instruction: Step sequence for running controlled decoding experiments.
10. **Slide 10 - Expected Output Signatures**
Prompt instruction: Recognizable patterns for under-randomized and over-randomized outputs.
11. **Slide 11 - Error Pattern: Repetition Loops**
Prompt instruction: Visualize token loop and mitigation controls.
12. **Slide 12 - Error Pattern: Topic Drift**
Prompt instruction: Show semantic drift and corrective prompt constraints.
13. **Slide 13 - Result Logging Template**
Prompt instruction: Side-by-side table schema for settings vs output quality.
14. **Slide 14 - Readiness Checklist for Debug Clinic**
Prompt instruction: Verify environment, model load, tokenizer, and prompt harness.
15. **Slide 15 - Hour 5 Recap**
Prompt instruction: Summarize settings, patterns, and experiment discipline.

### Hour 6 (Slides 16-30): Debug Clinic and Mini Assessment

16. **Slide 16 - Debug Clinic Objective**
Prompt instruction: Triage map from symptom to likely root cause.
17. **Slide 17 - Environment Failure Taxonomy**
Prompt instruction: CUDA mismatch, package issues, and runtime disconnect visual tree.
18. **Slide 18 - Model Load Failures**
Prompt instruction: Missing weights, tokenizer mismatch, and config incompatibility.
19. **Slide 19 - OOM Failure Modes**
Prompt instruction: Memory timeline highlighting spikes and recovery actions.
20. **Slide 20 - Shape and Dtype Mismatches**
Prompt instruction: Tensor shape overlays with red conflict markers and fixes.
21. **Slide 21 - Bad Sampling Configuration**
Prompt instruction: Diagnose incoherent outputs from extreme decoding hyperparameters.
22. **Slide 22 - Slow Inference Bottlenecks**
Prompt instruction: CPU/GPU utilization bars and throughput bottleneck localization.
23. **Slide 23 - Observability Basics**
Prompt instruction: Show logs, token stats, and timing traces to guide debugging.
24. **Slide 24 - Fix Validation Protocol**
Prompt instruction: Before/after comparison with fixed prompts and fixed seeds.
25. **Slide 25 - Mini Assessment: Concept Check**
Prompt instruction: Visual MCQ cards for mask, head roles, and sampling choices.
26. **Slide 26 - Mini Assessment: Debug Decision**
Prompt instruction: Troubleshooting scenario with branch-based answer path.
27. **Slide 27 - Common Pitfalls to Avoid Tomorrow**
Prompt instruction: "Do not carry unresolved setup debt" checklist.
28. **Slide 28 - Day 1 Knowledge Graph**
Prompt instruction: Connect all Day 1 concepts into one coherent map.
29. **Slide 29 - Preparation for Day 2 Data Pipeline**
Prompt instruction: Transition from model internals to data curation systems.
30. **Slide 30 - Day 1 Closeout**
Prompt instruction: Final recap and confidence checkpoint.

## Animation Prompt (Deck 03)

Create a 3Blue1Brown-style Manim animation (~30 seconds) titled **"Decode, Sample, Debug"**.
Scenes:
1. Decoder block rebuild with causal mask.
2. Multi-head attention outputs merging.
3. Sampling controls (temperature/top-k/top-p) affecting next-token bars.
4. Error states (OOM, shape mismatch, repetition loop) appearing as red alerts.
5. Fix pathway returning system to stable generation.

## Presenter Pacing Notes

- Target `~2-4 min` per slide.
- Clip-ready slides: `6`, `19`, `24`.

## QA Checklist for This Deck

1. Slides count is exactly 30.
2. Hour boundary is exactly at slide 16.
3. Debug flow is explicit and actionable.
4. Bottom micro-takeaway line present on all slides.

## Detailed Hands-On Plan (Execution Link)

For exact lab sequencing, checkpoints, expected outputs, and fallback paths, use:
`/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/08_day1_day2_hands_on_runbook_detailed.md`
