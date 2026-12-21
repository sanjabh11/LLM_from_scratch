# Manim Prompt - Deck 03 (Hours 5-6)

Create a 3Blue1Brown-style Manim Community Edition animation (~30 seconds) titled **"Decode, Sample, Debug"**.

Scene plan:
1. Reconstruct decoder signal flow from embedding to logits.
2. Show sampling controls (temperature, top-k, top-p) reshaping token probabilities.
3. Trigger failure modes: repetition loop, incoherent drift, OOM warning.
4. Run debug triage arrows from symptom to root cause.
5. Apply fixes and return to stable generation.

Style constraints:
- Dark, clean, technical aesthetic.
- Keep text sparse and use color coding for failure vs recovery.
- Prefer Create/Transform/Circumscribe/Fade transitions.

Output requirement:
- One runnable Manim CE script with a single scene class.
