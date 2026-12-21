# Day 1-2 Hands-On Runbook (Detailed)

## Operating Model

- Session model per 90-min block: 65 min concept + 40 min guided hands-on + 15 min Q&A/debug.
- Deck model: 2 hours per deck, 30 slides total.
- Hands-on environment priority: free Colab first, fallback to CPU-safe mini runs.

## Global Preflight (Run at start of each day)

1. Confirm Colab runtime type and available RAM/GPU.
2. Install pinned packages for the day module.
3. Run smoke cell: import libraries, print versions, test one tensor op.
4. Check dataset path and write permissions.
5. Start a session log markdown cell for outputs/errors.

---

## Deck 01 (Hours 1-2) - Hands-On Execution

### Hour 1 lab (40 min)

1. Setup check (5 min): Python + torch + tokenizer import test.
2. Tensor warmup (10 min): create tensors, inspect shape/dtype/device, run add/matmul.
3. Mini forward pass (10 min): one linear layer + activation.
4. Loss/backward step (10 min): compute MSE and one optimizer step.
5. Debug burst (5 min): intentionally create shape mismatch and fix it.

Expected outputs:
- Clean import log.
- Printed tensor shape table.
- One decreasing loss step.

### Hour 2 lab (40 min)

1. Load tokenizer (5 min).
2. Tokenize 3 sample sentences (10 min).
3. Map tokens to IDs and inspect lengths (5 min).
4. Build tiny embedding lookup and cosine similarity check (10 min).
5. Run toy self-attention on 4-token input (10 min).

Expected outputs:
- Token list + IDs.
- Embedding vectors with nearest-neighbor intuition.
- Attention matrix and normalized weights.

---

## Deck 02 (Hours 3-4) - Hands-On Execution

### Hour 3 lab (40 min)

1. Build toy decoder block skeleton in PyTorch (10 min).
2. Apply causal mask on toy attention scores (10 min).
3. Add positional encoding signal and compare outputs (10 min).
4. Verify shape consistency across residual path (10 min).

Expected outputs:
- Correct masked attention matrix.
- Position-aware output difference demonstration.

### Hour 4 lab (40 min)

1. Load small model checkpoint (5 min).
2. Run same prompt with greedy, top-k, top-p (15 min).
3. Sweep temperature values (10 min).
4. Log coherence/diversity observations (10 min).

Expected outputs:
- Side-by-side generated texts by decode mode.
- Parameter-to-output behavior table.

---

## Deck 03 (Hours 5-6) - Hands-On Execution

### Hour 5 lab (40 min)

1. Controlled generation harness setup (10 min).
2. Decode setting matrix experiment (15 min).
3. Capture repetition/drift failure patterns (10 min).
4. Save run summary table (5 min).

Expected outputs:
- Configuration grid and qualitative outcomes.

### Hour 6 debug clinic (40 min)

1. Triage worksheet from symptoms (5 min).
2. Resolve environment/package issue (10 min).
3. Resolve OOM or runtime issue using reduced batch/length (10 min).
4. Resolve shape mismatch using print-shape checkpoints (10 min).
5. Re-run baseline after fixes (5 min).

Expected outputs:
- One debug report per team: issue, root cause, fix, validation.

---

## Deck 04 (Hours 7-8) - Hands-On Execution

### Hour 7 lab (40 min)

1. Explore dataset cards and sample quality (10 min).
2. Run dedup on tiny sample corpus (10 min).
3. Run toxicity/safety filter pass (10 min).
4. Build data quality summary table (10 min).

Expected outputs:
- Filtered mini-corpus and quality report.

### Hour 8 lab (40 min)

1. Simulate training logs (or tiny real run) (10 min).
2. Plot loss and throughput curves (10 min).
3. Trigger synthetic instability scenario (5 min).
4. Apply mitigation (lr/batch/warmup adjustment) (10 min).
5. Compare before/after metrics (5 min).

Expected outputs:
- Monitoring screenshot and corrected run trace.

---

## Deck 05 (Hours 9-10) - Hands-On Execution

### Hour 9 lab (40 min)

1. Convert raw QA pairs to chat template format (15 min).
2. Validate schema and role order (10 min).
3. Remove malformed records (5 min).
4. Export cleaned instruction dataset (10 min).

Expected outputs:
- Validated JSONL with chat-template records.

### Hour 10 lab (40 min)

1. Generate synthetic instruction-response pairs (15 min).
2. Run dedup and safety filters (10 min).
3. Score quality with simple heuristic/ranker (10 min).
4. Merge approved synthetic set into base dataset (5 min).

Expected outputs:
- Generated + filtered + merged dataset artifact.

---

## Deck 06 (Hours 11-12) - Hands-On Execution

### Hour 11 lab (40 min)

1. Run dedup pipeline on merged dataset (10 min).
2. Run decontamination checks (10 min).
3. Apply reward-threshold filter (10 min).
4. Produce final readiness checklist report (10 min).

Expected outputs:
- Final curated dataset + acceptance report.

### Hour 12 review/debug (40 min)

1. End-to-end dry run from source to final set (15 min).
2. Diagnose one intentionally planted drift issue (10 min).
3. Fix issue and re-validate metrics (10 min).
4. Team handoff report generation (5 min).

Expected outputs:
- Pass/fail report with corrected pipeline.

---

## Colab Render Commands for Animation Scripts

```bash
!apt-get update -qq
!apt-get install -y texlive-latex-extra texlive-fonts-extra texlive-latex-recommended texlive-science dvisvgm
!pip -q install manim
```

```bash
!manim -qm --format=gif /content/Deck01_Hours01_02_FoundationsToAttentionAnimation.py FoundationsToAttentionAnimation
!manim -qm --format=gif /content/Deck02_Hours03_04_TransformerCoreAnimation.py TransformerCoreAnimation
!manim -qm --format=gif /content/Deck03_Hours05_06_DebugSamplingAnimation.py DebugSamplingAnimation
!manim -qm --format=gif /content/Deck04_Hours07_08_PretrainingPipelineAnimation.py PretrainingPipelineAnimation
!manim -qm --format=gif /content/Deck05_Hours09_10_PostTrainingDataAnimation.py PostTrainingDataAnimation
!manim -qm --format=gif /content/Deck06_Hours11_12_QualityDebugAnimation.py QualityDebugAnimation
```

## Delivery Checklist (Instructor)

1. Deck prompt loaded and verified (30 slides).
2. Hands-on notebook tested once before session.
3. One fallback CPU-safe path prepared.
4. Debug worksheet template shared to learners.
5. Session outputs archived with timestamp.

## Generated Colab Notebooks (One per Experiment)

All files are in:
`/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/Colab_notebooks/day1_day2`

1. `H01_setup_tensors_trainingloop.ipynb`
2. `H02_tokenizer_embeddings_toy_attention.ipynb`
3. `H03_toy_decoder_and_positional_encoding.ipynb`
4. `H04_decoding_modes_and_temperature_sweep.ipynb`
5. `H05_generation_harness_and_failure_capture.ipynb`
6. `H06_debug_clinic_triage_and_fixes.ipynb`
7. `H07_dataset_exploration_dedup_safety.ipynb`
8. `H08_monitoring_instability_mitigation.ipynb`
9. `H09_chat_template_conversion_and_validation.ipynb`
10. `H10_synthetic_generation_filter_score_merge.ipynb`
11. `H11_dedup_decontam_reward_threshold.ipynb`
12. `H12_end_to_end_dryrun_drift_fix_handoff.ipynb`

Index notebook:
- `00_index_day1_day2_colabs.ipynb`
