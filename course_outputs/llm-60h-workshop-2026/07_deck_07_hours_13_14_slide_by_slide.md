# Deck 07 - Hours 13-14 (30 Slides)

## Deck Metadata

- Deck ID: `Deck 07`
- Hours: `Hour 13 + Hour 14`
- Title: `SFT Foundations: Full Fine-Tuning vs PEFT/LoRA/QLoRA + Unsloth Safe Colab Setup`
- Slide count: `30` (15 per hour)
- Style: `3B1B-inspired`, mechanism-first visuals, minimal text overlays
- Audience: `Beginner to early practitioner`

## Global Kimi Prompt (Deck-Level)

Create a premium 30-slide animated technical deck in 3Blue1Brown-inspired style titled **"SFT Foundations: Full Fine-Tuning vs PEFT/LoRA/QLoRA + Unsloth Safe Colab Setup"**.

Hard constraints:
1. Exactly 30 slides.
2. Slides 1-15 cover Hour 13, slides 16-30 cover Hour 14.
3. Keep conceptual visuals precise and implementation-ready.
4. Include one bottom micro-takeaway line on every slide.
5. Highlight free-Colab-safe paths and fallback decisions.

Visual system:
- Background: `#0B1020` to `#0F172A`
- Text: `#E2E8F0`
- Accents: cyan `#22D3EE`, blue `#3B82F6`, violet `#8B5CF6`, green `#10B981`, amber `#F59E0B`

## Slide-by-Slide Blueprint

### Hour 13 (Slides 1-15): SFT Methods and PEFT/LoRA/QLoRA

1. **Slide 1 - Hour 13 Mission: Efficient SFT**
Prompt instruction: Show decision map from full fine-tuning to PEFT strategies.
2. **Slide 2 - Why Full Fine-Tune Is Expensive**
Prompt instruction: Compare trainable-parameter and memory cost bars.
3. **Slide 3 - SFT Objective Refresher**
Prompt instruction: Visualize instruction-response text mapped to next-token loss.
4. **Slide 4 - PEFT Conceptual Overview**
Prompt instruction: Freeze backbone and highlight small trainable adapter path.
5. **Slide 5 - LoRA Low-Rank Decomposition Intuition**
Prompt instruction: Animate weight update as low-rank matrices A and B.
6. **Slide 6 - LoRA Injection Points in Transformer**
Prompt instruction: Show adapter placement in attention projection modules.
7. **Slide 7 - Trainable Parameter Comparison**
Prompt instruction: Full FT vs LoRA side-by-side with percentage reduction.
8. **Slide 8 - QLoRA Intuition**
Prompt instruction: Combine 4-bit base weights and LoRA adapters in one flow.
9. **Slide 9 - Quantization-Precision Tradeoffs**
Prompt instruction: Stability, memory, and speed triangle for QLoRA settings.
10. **Slide 10 - Failure Modes in PEFT Setup**
Prompt instruction: Adapter target mismatch, precision mismatch, and unstable LR.
11. **Slide 11 - Practical Config Defaults**
Prompt instruction: Safe starter values for rank, alpha, dropout, LR, max length.
12. **Slide 12 - Hands-On Plan for Hour 13**
Prompt instruction: Step checklist for full-vs-LoRA comparison run.
13. **Slide 13 - Debug Pattern: No Trainable Params**
Prompt instruction: Diagnose wrong module targets and fix path.
14. **Slide 14 - Readiness Gate for Unsloth Session**
Prompt instruction: Package/runtime checklist before Hour 14.
15. **Slide 15 - Hour 13 Recap**
Prompt instruction: Summarize efficiency-first SFT decisions.

### Hour 14 (Slides 16-30): Unsloth Setup and Safe Colab Run

16. **Slide 16 - Hour 14 Mission: Reliable Runtime Setup**
Prompt instruction: Show setup decision tree with fallback branches.
17. **Slide 17 - Unsloth Value Proposition**
Prompt instruction: Highlight speed/memory improvements with boundary conditions.
18. **Slide 18 - Environment Preflight**
Prompt instruction: Runtime type, GPU availability, package compatibility checks.
19. **Slide 19 - Installation Workflow**
Prompt instruction: Install order and post-install verification gates.
20. **Slide 20 - First Safe Model Load**
Prompt instruction: Tiny checkpoint load path with tokenizer consistency checks.
21. **Slide 21 - First Generation Smoke Test**
Prompt instruction: Prompt -> generate -> decode -> basic sanity validation.
22. **Slide 22 - Runtime Failures and Fallback**
Prompt instruction: Unsloth import fail -> transformers fallback pathway.
23. **Slide 23 - Memory Safety Controls**
Prompt instruction: Sequence length, batch size, and gradient checkpoint toggles.
24. **Slide 24 - Logging and Artifact Discipline**
Prompt instruction: Save env report, output preview, and runtime decision log.
25. **Slide 25 - Common Setup Errors**
Prompt instruction: CUDA mismatch, bitsandbytes issues, unsupported wheels.
26. **Slide 26 - Recovery Playbook**
Prompt instruction: Restart runtime, reinstall minimal stack, rerun smoke cells.
27. **Slide 27 - Mini Assessment: Setup Decisions**
Prompt instruction: Scenario cards selecting correct fallback path.
28. **Slide 28 - Transition to Hyperparameter Work**
Prompt instruction: Bridge from setup reliability to tuning discipline.
29. **Slide 29 - Day 3 Progress Snapshot**
Prompt instruction: Visual progress board: SFT foundation complete.
30. **Slide 30 - Hour 14 Recap**
Prompt instruction: Confirm operational readiness for training sweeps.

## Animation Prompt (Deck 07)

Create a 3Blue1Brown-style Manim animation (~30 seconds) titled **"From Full Fine-Tuning to QLoRA + Safe Runtime"**.
Scenes:
1. Full fine-tuning path with high memory footprint.
2. LoRA adapters reduce trainable update surface.
3. QLoRA combines quantized base + adapters.
4. Runtime preflight and fallback branching.
5. First safe generation output checkpoint.

## Presenter Pacing Notes

- Target `~2-4 min` per slide.
- Clip-ready slides: `5`, `8`, `22`.

## QA Checklist for This Deck

1. Slides count is exactly 30.
2. Hour boundary is exactly at slide 16.
3. Setup and fallback logic is explicit.
4. Bottom micro-takeaway line present on all slides.

## Detailed Hands-On Plan (Execution Link)

For exact lab sequencing, checkpoints, expected outputs, and fallback paths, use:
`/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/09_day3_hands_on_runbook_detailed.md`
