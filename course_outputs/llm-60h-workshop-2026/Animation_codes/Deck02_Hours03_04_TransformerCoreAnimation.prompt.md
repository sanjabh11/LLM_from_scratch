# Manim Prompt - Deck 02 (Hours 3-4)

Create a 3Blue1Brown-style Manim Community Edition animation (~30 seconds) titled **"Transformer Core: Decoder to Sampling"**.

Scene plan:
1. Build a decoder block (masked attention, residual, feed-forward).
2. Add positional signals to token embeddings.
3. Split into multiple attention heads and recombine outputs.
4. Run autoregressive generation loop token-by-token.
5. Compare greedy vs top-p with animated probability bars.

Style constraints:
- Dark background, high-contrast colors, smooth transitions.
- Minimal text, geometry-first explanation.
- Each scene should be clip-ready for 5-7 second recap segments.

Output requirement:
- Single runnable Manim CE script with one scene class.
