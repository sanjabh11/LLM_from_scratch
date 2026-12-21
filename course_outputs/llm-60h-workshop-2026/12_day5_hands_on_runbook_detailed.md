# Day 5 Hands-On Runbook (Hours 25-30)

## Scope

This runbook defines the capstone execution workflow:
- Hour 25: capstone kickoff and scope lock.
- Hour 26: dataset prep and formatting.
- Hour 27: capstone SFT execution.
- Hour 28: capstone DPO alignment.
- Hour 29: quantization and merge execution.
- Hour 30: evaluation, presentation, and debug closeout.

## Global Quality Gates

1. Acceptance criteria are fixed before each stage starts.
2. Every run has a config hash and artifact ID.
3. Every stage has one fallback path executed if primary fails twice.
4. Baseline vs candidate comparison is preserved for all major decisions.
5. Final report includes limitations and unresolved risks.

## Hour 25 Lab: Scope Lock + Execution Manifest

- Objective: lock capstone scope and executable plan.
- Primary path:
1. Define target task behavior and constraints.
2. Select baseline model under Colab limits.
3. Create execution manifest with stage-level checkpoints.
4. Run baseline smoke generation on fixed prompts.
- Expected outputs:
- `h25_scope_manifest.md`
- `h25_baseline_smoke.json`
- Fallback path:
- If baseline fails, swap to smaller validated model and keep same prompt pack.

## Hour 26 Lab: Dataset Build + Validation

- Objective: produce SFT-ready dataset and data card.
- Primary path:
1. Ingest and normalize source records.
2. Convert to strict chat template format.
3. Run schema, dedup, and contamination checks.
4. Freeze train/validation split and dataset hash.
- Expected outputs:
- `h26_dataset_train.json`
- `h26_dataset_val.json`
- `h26_data_card.md`
- Fallback path:
- If data volume/quality is low, generate synthetic examples and filter with strict audit.

## Hour 27 Lab: Capstone SFT

- Objective: obtain stable SFT checkpoint.
- Primary path:
1. Run short pilot SFT (sanity pass).
2. If stable, run full SFT with monitored checkpoints.
3. Capture loss and probe outputs every defined interval.
4. Select best checkpoint by validation trend.
- Expected outputs:
- `h27_sft_metrics.json`
- `h27_sft_best_checkpoint.txt`
- Fallback path:
- If unstable/OOM, reduce model size, sequence length, and steps; preserve logs.

## Hour 28 Lab: Capstone DPO

- Objective: align SFT checkpoint with preference signals.
- Primary path:
1. Validate prompt/chosen/rejected schema.
2. Run DPO pilot and inspect margin/loss trend.
3. Run full DPO only if pilot gate passes.
4. Save aligned checkpoint and eval probes.
- Expected outputs:
- `h28_dpo_metrics.json`
- `h28_aligned_checkpoint.txt`
- Fallback path:
- If DPO stack fails, run rejection-sampling improvement loop with evaluation logs.

## Hour 29 Lab: Quantize + Merge

- Objective: produce final deployment candidate(s).
- Primary path:
1. Quantize aligned checkpoint and run smoke tests.
2. Build merge candidate(s) with deterministic manifests.
3. Benchmark candidates on fixed prompt subset.
4. Select candidate using threshold matrix.
- Expected outputs:
- `h29_quant_metrics.json`
- `h29_merge_manifest.json`
- `h29_candidate_decision.md`
- Fallback path:
- If quant/merge fails, use aligned checkpoint and document runtime limits.

## Hour 30 Lab: Final Evaluation + Presentation + Debug

- Objective: finalize evidence-backed capstone output.
- Primary path:
1. Execute final benchmark + qualitative test set.
2. Build error bucket summary and residual-risk note.
3. Package reproducibility bundle (configs, scripts, reports, IDs).
4. Build presentation summary with method, results, and limits.
- Expected outputs:
- `h30_final_eval_report.md`
- `h30_error_buckets.csv`
- `h30_repro_bundle_index.md`
- `h30_presentation_summary.md`
- Fallback path:
- If live tooling breaks, use cached validated outputs and deterministic scoring script.

## Debug Protocol (Capstone Triage)

1. Log failure symptom with stage and artifact ID.
2. Classify: environment, data, training, evaluation, or packaging.
3. Apply one minimal fix and rerun smallest viable subset.
4. Re-check acceptance gate for the stage.
5. Record resolution and rationale in run log.

## Day 5 Completion Criteria

1. One final selected model artifact with clear selection rationale.
2. Reproducibility bundle is complete and internally consistent.
3. Final evaluation includes both quantitative and qualitative evidence.
4. Known limitations and fallback operating mode are documented.
