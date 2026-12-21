# Deck 14 - Hours 27-28 (30 Slides)

## Deck Metadata

- Deck ID: `Deck 14`
- Hours: `Hour 27 + Hour 28`
- Title: `Scientist Capstone Build: SFT Execution and DPO Alignment`
- Slide count: `30` (15 per hour)
- Style: `3B1B-inspired`, execution loops + stability diagnostics
- Audience: `Beginner to early practitioner`

## Global Kimi Prompt (Deck-Level)

Create a premium 30-slide animated technical deck in 3Blue1Brown-inspired style titled **"Scientist Capstone Build: SFT Execution and DPO Alignment"**.

Hard constraints:
1. Exactly 30 slides.
2. Slides 1-15 cover Hour 27, slides 16-30 cover Hour 28.
3. Keep execution claims tied to observable run artifacts.
4. Include explicit hands-on fallback path for runtime or stability failures.
5. Add one bottom micro-takeaway line per slide.

Visual system:
- Background: `#0B1020` to `#0F172A`
- Text: `#E2E8F0`
- Accents: cyan `#22D3EE`, blue `#3B82F6`, violet `#8B5CF6`, green `#10B981`, amber `#F59E0B`, red `#EF4444`

## Slide-by-Slide Blueprint

### Hour 27 (Slides 1-15): Capstone SFT Execution

1. **Slide 1 - Hour 27 Mission: Execute Stable Capstone SFT**
Prompt instruction: Show controlled SFT loop with monitoring and checkpoints.
2. **Slide 2 - SFT Config Manifest Review**
Prompt instruction: Present locked hyperparameters and adapter settings.
3. **Slide 3 - Runtime Preflight Checks**
Prompt instruction: Confirm GPU, packages, and seed reproducibility before run.
4. **Slide 4 - Data Loader and Packing Validation**
Prompt instruction: Verify sequence packing and masking behavior visually.
5. **Slide 5 - Launching the Training Loop**
Prompt instruction: Forward-loss-backward-step flow with checkpoint cadence.
6. **Slide 6 - Monitoring Dashboard Signals**
Prompt instruction: Loss, LR, grad norm, throughput, and memory traces.
7. **Slide 7 - Stability Guardrails**
Prompt instruction: Gradient clipping, scheduler, and precision controls.
8. **Slide 8 - Mid-Run Quality Checks**
Prompt instruction: Fixed prompt probe set for early behavior validation.
9. **Slide 9 - Checkpoint Selection Strategy**
Prompt instruction: Choose candidate checkpoint by eval trends, not final step.
10. **Slide 10 - Artifact Logging Contract**
Prompt instruction: Save configs, checkpoints, and run metadata deterministically.
11. **Slide 11 - Hands-On Plan: Controlled Short-Then-Full Run**
Prompt instruction: Execute short pilot, then full run if gates pass.
12. **Slide 12 - Debug Pattern: OOM During SFT**
Prompt instruction: Reduce batch/seq length and apply checkpointing.
13. **Slide 13 - Debug Pattern: Loss Divergence**
Prompt instruction: Lower LR and verify scheduler/label formatting.
14. **Slide 14 - Fallback Path: SFT Runtime Unstable**
Prompt instruction: Run reduced-step SFT with smaller model and preserve logs.
15. **Slide 15 - Hour 27 Recap**
Prompt instruction: Summarize stable SFT execution and checkpoint hygiene.

### Hour 28 (Slides 16-30): Capstone DPO Alignment Execution

16. **Slide 16 - Hour 28 Mission: Align with Preference Signals**
Prompt instruction: Show chosen/rejected pair flow into DPO trainer.
17. **Slide 17 - DPO Input Contract Validation**
Prompt instruction: Verify schema quality for prompt/chosen/rejected fields.
18. **Slide 18 - DPO Hyperparameter Setup**
Prompt instruction: Configure beta, LR, batch, and max length bounds.
19. **Slide 19 - DPO Training Loop Walkthrough**
Prompt instruction: Policy/reference margin updates and logging hooks.
20. **Slide 20 - Alignment Monitoring Dashboard**
Prompt instruction: Track DPO loss, margin trend, and qualitative behavior probes.
21. **Slide 21 - Pair Quality Audit During Run**
Prompt instruction: Sample pairs and verify signal strength remains meaningful.
22. **Slide 22 - Safety and Refusal Behavior Checks**
Prompt instruction: Probe boundary prompts and evaluate response policy.
23. **Slide 23 - Hands-On Lab: DPO Pilot + Full Execution**
Prompt instruction: Run pilot DPO, then full stage if metrics are stable.
24. **Slide 24 - Debug Pattern: Weak Preference Margins**
Prompt instruction: Refresh pair quality and adjust beta conservatively.
25. **Slide 25 - Debug Pattern: DPO OOM/NaN**
Prompt instruction: Lower batch/seq, enable clipping, and restart from safe state.
26. **Slide 26 - Fallback Path: DPO Stack Unavailable**
Prompt instruction: Use rejection-sampling improvement route with evaluation logging.
27. **Slide 27 - Readiness Gate: Move to Quantize + Merge**
Prompt instruction: Confirm aligned checkpoint quality before next stage.
28. **Slide 28 - Transition to Capstone Finalization**
Prompt instruction: Bridge aligned model into quantization and merge plan.
29. **Slide 29 - Day 5 Progress Snapshot**
Prompt instruction: Mark SFT and DPO execution complete with artifacts.
30. **Slide 30 - Hour 28 Recap**
Prompt instruction: Confirm alignment execution and fallback discipline.

## Animation Prompt (Deck 14)

Create a 3Blue1Brown-style Manim animation (~30 seconds) titled **"Capstone SFT to DPO Alignment Loop"**.
Scenes:
1. SFT training loop with monitoring signals.
2. Checkpoint selection by validation trends.
3. Chosen/rejected preference pairs enter DPO update flow.
4. Stability alerts and mitigation controls.
5. Aligned checkpoint exits to finalization stage.

## Presenter Pacing Notes

- Target `~2-4 min` per slide.
- Clip-ready slides: `6`, `19`, `25`.

## QA Checklist for This Deck

1. Slides count is exactly 30.
2. Hour boundary is exactly at slide 16.
3. Each slide centers one primary concept/action.
4. Hands-on fallback path is explicit in both hours.
5. Bottom micro-takeaway line present on all slides.

## Detailed Hands-On Plan (Execution Link)

For exact lab sequencing, checkpoints, expected outputs, and fallback paths, use:
`/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/12_day5_hands_on_runbook_detailed.md`
