# Deck 01 - Hours 1-2 (30 Slides)

## Deck Metadata

- Deck ID: `Deck 01`
- Hours: `Hour 1 + Hour 2`
- Title: `LLM Foundations: Python/NN Refresh + Tokenization & Attention Basics`
- Slide count: `30` (15 per hour)
- Style: `3B1B-inspired`, dark background, glowing vectors/arrows, progressive builds, minimal text
- Audience: `Beginner to early practitioner`

## Global Kimi Prompt (Deck-Level)

Create a premium 30-slide animated technical deck in 3Blue1Brown-inspired style titled **"LLM Foundations: Python/NN Refresh + Tokenization & Attention Basics"**.

Hard constraints:
1. Exactly 30 slides.
2. Slides 1-15 cover Hour 1, slides 16-30 cover Hour 2.
3. Keep on-slide text concise and high contrast.
4. Favor vector/flow/geometry animations over text-heavy layouts.
5. Every slide must include one bottom micro-takeaway line.
6. Complex mechanism slides should be 30-second clip-compatible.

Visual system:
- Background: near-black gradient (`#0B1020` to `#0F172A`)
- Primary text: off-white (`#E2E8F0`)
- Accent colors: cyan (`#22D3EE`), blue (`#3B82F6`), violet (`#8B5CF6`), amber (`#F59E0B`)
- Use glow effects only for data flow and emphasis.

## Slide-by-Slide Blueprint

### Hour 1 (Slides 1-15): Python/NN Fundamentals Refresh

1. **Slide 1 - Welcome and 60-Hour Roadmap**  
Prompt instruction: Animate a course-map arc from fundamentals to capstones with a glowing path and "Today: Foundations" marker.

2. **Slide 2 - Why This Refresh Matters for LLMs**  
Prompt instruction: Show dependency graph linking Python, tensors, optimization, and transformers; highlight failure when foundations are weak.

3. **Slide 3 - Python Objects to Numerical Thinking**  
Prompt instruction: Morph variables/lists/dicts into matrix blocks to show transition from general programming to ML computation.

4. **Slide 4 - NumPy Arrays as Data Planes**  
Prompt instruction: Build 1D->2D->3D array cubes with axis labels and animated slicing.

5. **Slide 5 - Pandas to Model Input Bridge**  
Prompt instruction: Animate dataframe columns becoming clean feature tensors through preprocess arrows.

6. **Slide 6 - Tensor Intuition: Shape, Dtype, Device**  
Prompt instruction: Display three synchronized panels showing shape mismatches, dtype conflicts, and CPU/GPU placement.

7. **Slide 7 - Tensor Operations as Geometry**  
Prompt instruction: Visualize add/matmul/broadcast as geometric transforms on vectors and grids.

8. **Slide 8 - Dataset and Dataloader Pipeline**  
Prompt instruction: Conveyor-belt animation of samples -> batches -> shuffled mini-batches with throughput indicators.

9. **Slide 9 - Minimal Neural Network Block**  
Prompt instruction: Layer-by-layer build of input, hidden, and output nodes with weighted edge glow.

10. **Slide 10 - Forward Pass Flow**  
Prompt instruction: Token-like inputs move through linear layers and activation gates; show intermediate tensor shapes.

11. **Slide 11 - Loss as Distance to Target**  
Prompt instruction: Two output distributions and target distribution converge via animated distance reduction.

12. **Slide 12 - Backprop Intuition**  
Prompt instruction: Reverse-flow arrows carry error signals backward with edge thickness showing gradient magnitude.

13. **Slide 13 - Gradient Descent Landscape**  
Prompt instruction: Ball rolling on a 3D loss surface; compare stable vs unstable learning rate paths.

14. **Slide 14 - Common Beginner Pitfalls**  
Prompt instruction: Split-screen error cards (shape mismatch, exploding loss, wrong device) with direct fixes.

15. **Slide 15 - Hour 1 Recap + Lab Handoff**  
Prompt instruction: Summarize five core checkpoints as illuminated milestones and transition arrow to tokenization.

### Hour 2 (Slides 16-30): Tokenization and Self-Attention Intro

16. **Slide 16 - The Text-to-Numbers Problem**  
Prompt instruction: Raw sentence dissolves into numeric stream; mark ambiguity and need for tokenization.

17. **Slide 17 - Tokenization Families at a Glance**  
Prompt instruction: Word-level, char-level, subword tracks compared as branching rails with tradeoff badges.

18. **Slide 18 - BPE Merge Intuition**  
Prompt instruction: Animate frequent pair merges over iterations; show vocabulary growth counter.

19. **Slide 19 - Token IDs and Vocabulary Lookup**  
Prompt instruction: Tokens map into ID table, then into embedding table row selection.

20. **Slide 20 - Special Tokens and Sequence Control**  
Prompt instruction: `<BOS>`, `<EOS>`, `<PAD>` act as control beacons shaping sequence boundaries.

21. **Slide 21 - From One-Hot to Dense Embeddings**  
Prompt instruction: Sparse one-hot vectors collapse into dense vectors in lower-dimensional manifold.

22. **Slide 22 - Semantic Geometry of Embeddings**  
Prompt instruction: Word points in 2D/3D space cluster by meaning; analogy vector arrows appear.

23. **Slide 23 - Context Window and Positional Need**  
Prompt instruction: Sliding context frame over token stream; older tokens fade to show context limits.

24. **Slide 24 - Self-Attention as Weighted Lookup**  
Prompt instruction: Queries fire toward keys; returned values combine with soft glow weighted by scores.

25. **Slide 25 - Q/K/V Construction Intuition**  
Prompt instruction: Same token embedding projected into three colored spaces (Q blue, K cyan, V violet).

26. **Slide 26 - Attention Score Matrix Build**  
Prompt instruction: Matrix fills cell-by-cell as dot products are computed between query/key vectors.

27. **Slide 27 - Softmax as Probability Shaping**  
Prompt instruction: Raw attention bars transform into normalized probabilities with temperature dial comparison.

28. **Slide 28 - Multi-Token Information Mixing**  
Prompt instruction: Weighted value vectors sum into contextualized token outputs with animated blend paths.

29. **Slide 29 - Toy Attention Walkthrough**  
Prompt instruction: Stepwise toy example with 4 tokens showing score->softmax->weighted sum pipeline.

30. **Slide 30 - Hour 2 Recap + Next-Hour Bridge**  
Prompt instruction: Final synthesis: tokenization -> embeddings -> attention; bridge arrow to decoder architecture.

## Presenter Pacing Notes

- Target `~2-4 min` per slide.
- Use slides `13`, `24`, and `27` as clip-ready 30-second recap animations.
- Keep spoken narration heavy; keep slide text short.

## QA Checklist for This Deck

1. Slides count is exactly 30.
2. Hour boundary is exactly at slide 16.
3. No slide exceeds one major concept.
4. Every slide includes a bottom micro-takeaway line.
5. Visual continuity preserved across both hours.

## Detailed Hands-On Plan (Execution Link)

For exact lab sequencing, checkpoints, expected outputs, and fallback paths, use:
`/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/08_day1_day2_hands_on_runbook_detailed.md`
