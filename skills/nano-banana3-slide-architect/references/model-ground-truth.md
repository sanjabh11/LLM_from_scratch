# Model Ground Truth (Nano Banana 3 Family)

Last verified: 2026-02-10

## Name Mapping

Use this mapping when user phrasing is inconsistent:

- `Naino Banana 3` -> treat as `Nano Banana 3` (likely typo)
- `Nano Banana 3` -> treat as the current Nano Banana image-generation family
- `Nano Banana Pro` -> high-capability variant in the same family

If user explicitly names a different provider/model ID, honor that exact request.

## Current Capability Signals

1. DeepMind model page indicates strong instruction-following for image editing and generation, including text rendering and multi-image composition.
2. Public release notes show API compatibility naming in Gemini API/AI Studio and practical deployment notes.
3. Model card and release docs indicate native output constraints (4K max output resolution in current public specs).

## Prompting Implications

- Treat this as a high-capability image model, but do not assume perfect long-text fidelity inside generated images.
- Generate visuals in the model's native resolution envelope, then upscale externally only if the user asks for 8K deliverables.
- Prefer iterative multi-turn refinement for complex slides (layout pass -> detail pass -> polish pass).

## API/Prompting Constraints to Encode

1. Gemini image workflows do not expose a dedicated negative-prompt parameter in the same way some Imagen flows do.
2. Structure prompts using positive constraints (what must appear) instead of mostly-negated constraints.
3. Keep dense textual payloads outside the image prompt whenever fidelity matters (move to overlay spec).

## Practical Resolution Policy

Use this policy in generated deck systems unless user overrides:

- Concept/lab/assessment visuals: request `4096x4096` or closest available high resolution.
- Export policy: upscale to 8K as a post-process step only when required by delivery workflow.
- Never state "native 8K from model" unless new official docs confirm that capability.

## Source List

- DeepMind model page: [Nano Banana](https://deepmind.google/models/gemini/nano-banana/)
- DeepMind model card: [Nano Banana Model Card](https://deepmind.google/models/gemini/nano-banana/model-card/)
- DeepMind release page: [Nano Banana family](https://deepmind.google/models/nano-banana/)
- Google AI Studio / Gemini API image docs: [Image generation](https://ai.google.dev/gemini-api/docs/image-generation)
- Vertex AI prompt/image guidance: [Prompt and image attributes guide](https://cloud.google.com/vertex-ai/generative-ai/docs/image/image-generation-prompt-guide)
