# Day 4 Hands-On Runbook (Hours 19-24)

## Scope

This runbook defines reproducible labs for Day 4:
- Hour 19: Evaluation framework setup.
- Hour 20: LM-Eval run + error analysis.
- Hour 21: Quantization theory-to-practice prep.
- Hour 22: 4-bit quantization practical.
- Hour 23: Merge and test-time-compute setup.
- Hour 24: SLERP candidate evaluation and capstone readiness.

All labs include fallback paths for free Colab failures.

## Quality Gates (Applied to Every Lab)

1. Fixed seed and fixed prompt/test set.
2. Artifact names include date, model id, and config hash.
3. One baseline and one candidate output table saved.
4. Failure mode log filled before moving to next hour.
5. Fallback path executed if primary path fails twice.

## Hour 19 Lab: Minimal Evaluation Harness

- Objective: Build a deterministic local eval script with 20 fixed prompts.
- Primary path:
1. Load baseline checkpoint and fixed prompt pack.
2. Generate outputs with fixed decoding config.
3. Score outputs with rubric fields: format, factuality, completeness, safety.
4. Save `h19_eval_baseline_report.json`.
- Expected outputs:
- Score table with per-item and aggregate metrics.
- Prompt-output-score triplets persisted to disk.
- Fallback path:
- If model load fails, use cached generations and run scoring pipeline only.

## Hour 20 Lab: LM-Eval + Error Analysis

- Objective: Compare baseline vs tuned checkpoint and triage errors.
- Primary path:
1. Run LM-Eval on selected lightweight tasks.
2. Export baseline and candidate score reports.
3. Build error bucket sheet from failed samples.
4. Rank top-3 failure buckets by frequency.
- Expected outputs:
- `h20_lmeval_delta_report.md`
- `h20_error_triage.csv`
- Fallback path:
- If LM-Eval stack fails, run custom fixed-prompt benchmark notebook and keep same error bucket schema.

## Hour 21 Lab: Quantization Preflight

- Objective: Validate quantization prerequisites before conversion.
- Primary path:
1. Verify tokenizer/model compatibility and architecture metadata.
2. Estimate memory budget across FP16/INT8/4-bit.
3. Run baseline inference benchmark for reference.
4. Save preflight checklist.
- Expected outputs:
- `h21_quant_preflight.md`
- `h21_baseline_runtime.json`
- Fallback path:
- If GPU is unavailable, run CPU micro-benchmark with reduced prompt set.

## Hour 22 Lab: 4-bit Conversion and Runtime Test

- Objective: Produce and validate one quantized artifact.
- Primary path:
1. Convert model to deployable format (GGUF or equivalent).
2. Run quantized inference on fixed prompt pack.
3. Compare latency, throughput, and quality to baseline.
4. Save ship/reject decision with threshold rule.
- Expected outputs:
- `h22_quantized_metrics.json`
- `h22_quant_decision.md`
- Fallback path:
- If conversion fails, load pre-quantized model or transformers 4-bit path and run reduced benchmark.

## Hour 23 Lab: Merge Candidate Setup

- Objective: Build two merge candidates with explicit parameter logs.
- Primary path:
1. Validate source checkpoint compatibility.
2. Create SLERP candidate A and B with different weights.
3. Run smoke tests for both candidates.
4. Save merge manifest.
- Expected outputs:
- `h23_merge_manifest.json`
- `h23_smoke_test.md`
- Fallback path:
- If merge toolchain fails, keep separate models and configure task router policy.

## Hour 24 Lab: Merge Evaluation + TTC Overlay

- Objective: Select deployable candidate and prepare capstone handoff.
- Primary path:
1. Evaluate candidate A/B on fixed benchmark subset.
2. Apply one TTC strategy to best candidate.
3. Measure quality-latency delta.
4. Produce capstone readiness checklist.
- Expected outputs:
- `h24_merge_eval_report.md`
- `h24_ttc_delta.json`
- `h24_capstone_readiness.md`
- Fallback path:
- If no candidate is stable, ship policy-routed dual-model setup with documented constraints.

## Debug Protocol (15-Min Triage Loop)

1. Record failure symptom and failing cell/command.
2. Classify failure: environment, data, model, metric, or tooling.
3. Apply minimal change fix and rerun smallest reproducible subset.
4. Confirm outputs match expected schema.
5. Log resolution and proceed.

## Day 4 Completion Criteria

1. Baseline vs candidate eval deltas are saved and reproducible.
2. One validated quantized artifact exists or fallback benchmark is documented.
3. One merge/TTC decision is documented with threshold logic.
4. Capstone readiness checklist is complete with known risks.
