# Deck 02 - Hours 3-4 (30 Slides)

## Deck Metadata

- Deck ID: `Deck 02`
- Hours: `Hour 3 + Hour 4`
- Title: `Transformer Core: Decoder Architecture, Positional Encoding, Multi-Head Attention, and Sampling`
- Slide count: `30` (15 per hour)
- Style: `3B1B-inspired`, dark background, geometric build-ups, low-text overlays
- Audience: `Beginner to early practitioner`

## Global Kimi Prompt (Deck-Level)

Create a premium 30-slide animated technical deck in 3Blue1Brown-inspired style titled **"Transformer Core: Decoder Architecture, Positional Encoding, Multi-Head Attention, and Sampling"**.

Hard constraints:
1. Exactly 30 slides.
2. Slides 1-15 cover Hour 3, slides 16-30 cover Hour 4.
3. Keep text minimal and high contrast.
4. Focus on animated flow diagrams, vector geometry, and progressive reveal.
5. Add one bottom micro-takeaway line per slide.
6. Keep key mechanism slides 30-second recap-clip compatible.

Visual system:
- Background: `#0B1020` to `#0F172A`
- Text: `#E2E8F0`
- Accents: cyan `#22D3EE`, blue `#3B82F6`, violet `#8B5CF6`, amber `#F59E0B`, green `#10B981`

## Slide-by-Slide Blueprint

### Hour 3 (Slides 1-15): Decoder Architecture and Positional Encoding

1. **Slide 1 - Hour 3 Mission: Inside Decoder-Only Models**
Prompt instruction: Show a compact roadmap from embeddings to logits with decoder block highlighted.
2. **Slide 2 - From Encoder-Decoder to Decoder-Only**
Prompt instruction: Animate architecture simplification where encoder path fades and decoder stack remains.
3. **Slide 3 - Decoder Block Bird's-Eye View**
Prompt instruction: Build one decoder block with masked attention, feed-forward, residuals, and norms.
4. **Slide 4 - Causal Mask Intuition**
Prompt instruction: Fill a triangular mask over an attention matrix to enforce no future-token access.
5. **Slide 5 - Residual Connections as Information Highways**
Prompt instruction: Show skip paths preserving signal while deep transforms refine features.
6. **Slide 6 - LayerNorm Stabilization Role**
Prompt instruction: Visualize activation distributions before and after normalization.
7. **Slide 7 - Feed-Forward Expansion/Compression**
Prompt instruction: Animate token vectors expanding to higher hidden size then projecting back.
8. **Slide 8 - Stacking Blocks: Depth and Capacity**
Prompt instruction: Grow from 1 block to N blocks and show richer context abstraction.
9. **Slide 9 - Positional Encoding Problem Statement**
Prompt instruction: Show permutation ambiguity when token order is removed.
10. **Slide 10 - Sinusoidal Positional Encoding Intuition**
Prompt instruction: Overlay sine/cosine waves of different frequencies onto token positions.
11. **Slide 11 - Rotary Perspective (Conceptual Preview)**
Prompt instruction: Rotate vector pairs in 2D planes to encode relative position effects.
12. **Slide 12 - Position + Embedding Fusion**
Prompt instruction: Animate addition of position signal to token embedding vectors.
13. **Slide 13 - Decoder Forward Pass Storyboard**
Prompt instruction: End-to-end flow: token IDs -> embeddings -> decoder stack -> logits.
14. **Slide 14 - Common Mistakes in Decoder Understanding**
Prompt instruction: Error cards for mask misuse, shape mismatch, and position-signal confusion.
15. **Slide 15 - Hour 3 Recap + Bridge to Multi-Head**
Prompt instruction: Recap block internals and transition arrow to multi-head and sampling.

### Hour 4 (Slides 16-30): Multi-Head Attention and Sampling Basics

16. **Slide 16 - Why Multiple Heads?**
Prompt instruction: Split one attention path into parallel heads capturing different relations.
17. **Slide 17 - Head-Specific Q/K/V Projections**
Prompt instruction: Show same token projected into separate subspaces per head.
18. **Slide 18 - Parallel Attention Computation**
Prompt instruction: Run several colored attention maps in parallel and compare patterns.
19. **Slide 19 - Concatenate and Project**
Prompt instruction: Merge head outputs and pass through output projection.
20. **Slide 20 - Attention Pattern Examples**
Prompt instruction: Display short-sequence examples with local, long-range, and delimiter focus.
21. **Slide 21 - Generation Loop Overview**
Prompt instruction: Animate autoregressive loop: prompt -> next token -> append -> repeat.
22. **Slide 22 - Greedy Decoding**
Prompt instruction: Always pick max-probability token and show deterministic but repetitive outcome.
23. **Slide 23 - Temperature Control**
Prompt instruction: Probability bars flatten or sharpen as temperature dial changes.
24. **Slide 24 - Top-k Sampling**
Prompt instruction: Keep top-k candidates, mask the rest, and sample from reduced set.
25. **Slide 25 - Top-p (Nucleus) Sampling**
Prompt instruction: Expand candidate set until cumulative probability threshold is reached.
26. **Slide 26 - Sampling Tradeoff Matrix**
Prompt instruction: Compare coherence, diversity, and risk across greedy/top-k/top-p/temperature.
27. **Slide 27 - Repetition and Degeneration Failure Modes**
Prompt instruction: Show loops and bland outputs when decoding settings are poor.
28. **Slide 28 - Practical Parameter Ranges**
Prompt instruction: Provide safe beginner ranges for temperature/top-k/top-p with visuals.
29. **Slide 29 - Live Demo Storyboard (Gemma-2B)**
Prompt instruction: Prompt once and render multiple decoding outputs side-by-side.
30. **Slide 30 - Hour 4 Recap + Day 1 Transition**
Prompt instruction: Summarize multi-head and sampling insights with debug-clinic handoff.

## Animation Prompt (Deck 02)

Use this as a copy-paste animation prompt:

Create a 3Blue1Brown-style Manim animation (~30 seconds) titled **"Decoder to Generation Loop"**.
Scenes:
1. Build a decoder block with masked attention and feed-forward.
2. Overlay positional signals and show order awareness.
3. Split into multi-head attention branches and recombine.
4. Run token-by-token generation loop.
5. Compare greedy vs top-p outputs with probability bars.

## Presenter Pacing Notes

- Target `~2-4 min` per slide.
- Clip-ready slides: `4`, `18`, `23`, `25`.
- Keep explanations intuition-first; reserve equations for narration.

## QA Checklist for This Deck

1. Slides count is exactly 30.
2. Hour boundary is exactly at slide 16.
3. One mechanism focus per slide.
4. Bottom micro-takeaway line on all slides.
5. Continuous visual language from Deck 01.

## Detailed Hands-On Plan (Execution Link)

For exact lab sequencing, checkpoints, expected outputs, and fallback paths, use:
`/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/08_day1_day2_hands_on_runbook_detailed.md`
