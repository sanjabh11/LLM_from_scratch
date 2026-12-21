# Day 3 Hands-On Runbook (Detailed)

## Operating Model

- Session model per 90-min block: 65 min concept + 40 min guided hands-on + 15 min Q&A/debug.
- Day 3 scope: Hours 13-18.
- Delivery objective: transition from theory to controlled SFT + preference alignment + DPO debug readiness.
- Runtime priority: free Colab compatible defaults with GPU-aware optional paths.

## Global Preflight (Run at start of Day 3)

1. Confirm runtime type (CPU/GPU) and available VRAM.
2. Install baseline dependencies and test imports.
3. Run smoke tensor cell and write session log.
4. Create output directory and artifact policy.
5. Confirm fallback plan: if GPU/QLoRA path fails, proceed via tiny-model LoRA path.

---

## Deck 07 (Hours 13-14) - Hands-On Execution

### Hour 13 lab (40 min): SFT methods + PEFT/LoRA/QLoRA

1. Build baseline tiny CausalLM setup (5 min).
2. Measure full fine-tune trainable parameter count (8 min).
3. Attach LoRA adapters and re-measure trainable params (10 min).
4. Compare estimated memory footprint full vs LoRA (7 min).
5. Optional QLoRA block if bitsandbytes + GPU available (10 min).

Expected outputs:
- Parameter-count comparison table.
- Full-vs-LoRA memory estimate summary.
- QLoRA availability status and path decision.

### Hour 14 lab (40 min): Unsloth setup + first safe run

1. Attempt Unsloth install and import check (10 min).
2. If Unsloth available: run minimal safe setup path (10 min).
3. If unavailable: use fallback Transformers path (10 min).
4. Run one short prompt-generation smoke run (10 min).

Expected outputs:
- Environment report (`unsloth_available` true/false).
- First successful generation output.
- Logged fallback decision if Unsloth not available.

---

## Deck 08 (Hours 15-16) - Hands-On Execution

### Hour 15 lab (40 min): Hyperparameters, schedules, monitoring

1. Define tiny instruction dataset and fixed split (5 min).
2. Run short training sweeps for LR/batch combinations (15 min).
3. Track step-loss and throughput proxies (10 min).
4. Plot and compare run curves (10 min).

Expected outputs:
- Sweep table (`lr`, `batch`, `final_loss`, runtime).
- Loss curves and best-run selection.

### Hour 16 lab (40 min): Short SFT run + curve reading

1. Run one controlled short SFT loop with selected params (15 min).
2. Save loss history and moving-average trend (10 min).
3. Evaluate on tiny validation prompts (10 min).
4. Write interpretation notes: healthy vs risky curve patterns (5 min).

Expected outputs:
- `hour16_loss_curve.csv`.
- Validation generation samples.
- Curve interpretation checklist.

---

## Deck 09 (Hours 17-18) - Hands-On Execution

### Hour 17 lab (40 min): Preference data + rejection sampling intro

1. Generate candidate responses per prompt using varied decode settings (12 min).
2. Apply heuristic quality scorer and rank candidates (10 min).
3. Build chosen/rejected preference pairs (10 min).
4. Export preference dataset artifact (8 min).

Expected outputs:
- Preference pair JSON dataset.
- Rejection-sampling summary table.

### Hour 18 lab (40 min): DPO practical + OOM/gradient debug clinic

1. Compute and visualize toy DPO objective on chosen/rejected logits (10 min).
2. Run optional mini DPO trainer path if TRL stack available (10 min).
3. Trigger and diagnose OOM-like and gradient instability scenarios (10 min).
4. Apply mitigation (sequence/batch/lr/clipping) and re-check stability (10 min).

Expected outputs:
- DPO loss trend or simulated trend plot.
- Debug report with root cause + fix + validation.

---

## Generated Colab Notebooks (One per Experiment)

Base folder:
`/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/Colab_notebooks/day3`

1. `H13_sft_peft_lora_qlora_foundations.ipynb`
2. `H14_unsloth_setup_safe_colab_run.ipynb`
3. `H15_hyperparams_schedules_monitoring.ipynb`
4. `H16_short_sft_run_and_curve_reading.ipynb`
5. `H17_preference_data_and_rejection_sampling.ipynb`
6. `H18_dpo_practical_and_debug_clinic.ipynb`

Index notebook:
- `00_index_day3_colabs.ipynb`

## Day 3 Quality Gates

1. Exactly 7 notebooks generated (6 hour notebooks + 1 index).
2. Every notebook has setup, execution, artifact save, and expected-output checklist cells.
3. Every notebook includes fallback logic for limited Colab resources.
4. Notebook JSON validity (`nbformat=4`).
5. Code-cell syntax check passes after Colab magic normalization.
6. Each notebook writes at least one artifact under `/content/day3_outputs`.
