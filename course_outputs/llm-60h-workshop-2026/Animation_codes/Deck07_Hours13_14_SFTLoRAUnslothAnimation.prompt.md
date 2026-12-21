# Manim Prompt - Deck 07 (Hours 13-14)

Create a 3Blue1Brown-style Manim Community Edition animation (~30 seconds) titled **"SFT Efficiency Path: Full FT -> LoRA -> QLoRA -> Safe Runtime"**.

Scene plan:
1. Full fine-tuning path with large trainable parameter footprint.
2. LoRA adapters inserted into attention projections with reduced trainable surface.
3. QLoRA view: quantized base + adapter updates.
4. Runtime preflight checks (GPU/VRAM/package gates).
5. Safe fallback branch to standard Transformers path and first successful generation.

Style constraints:
- Dark background, high-contrast colors, smooth geometric transitions.
- Minimal text; emphasize mechanism and decision flow.
- Keep each scene recap-clip friendly (5-7 seconds).

Output requirement:
- One runnable Manim CE script with a single scene class.
