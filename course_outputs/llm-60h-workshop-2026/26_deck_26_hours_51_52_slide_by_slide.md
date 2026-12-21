# Deck 26 - Hours 51-52 (30 Slides)

## Deck Metadata

- Deck ID: `Deck 26`
- Hours: `Hour 51 + Hour 52`
- Title: `LLM Security Threat Modeling and Garak Testing`
- Slide count: `30` (15 per hour)
- Style: `3B1B-inspired`, threat maps + red-team test pipelines
- Audience: `Beginner to early practitioner`

## Global Kimi Prompt (Deck-Level)

Create a premium 30-slide animated technical deck in 3Blue1Brown-inspired style titled **"LLM Security Threat Modeling and Garak Testing"**.

Hard constraints:
1. Exactly 30 slides.
2. Slides 1-15 cover Hour 51, slides 16-30 cover Hour 52.
3. Keep security claims conservative, testable, and evidence-based.
4. Include explicit hands-on fallback paths for security tool failures.
5. Add one bottom micro-takeaway line per slide.

Visual system:
- Background: `#0B1020` to `#0F172A`
- Text: `#E2E8F0`
- Accents: cyan `#22D3EE`, blue `#3B82F6`, violet `#8B5CF6`, green `#10B981`, amber `#F59E0B`, red `#EF4444`

## Slide-by-Slide Blueprint

### Hour 51 (Slides 1-15): Security Threat Modeling

1. **Slide 1 - Hour 51 Mission: Model and Prioritize LLM Security Risks**
Prompt instruction: Show threat modeling loop from assets to mitigations.
2. **Slide 2 - LLM Security Surface Overview**
Prompt instruction: Identify model, prompt, tool, data, and infra attack surfaces.
3. **Slide 3 - Prompt Injection Threats**
Prompt instruction: Map direct/indirect injection vectors and consequences.
4. **Slide 4 - Jailbreak and Policy Evasion**
Prompt instruction: Show adversarial prompt patterns and guardrail bypass routes.
5. **Slide 5 - Data Exfiltration Risks**
Prompt instruction: Trace leakage paths from context/tool outputs.
6. **Slide 6 - Tool Abuse and Action Hijacking**
Prompt instruction: Visualize unsafe tool invocation chains.
7. **Slide 7 - Supply Chain and Model Artifact Risks**
Prompt instruction: Cover compromised models, dependencies, and runtime images.
8. **Slide 8 - Threat Severity and Likelihood Scoring**
Prompt instruction: Build risk matrix with impact and exploitability axes.
9. **Slide 9 - Security Controls by Layer**
Prompt instruction: Input filtering, policy checks, sandboxing, and monitoring controls.
10. **Slide 10 - Defense-in-Depth Reference Architecture**
Prompt instruction: Layered control stack around model and tools.
11. **Slide 11 - Incident Response Basics for LLM Apps**
Prompt instruction: Detect, contain, eradicate, and recover workflow.
12. **Slide 12 - Hands-On Plan: Threat Modeling Workshop**
Prompt instruction: Build risk register for a sample LLM application.
13. **Slide 13 - Debug Pattern: False Confidence in Single Guardrail**
Prompt instruction: Identify control gaps and add layered mitigations.
14. **Slide 14 - Fallback Path: Incomplete Threat Data**
Prompt instruction: Use conservative default controls and staged rollout.
15. **Slide 15 - Hour 51 Recap**
Prompt instruction: Summarize practical threat-modeling approach.

### Hour 52 (Slides 16-30): Garak Security Testing and Defenses

16. **Slide 16 - Hour 52 Mission: Execute Repeatable LLM Red-Team Tests**
Prompt instruction: Show Garak test flow and remediation loop.
17. **Slide 17 - Garak Testing Framework Overview**
Prompt instruction: Explain probes, detectors, and scoring outputs.
18. **Slide 18 - Test Scope and Baseline Configuration**
Prompt instruction: Define models, endpoints, and risk categories under test.
19. **Slide 19 - Running Garak Probe Suites**
Prompt instruction: Execute selected probes and capture raw findings.
20. **Slide 20 - Findings Interpretation and Triage**
Prompt instruction: Rank findings by severity and reproducibility.
21. **Slide 21 - Mapping Findings to Mitigations**
Prompt instruction: Link each issue to concrete control actions.
22. **Slide 22 - Post-Mitigation Re-Test Loop**
Prompt instruction: Re-run probes to verify risk reduction.
23. **Slide 23 - Security Regression Guardrails**
Prompt instruction: Add recurring tests to CI/deployment pipeline.
24. **Slide 24 - Hands-On Lab: Garak Mini Assessment**
Prompt instruction: Run reduced probe set and produce mitigation report.
25. **Slide 25 - Debug Pattern: Noisy or Non-Reproducible Findings**
Prompt instruction: Stabilize prompt/test environment and rerun controlled subsets.
26. **Slide 26 - Fallback Path: Garak Toolchain Failure**
Prompt instruction: Use manual red-team prompt suite with structured scoring.
27. **Slide 27 - Readiness Gate for Final Review Module**
Prompt instruction: Confirm security baseline before final day review.
28. **Slide 28 - Transition to Day 9 Review and Prep**
Prompt instruction: Bridge security outputs into capstone readiness checks.
29. **Slide 29 - Day 9 Progress Snapshot**
Prompt instruction: Mark threat modeling and security testing complete.
30. **Slide 30 - Hour 52 Recap**
Prompt instruction: Confirm security testing and mitigation workflow readiness.

## Animation Prompt (Deck 26)

Create a 3Blue1Brown-style Manim animation (~30 seconds) titled **"Threat Model to Garak Re-Test Loop"**.
Scenes:
1. Attack surfaces are mapped across LLM application layers.
2. Risk matrix prioritizes top security threats.
3. Garak probes execute and findings are classified.
4. Mitigations are applied and re-tested.
5. Security gate confirms readiness for final review.

## Presenter Pacing Notes

- Target `~2-4 min` per slide.
- Clip-ready slides: `8`, `19`, `25`.

## QA Checklist for This Deck

1. Slides count is exactly 30.
2. Hour boundary is exactly at slide 16.
3. Each slide centers one primary concept/action.
4. Hands-on fallback path is explicit in both hours.
5. Bottom micro-takeaway line present on all slides.

## Detailed Hands-On Plan (Execution Link)

For exact lab sequencing, checkpoints, expected outputs, and fallback paths, use:
`/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/20_day9_hands_on_runbook_detailed.md`
