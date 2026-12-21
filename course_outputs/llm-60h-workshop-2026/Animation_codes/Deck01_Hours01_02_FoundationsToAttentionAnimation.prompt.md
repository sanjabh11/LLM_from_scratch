# Manim Prompt - Deck 01 (Hours 1-2)

Create a 3Blue1Brown-style Manim Community Edition animation (~30 seconds) titled **"Foundations to Attention"** with a dark background and smooth transitions.

Scene plan:
1. Show a roadmap from Python/Tensors -> Neural Network Training Loop -> Tokenization/Attention.
2. Animate a batch tensor flowing through a tiny neural network to produce a prediction.
3. Visualize loss reduction using gradient descent intuition on a curve.
4. Show BPE-style token merges from text to subword units.
5. Show Query/Key/Value projections, attention score matrix, and softmax weighting.

Style constraints:
- Use clean geometry, minimal text, and high-contrast colors.
- Keep each scene intuitive first, equations optional.
- Prefer Create/FadeIn/Transform/Circumscribe animations.
- Keep it clip-friendly so each major scene can be exported as a short recap.

Output requirement:
- One runnable Manim CE script with class `FoundationsToAttentionAnimation(Scene)` and `from manim import *`.
