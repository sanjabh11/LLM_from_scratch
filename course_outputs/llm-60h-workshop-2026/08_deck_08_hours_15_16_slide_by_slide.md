# Deck 08 - Hours 15-16 (30 Slides)

## Deck Metadata

- Deck ID: `Deck 08`
- Hours: `Hour 15 + Hour 16`
- Title: `SFT Optimization: Hyperparameters, Schedules, Monitoring, and Short Training Run`
- Slide count: `30` (15 per hour)
- Style: `3B1B-inspired`, curve-first diagnostics, systems clarity
- Audience: `Beginner to early practitioner`

## Global Kimi Prompt (Deck-Level)

Create a premium 30-slide animated technical deck in 3Blue1Brown-inspired style titled **"SFT Optimization: Hyperparameters, Schedules, Monitoring, and Short Training Run"**.

Hard constraints:
1. Exactly 30 slides.
2. Slides 1-15 cover Hour 15, slides 16-30 cover Hour 16.
3. Use visual diagnostics over dense text.
4. Include explicit monitoring and stability checks.
5. Add one bottom micro-takeaway line per slide.

Visual system:
- Background: `#0B1020` to `#0F172A`
- Text: `#E2E8F0`
- Accents: cyan `#22D3EE`, blue `#3B82F6`, violet `#8B5CF6`, green `#10B981`, amber `#F59E0B`

## Slide-by-Slide Blueprint

### Hour 15 (Slides 1-15): Hyperparameters, Schedules, Monitoring

1. **Slide 1 - Hour 15 Mission: Stable and Efficient Tuning**
Prompt instruction: Show tuning loop with metrics and decision checkpoints.
2. **Slide 2 - Hyperparameter Search Space**
Prompt instruction: Visual grid for LR, batch size, sequence length, epochs.
3. **Slide 3 - Learning Rate Intuition**
Prompt instruction: High/medium/low LR trajectories on the same loss surface.
4. **Slide 4 - Batch Size Tradeoffs**
Prompt instruction: Gradient noise vs memory pressure comparison.
5. **Slide 5 - Warmup and Decay Schedules**
Prompt instruction: Warmup + cosine curves over global steps.
6. **Slide 6 - Gradient Clipping as Guardrail**
Prompt instruction: Exploding gradient vectors clipped to safe norm.
7. **Slide 7 - Mixed Precision Considerations**
Prompt instruction: BF16/FP16 memory-speed-stability tradeoff chart.
8. **Slide 8 - Monitoring Board Blueprint**
Prompt instruction: Loss, LR, grad norm, throughput, memory in one panel.
9. **Slide 9 - Sweep Experiment Design**
Prompt instruction: One-variable-at-a-time tuning protocol with fixed seed.
10. **Slide 10 - Interpreting Loss Curves**
Prompt instruction: Healthy convergence vs oscillation vs divergence patterns.
11. **Slide 11 - Throughput vs Quality Balance**
Prompt instruction: Identify practical sweet spot for classroom runtime.
12. **Slide 12 - Hands-On Sweep Plan**
Prompt instruction: Step sequence for running LR/batch sweep in Colab.
13. **Slide 13 - Debug Pattern: Scheduler Misconfiguration**
Prompt instruction: Wrong total steps causing schedule distortion and fix.
14. **Slide 14 - Best-Run Selection Criteria**
Prompt instruction: Pick by validation behavior + runtime constraints.
15. **Slide 15 - Hour 15 Recap**
Prompt instruction: Summarize tuning discipline and monitoring habits.

### Hour 16 (Slides 16-30): Short SFT Run and Curve Reading

16. **Slide 16 - Hour 16 Mission: Execute Controlled Short SFT**
Prompt instruction: Show concise train/eval loop with artifact outputs.
17. **Slide 17 - Tiny Instruction Dataset Pipeline**
Prompt instruction: Data split and formatting path for short-run reproducibility.
18. **Slide 18 - Training Loop Walkthrough**
Prompt instruction: Forward -> loss -> backward -> clip -> step flow.
19. **Slide 19 - Checkpointing Strategy for Short Runs**
Prompt instruction: Save best and latest checkpoints with metadata.
20. **Slide 20 - Validation Prompt Set**
Prompt instruction: Fixed prompts for comparable generation checks.
21. **Slide 21 - Curve Reading Framework**
Prompt instruction: Windowed trend and moving-average interpretation.
22. **Slide 22 - Early Warning Signals**
Prompt instruction: Loss spikes, NaNs, stalled updates, and mitigation options.
23. **Slide 23 - Short-Run Result Report**
Prompt instruction: Consolidate loss curve, outputs, and config summary.
24. **Slide 24 - Failure Mode: Overfitting Tiny Data**
Prompt instruction: Train loss down + quality stagnation visual signature.
25. **Slide 25 - Failure Mode: Under-training**
Prompt instruction: Flat loss and weak response behavior indicators.
26. **Slide 26 - Corrective Actions Matrix**
Prompt instruction: Map each failure signal to concrete changes.
27. **Slide 27 - Mini Assessment: Curve Diagnosis**
Prompt instruction: Identify likely issue from three curve snapshots.
28. **Slide 28 - Transition to Preference Alignment**
Prompt instruction: Bridge from SFT baseline to chosen/rejected data.
29. **Slide 29 - Day 3 Progress Snapshot**
Prompt instruction: Mark SFT baseline as complete and ready for DPO prep.
30. **Slide 30 - Hour 16 Recap**
Prompt instruction: Confirm stable short-run training readiness.

## Animation Prompt (Deck 08)

Create a 3Blue1Brown-style Manim animation (~30 seconds) titled **"Tuning Loop to Stable Short SFT"**.
Scenes:
1. Hyperparameter grid and scheduler curves.
2. Training loop with gradient clipping and checkpointing.
3. Live loss curve update and anomaly highlights.
4. Validation generation checkpoint.
5. Final run-selection gate.

## Presenter Pacing Notes

- Target `~2-4 min` per slide.
- Clip-ready slides: `5`, `10`, `22`.

## QA Checklist for This Deck

1. Slides count is exactly 30.
2. Hour boundary is exactly at slide 16.
3. Monitoring and diagnostics are explicit.
4. Bottom micro-takeaway line present on all slides.

## Detailed Hands-On Plan (Execution Link)

For exact lab sequencing, checkpoints, expected outputs, and fallback paths, use:
`/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/09_day3_hands_on_runbook_detailed.md`
