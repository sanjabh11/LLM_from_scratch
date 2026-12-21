# Deck 04 - Hours 7-8 (30 Slides)

## Deck Metadata

- Deck ID: `Deck 04`
- Hours: `Hour 7 + Hour 8`
- Title: `Pre-Training Systems: Data Curation, Distributed Basics, and Monitoring`
- Slide count: `30` (15 per hour)
- Style: `3B1B-inspired`, pipeline visuals and systems-level flow maps
- Audience: `Beginner to early practitioner`

## Global Kimi Prompt (Deck-Level)

Create a premium 30-slide animated technical deck in 3Blue1Brown-inspired style titled **"Pre-Training Systems: Data Curation, Distributed Basics, and Monitoring"**.

Hard constraints:
1. Exactly 30 slides.
2. Slides 1-15 cover Hour 7, slides 16-30 cover Hour 8.
3. Keep flowchart-driven explanations and avoid text walls.
4. Include practical tradeoff visuals and checkpoint logic.
5. One micro-takeaway per slide.

## Slide-by-Slide Blueprint

### Hour 7 (Slides 1-15): Data Curation for Pre-Training

1. **Slide 1 - Hour 7 Mission: Data Defines Model Ceiling**
Prompt instruction: Show model quality bounded by data quality envelope.
2. **Slide 2 - Pre-Training Data Sources**
Prompt instruction: Source-map of web, books, code, papers, and domain corpora.
3. **Slide 3 - Collection Pipeline**
Prompt instruction: Crawl -> parse -> normalize -> store pipeline animation.
4. **Slide 4 - Deduplication Intuition**
Prompt instruction: Overlapping document clusters collapse into unique sets.
5. **Slide 5 - Quality Scoring Layers**
Prompt instruction: Heuristic scores, classifier scores, and human spot checks.
6. **Slide 6 - Toxicity and Safety Filters**
Prompt instruction: Content safety gates with pass/fail paths.
7. **Slide 7 - Language and Domain Balancing**
Prompt instruction: Pie charts reweighted toward target task balance.
8. **Slide 8 - Token Budget and Sequence Packing**
Prompt instruction: Packing strategy maximizing useful token throughput.
9. **Slide 9 - Data Versioning**
Prompt instruction: Immutable snapshots and lineage arrows for reproducibility.
10. **Slide 10 - Leakage and Contamination Risk**
Prompt instruction: Benchmark overlap alert path and mitigation.
11. **Slide 11 - Why Curation Beats Scale Alone**
Prompt instruction: Quality-adjusted data volume comparison chart.
12. **Slide 12 - Hands-On Source Exploration Plan**
Prompt instruction: Guided walkthrough to inspect dataset cards and samples.
13. **Slide 13 - Common Curation Mistakes**
Prompt instruction: Over-filtering, under-filtering, and imbalance pitfalls.
14. **Slide 14 - Practical Checklist Before Training**
Prompt instruction: Must-pass checks for schema, language, and safety.
15. **Slide 15 - Hour 7 Recap**
Prompt instruction: Summarize "collect, clean, balance, verify" loop.

### Hour 8 (Slides 16-30): Distributed Basics, Optimizers, and Monitoring

16. **Slide 16 - Why Not Train From Scratch (Usually)**
Prompt instruction: Cost and risk comparison between pretraining and adaptation.
17. **Slide 17 - Distributed Training Concepts**
Prompt instruction: Data parallel and model parallel visual comparison.
18. **Slide 18 - Throughput, Latency, and Utilization**
Prompt instruction: System metrics triangle and bottleneck migration.
19. **Slide 19 - Batch Size and Gradient Accumulation**
Prompt instruction: Effective batch build-up across micro-steps.
20. **Slide 20 - Learning Rate Schedules**
Prompt instruction: Warmup, cosine decay, and constant schedule overlays.
21. **Slide 21 - Optimizer Families at a Glance**
Prompt instruction: SGD vs Adam-style optimizer update behaviors.
22. **Slide 22 - Stability Signals During Training**
Prompt instruction: Healthy vs unstable loss curve trajectories.
23. **Slide 23 - Monitoring Dashboard Blueprint**
Prompt instruction: GPU memory, step time, loss, and eval metrics panel.
24. **Slide 24 - Early Warning Alerts**
Prompt instruction: Divergence, NaNs, and data corruption detection flow.
25. **Slide 25 - Checkpointing Strategy**
Prompt instruction: Save cadence, best-checkpoint logic, and rollback branch.
26. **Slide 26 - Cost-Aware Training Planning**
Prompt instruction: Budget timeline with compute-hour burn visualization.
27. **Slide 27 - Hands-On Monitoring Exercise**
Prompt instruction: Learner traces logs and identifies first anomaly.
28. **Slide 28 - Debug Playbook for Instability**
Prompt instruction: "symptom -> likely cause -> immediate fix" ladder.
29. **Slide 29 - Transition to Post-Training Data**
Prompt instruction: Move from pretraining corpus to instruction/preference data.
30. **Slide 30 - Hour 8 Recap**
Prompt instruction: Wrap-up on systems awareness and risk control.

## Animation Prompt (Deck 04)

Create a 3Blue1Brown-style Manim animation (~30 seconds) titled **"Data to Stable Training Loop"**.
Scenes:
1. Raw corpus ingestion and filtering gates.
2. Dedup and balancing passes.
3. Distributed training shards feeding model updates.
4. Live monitoring panel with loss and utilization.
5. Alert-triggered rollback to safe checkpoint.

## Presenter Pacing Notes

- Target `~2-4 min` per slide.
- Clip-ready slides: `4`, `17`, `24`.

## QA Checklist for This Deck

1. Slides count is exactly 30.
2. Hour boundary is exactly at slide 16.
3. Curation and monitoring both have actionable checklists.
4. Bottom micro-takeaway line present on all slides.

## Detailed Hands-On Plan (Execution Link)

For exact lab sequencing, checkpoints, expected outputs, and fallback paths, use:
`/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/08_day1_day2_hands_on_runbook_detailed.md`
