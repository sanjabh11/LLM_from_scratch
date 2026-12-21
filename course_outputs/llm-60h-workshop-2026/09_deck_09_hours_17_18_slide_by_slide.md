# Deck 09 - Hours 17-18 (30 Slides)

## Deck Metadata

- Deck ID: `Deck 09`
- Hours: `Hour 17 + Hour 18`
- Title: `Preference Alignment: Rejection Sampling, DPO Foundations, and Debug Clinic`
- Slide count: `30` (15 per hour)
- Style: `3B1B-inspired`, comparative signal flows, debug-first visualization
- Audience: `Beginner to early practitioner`

## Global Kimi Prompt (Deck-Level)

Create a premium 30-slide animated technical deck in 3Blue1Brown-inspired style titled **"Preference Alignment: Rejection Sampling, DPO Foundations, and Debug Clinic"**.

Hard constraints:
1. Exactly 30 slides.
2. Slides 1-15 cover Hour 17, slides 16-30 cover Hour 18.
3. Keep preference logic and DPO flow visually explicit.
4. Include concrete OOM/gradient debug remediation pathways.
5. Add one bottom micro-takeaway line per slide.

Visual system:
- Background: `#0B1020` to `#0F172A`
- Text: `#E2E8F0`
- Accents: cyan `#22D3EE`, blue `#3B82F6`, violet `#8B5CF6`, green `#10B981`, red `#EF4444`, amber `#F59E0B`

## Slide-by-Slide Blueprint

### Hour 17 (Slides 1-15): Preference Data and Rejection Sampling

1. **Slide 1 - Hour 17 Mission: Build Preference Signal**
Prompt instruction: Show transition from SFT outputs to ranked response pairs.
2. **Slide 2 - Why SFT Alone Plateaus**
Prompt instruction: Compare one-target supervision vs ranked preference supervision.
3. **Slide 3 - Candidate Generation Pipeline**
Prompt instruction: One prompt generating multiple outputs under varied decode settings.
4. **Slide 4 - Rejection Sampling Intuition**
Prompt instruction: Candidate pool filtering to keep high-quality response set.
5. **Slide 5 - Quality Scoring Dimensions**
Prompt instruction: Helpfulness, correctness, clarity, safety weighted scoring panel.
6. **Slide 6 - Chosen vs Rejected Pair Construction**
Prompt instruction: Side-by-side output ranking with pair export.
7. **Slide 7 - Preference Dataset Schema**
Prompt instruction: Prompt, chosen, rejected fields with validation checks.
8. **Slide 8 - Pair Quality Failure Modes**
Prompt instruction: Near-equal pairs, noisy labels, and contradictory preferences.
9. **Slide 9 - Data Balance for Preference Sets**
Prompt instruction: Topic/style diversity controls to avoid narrow alignment.
10. **Slide 10 - Practical Pair Audit Loop**
Prompt instruction: Random sample audit and disagreement resolution.
11. **Slide 11 - Hands-On Hour 17 Plan**
Prompt instruction: Step checklist for generating and scoring candidates.
12. **Slide 12 - Artifact Export Discipline**
Prompt instruction: Versioned preference JSON and scoring metadata logs.
13. **Slide 13 - Debug Pattern: Weak Preference Margins**
Prompt instruction: Diagnose low-signal pairs and refresh candidate pool.
14. **Slide 14 - DPO Readiness Gate**
Prompt instruction: Must-pass criteria before moving into DPO objective.
15. **Slide 15 - Hour 17 Recap**
Prompt instruction: Summarize preference-data quality principles.

### Hour 18 (Slides 16-30): DPO Practical and OOM/Gradient Debug

16. **Slide 16 - Hour 18 Mission: DPO + Stability**
Prompt instruction: Show DPO objective flow with runtime risk controls.
17. **Slide 17 - DPO Objective Intuition**
Prompt instruction: Policy/reference comparison and preference margin visualization.
18. **Slide 18 - Toy DPO Loss Walkthrough**
Prompt instruction: Chosen/rejected logit margins mapped to loss values.
19. **Slide 19 - Optional Mini DPO Trainer Path**
Prompt instruction: Conditional path when TRL stack is available.
20. **Slide 20 - DPO Hyperparameters**
Prompt instruction: Beta, LR, batch, sequence length effect diagram.
21. **Slide 21 - Monitoring DPO Training**
Prompt instruction: Loss trend, margin trend, and quality proxy dashboard.
22. **Slide 22 - OOM Failure Map**
Prompt instruction: Memory pressure sources and immediate mitigation controls.
23. **Slide 23 - Gradient Instability Map**
Prompt instruction: Spikes, NaNs, and clipping/lr correction path.
24. **Slide 24 - Debug Clinic Triage Flow**
Prompt instruction: symptom -> root cause -> fix -> validation loop.
25. **Slide 25 - Before/After Stability Comparison**
Prompt instruction: Unstable vs mitigated curve overlays.
26. **Slide 26 - Mini Assessment: DPO + Debug Decisions**
Prompt instruction: scenario cards for choosing correct intervention.
27. **Slide 27 - Day 3 Completion Checklist**
Prompt instruction: confirm SFT baseline + preference data + DPO readiness.
28. **Slide 28 - Transition to Day 4 Evaluation**
Prompt instruction: bridge from alignment training to formal evaluation module.
29. **Slide 29 - Day 3 Milestone Board**
Prompt instruction: mark completion status for Hours 13-18.
30. **Slide 30 - Hour 18 Recap**
Prompt instruction: summarize DPO fundamentals and stability safeguards.

## Animation Prompt (Deck 09)

Create a 3Blue1Brown-style Manim animation (~30 seconds) titled **"Preference Pair to Stable DPO Update"**.
Scenes:
1. Prompt -> multiple candidates -> ranking.
2. Chosen/rejected pair formation.
3. DPO margin and loss update flow.
4. OOM/gradient alerts appear in training loop.
5. Mitigation controls restore stable alignment updates.

## Presenter Pacing Notes

- Target `~2-4 min` per slide.
- Clip-ready slides: `4`, `18`, `24`.

## QA Checklist for This Deck

1. Slides count is exactly 30.
2. Hour boundary is exactly at slide 16.
3. Preference construction and DPO debugging are explicit.
4. Bottom micro-takeaway line present on all slides.

## Detailed Hands-On Plan (Execution Link)

For exact lab sequencing, checkpoints, expected outputs, and fallback paths, use:
`/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/09_day3_hands_on_runbook_detailed.md`
