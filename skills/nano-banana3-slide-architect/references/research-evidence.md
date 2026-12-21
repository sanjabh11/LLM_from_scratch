# Research Evidence Matrix

Last verified: 2026-02-10

## Lane A: Model Behavior and Prompting

| Source | Evidence | Design Implication |
| --- | --- | --- |
| DeepMind model page | Nano Banana family emphasizes instruction-following, multimodal editing, and text rendering capability. | Keep visuals rich, but do not over-trust long in-image text fidelity for dense technical slides. |
| DeepMind release page | Public-facing model notes include API compatibility naming and practical limits. | Normalize user naming and keep API references explicit in notes. |
| DeepMind model card | Current public specs describe native output limits and safety boundaries. | Use native-max generation policy and external upscale if 8K is required downstream. |
| Google AI docs (Gemini image generation) | Multi-turn editing/generation workflows are a first-class pattern. | Use iterative pass structure for complex decks (layout -> detail -> polish). |
| Vertex prompt guide | Gemini image generation does not provide a dedicated negative-prompt parameter like Imagen. | Prefer positive instruction phrasing and explicit desired attributes. |

## Lane B: Readability and Accessibility

| Source | Evidence | Design Implication |
| --- | --- | --- |
| W3C WCAG 2.1 Understanding SC 1.4.3 | Normal text contrast target is at least 4.5:1. | Enforce high-contrast overlays and avoid low-contrast accent/text combinations. |

## Lane C: Production Reliability

| Source | Evidence | Design Implication |
| --- | --- | --- |
| Vertex prompt attribute guide | Prompt quality depends on explicit structure: subject, context, style, composition. | Standardize prompt blocks with fixed sections to reduce drift. |
| Gemini image docs | APIs support programmatic generation/edit loops. | Add deterministic QA gates and rewrite loop, not single-pass output. |

## Hard Constraints Derived from Evidence

1. Do not claim native 8K capability without latest official confirmation.
2. Keep dense text and code in overlays, not as image-native text.
3. Use positive constraint language (what to include) over negative suppression language.
4. Validate slide structure mechanically before final delivery.

## Source Links

- [DeepMind: Nano Banana model page](https://deepmind.google/models/gemini/nano-banana/)
- [DeepMind: Nano Banana family page](https://deepmind.google/models/nano-banana/)
- [DeepMind: Nano Banana model card](https://deepmind.google/models/gemini/nano-banana/model-card/)
- [Google AI Docs: Image generation](https://ai.google.dev/gemini-api/docs/image-generation)
- [Google Cloud Vertex: Prompt and image attribute guide](https://cloud.google.com/vertex-ai/generative-ai/docs/image/image-generation-prompt-guide)
- [W3C: Understanding SC 1.4.3 Contrast (Minimum)](https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum)
