# LLM 60-Hour Workshop (2026) - Master Execution Plan

## 1) Locked Constraints

1. Base inspiration and technical taxonomy: `mlabonne/llm-course`.
2. Generation constraint: `2 hours = 1 deck = 30 slides`.
3. Slide pacing: `15 slides per hour`.
4. Style direction: 3Blue1Brown-inspired visual storytelling (stepwise builds, minimal on-slide text, animated intuition first) for each hour.
5. Delivery order: plan-first, then deterministic batch generation.
6. Hands-on orientation: free-Colab-friendly defaults first, with fallback notes when resources vary.

## 2) Research-Backed Design Rules (Applied Globally)

1. Use explicit signaling and contiguous labels in concept visuals.
2. Enforce high contrast and low text density on all concept slides.
3. Keep model/runtime assumptions explicit because Colab resources are dynamic.
4. Keep one primary idea per slide, then stack complexity progressively.
5. Put implementation checkpoints and failure modes directly into the deck (not as optional notes).

## 3) Execution Pipeline

1. Curriculum normalization: convert 60 hours into a canonical hour map.
2. Deck assembly: pair hours into 30 deterministic deck units.
3. Slide detailing: expand each hour into 15 slide prompts with fixed schema.
4. QA pass: run structural and semantic gates per deck.
5. Patch pass: regenerate only failed slides/decks.
6. Final packaging: day bundles + master index + one Manim flagship prompt.

## 4) Slide Prompt Contracts

### 4.1 Theory-Heavy Hour (15-slide template)

1. Hour title and capability outcome
2. Why this hour matters
3. Core concept A (intuition)
4. Core concept A (mechanics)
5. Core concept A (visual flow)
6. Core concept B (intuition)
7. Core concept B (mechanics)
8. Core concept B (comparison/tradeoff)
9. Worked example
10. Common failure mode
11. Debug strategy
12. Colab handoff checklist
13. Mini concept synthesis
14. 3-point recap
15. Transition to next hour

### 4.2 Lab-Heavy Hour (15-slide template)

1. Hour objective and artifact
2. Input/output contract
3. Environment checks
4. Step 1 walkthrough
5. Step 2 walkthrough
6. Step 3 walkthrough
7. Intermediate validation
8. Expected logs/plots
9. Typical error 1 and fix
10. Typical error 2 and fix
11. Performance checkpoint
12. Result interpretation
13. Extension path
14. Lab recap
15. Handoff to next hour

### 4.3 Debug/Review Hour (15-slide template)

1. Debug clinic goal
2. Failure taxonomy
3. Triage flowchart
4. Environment-level failures
5. Data-level failures
6. Training/inference failures
7. Metrics-level failures
8. Reproducibility checks
9. Case study A
10. Case study B
11. Fix verification
12. Guardrails checklist
13. Assessment prompt
14. Review summary
15. Readiness gate

### 4.4 Capstone Build Hour (15-slide template)

1. Milestone target
2. Required inputs
3. Architecture snapshot
4. Build step 1
5. Build step 2
6. Build step 3
7. Validation gate 1
8. Validation gate 2
9. Risk and rollback
10. Performance/eval checkpoint
11. Security/reliability checkpoint
12. Packaging/deploy step
13. Demo script
14. Retrospective
15. Next milestone bridge

## 5) 60-Hour Canonical Map

### Day 1

- Hour 1: Python + NumPy/Pandas refresh for LLM learning
- Hour 2: PyTorch tensors, datasets, training-loop intuition
- Hour 3: Tokenization fundamentals and text-to-token pipeline
- Hour 4: Self-attention intuition and toy attention mechanics
- Hour 5: Decoder-only transformer block architecture
- Hour 6: Sampling basics + Day 1 debug clinic

### Day 2

- Hour 7: Pre-training data curation and corpus strategy
- Hour 8: Distributed/optimizer/monitoring basics + why not train from scratch
- Hour 9: Post-training datasets and chat templates
- Hour 10: Synthetic instruction data generation
- Hour 11: Quality enhancement (dedup, decontam, reward filtering)
- Hour 12: Day 2 review and troubleshooting

### Day 3

- Hour 13: SFT methods (full fine-tune vs PEFT, LoRA/QLoRA)
- Hour 14: Unsloth setup and first safe Colab run
- Hour 15: Hyperparameters, schedules, and monitoring
- Hour 16: Short SFT run with curve reading
- Hour 17: Preference alignment intro and rejection sampling
- Hour 18: DPO practical + OOM/gradient debug clinic

### Day 4

- Hour 19: Evaluation landscape and benchmark taxonomy
- Hour 20: Human/model-based evaluation and error analysis
- Hour 21: Quantization fundamentals (FP16/INT8/GPTQ/GGUF)
- Hour 22: 4-bit quantization practical and tradeoffs
- Hour 23: Model merging + test-time compute concepts
- Hour 24: SLERP merge practical + capstone prep

### Day 5

- Hour 25: Scientist capstone kickoff and scope lock
- Hour 26: Dataset prep and formatting for capstone
- Hour 27: Capstone SFT execution
- Hour 28: Capstone DPO alignment execution
- Hour 29: Capstone quantize + merge execution
- Hour 30: Capstone evaluation + presentation + debug

### Day 6

- Hour 31: APIs + prompting fundamentals
- Hour 32: Zero-shot/few-shot/ReAct prompting practice
- Hour 33: Ingestion and chunking strategy
- Hour 34: Embeddings and vector DB build (Chroma)
- Hour 35: Retrieval quality checks and tuning basics
- Hour 36: Day 6 debug and reinforcement

### Day 7

- Hour 37: Core RAG pipeline construction
- Hour 38: RAG evaluation with Ragas
- Hour 39: Advanced retrieval (HyDE and hybrids)
- Hour 40: Tools + post-processing integration
- Hour 41: Agent-assisted retrieval flows
- Hour 42: Evaluation drills and remediation

### Day 8

- Hour 43: Agent design patterns (ReAct/LangGraph/CrewAI)
- Hour 44: Build a simple ReAct agent
- Hour 45: Inference optimization fundamentals
- Hour 46: vLLM practical profiling
- Hour 47: Deployment practical (Gradio)
- Hour 48: Day 8 debug and hardening

### Day 9

- Hour 49: Server vs edge runtime architecture
- Hour 50: Ollama local deployment practical
- Hour 51: LLM security threats and threat modeling
- Hour 52: Garak testing and defensive patterns
- Hour 53: Review and final capstone prep
- Hour 54: Open debug clinic

### Day 10

- Hour 55: Engineer capstone kickoff and architecture plan
- Hour 56: Build RAG on custom docs
- Hour 57: Add ReAct tools and Scientist model linkage
- Hour 58: Evaluate with Ragas + security hardening
- Hour 59: Deploy with Gradio + runtime checks
- Hour 60: Final demo, assessment, and retrospective

## 6) 30 Deck Units (2 Hours Each)

| Deck | Hours | Coverage |
| --- | --- | --- |
| Deck 01 | H1-H2 | Python/NN refresh + PyTorch fundamentals |
| Deck 02 | H3-H4 | Tokenization + self-attention intro |
| Deck 03 | H5-H6 | Decoder architecture + sampling/debug |
| Deck 04 | H7-H8 | Pre-training strategy + systems basics |
| Deck 05 | H9-H10 | Post-training datasets + synthetic data |
| Deck 06 | H11-H12 | Data quality enhancement + review/debug |
| Deck 07 | H13-H14 | SFT/QLoRA + Unsloth setup |
| Deck 08 | H15-H16 | Hyperparams/monitoring + short SFT run |
| Deck 09 | H17-H18 | Preference alignment + DPO practical |
| Deck 10 | H19-H20 | Evaluation frameworks + error analysis |
| Deck 11 | H21-H22 | Quantization theory + 4-bit lab |
| Deck 12 | H23-H24 | Merging/test-time compute + SLERP lab |
| Deck 13 | H25-H26 | Scientist capstone kickoff + data prep |
| Deck 14 | H27-H28 | Scientist capstone SFT + DPO execution |
| Deck 15 | H29-H30 | Scientist capstone quant/merge/eval |
| Deck 16 | H31-H32 | APIs + prompting practice |
| Deck 17 | H33-H34 | Ingestion/chunking + embeddings/vector DB |
| Deck 18 | H35-H36 | Retrieval quality + debug |
| Deck 19 | H37-H38 | Core RAG + Ragas evaluation |
| Deck 20 | H39-H40 | Advanced retrieval + tool/post-processing |
| Deck 21 | H41-H42 | Agentic retrieval + evaluation drills |
| Deck 22 | H43-H44 | Agent patterns + ReAct build |
| Deck 23 | H45-H46 | Inference optimization + vLLM practical |
| Deck 24 | H47-H48 | Deployment + hardening/debug |
| Deck 25 | H49-H50 | Server/edge architecture + Ollama practical |
| Deck 26 | H51-H52 | Security threats + Garak testing |
| Deck 27 | H53-H54 | Final review + open debug clinic |
| Deck 28 | H55-H56 | Engineer capstone kickoff + RAG build |
| Deck 29 | H57-H58 | Agent/scientist integration + eval/security |
| Deck 30 | H59-H60 | Deployment + final demo/retrospective |

## 7) Deck Generation Order (Batch Strategy)

1. Batch A: Decks 01-06 (Days 1-2)
2. Batch B: Decks 07-12 (Days 3-4)
3. Batch C: Decks 13-15 (Day 5 capstone)
4. Batch D: Decks 16-21 (Days 6-7)
5. Batch E: Decks 22-27 (Days 8-9)
6. Batch F: Decks 28-30 (Day 10 capstone)

## 8) Quality Gates

1. Exactly 30 slides per deck.
2. Exactly 15 slides per hour section.
3. Clear hour boundary marker at slide 16.
4. Beginner-to-practitioner continuity between Hour A and Hour B.
5. One explicit debug/failure slide per hour.
6. One explicit hands-on transfer slide per hour.
7. No dense text walls; visual-first instruction.
8. Accessibility contrast target maintained.
9. Colab assumptions and resource caveats visible when relevant.
10. Deterministic prompt formatting for all slides.

## 9) Manim Flagship Prompt Plan (Single Deliverable)

Topic: End-to-end LLM lifecycle loop for this program.

Scene sequence:
1. Text to tokens
2. Attention and decoder flow
3. SFT and DPO alignment
4. Quantization and deployment
5. Evaluation/security feedback loop

Target: one 30-second, dark-theme, 3B1B-style animation prompt compatible with Manim CE.

## 10) Immediate Next Artifact

`01_deck_01_hours_01_02_slide_by_slide.md`

This file will contain all 30 slide prompts for Hours 1-2 using the locked format above.
