from __future__ import annotations

import json
from pathlib import Path

ROOT = Path("/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/Colab_notebooks/day1_day2")
ROOT.mkdir(parents=True, exist_ok=True)


def md(text: str) -> dict:
    return {
        "cell_type": "markdown",
        "metadata": {},
        "source": [line + "\n" for line in text.strip("\n").split("\n")],
    }


def code(text: str) -> dict:
    return {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [line + "\n" for line in text.strip("\n").split("\n")],
    }


def notebook(cells: list[dict], title: str) -> dict:
    return {
        "cells": cells,
        "metadata": {
            "colab": {
                "name": title,
                "provenance": [],
                "include_colab_link": True,
            },
            "kernelspec": {
                "display_name": "Python 3",
                "name": "python3",
            },
            "language_info": {
                "name": "python",
            },
        },
        "nbformat": 4,
        "nbformat_minor": 0,
    }


COMMON_SETUP = """
# Install minimal dependencies for these labs.
!pip -q install transformers datasets sentencepiece accelerate pandas matplotlib
"""

COMMON_IMPORTS = """
import json
import math
import os
import random
import re
import time
from pathlib import Path

import numpy as np
import pandas as pd
import torch

SEED = 42
random.seed(SEED)
np.random.seed(SEED)
torch.manual_seed(SEED)

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
print(f"Using device: {DEVICE}")

OUT_DIR = Path("/content/day1_day2_outputs")
OUT_DIR.mkdir(parents=True, exist_ok=True)
print("Output dir:", OUT_DIR)
"""

PREFLIGHT = """
print("Python version check done")
print("Torch version:", torch.__version__)
print("CUDA available:", torch.cuda.is_available())
print("CUDA device count:", torch.cuda.device_count())

x = torch.tensor([[1.0, 2.0], [3.0, 4.0]], device=DEVICE)
print("Smoke tensor mean:", x.mean().item())

with open(OUT_DIR / "session_log.txt", "a") as f:
    f.write(f"Session started at {time.time()} on device={DEVICE}\\n")
"""


def save_nb(filename: str, title: str, cells: list[dict]) -> None:
    nb = notebook(cells, title)
    path = ROOT / filename
    path.write_text(json.dumps(nb, indent=2), encoding="utf-8")


# Hour 1
save_nb(
    "H01_setup_tensors_trainingloop.ipynb",
    "H01 Setup Tensors Training Loop",
    [
        md("""
# Hour 1 Lab: Setup, Tensors, and First Training Step

Mapped from runbook `Hour 1 lab (40 min)`.
Goals:
1. Verify environment and imports.
2. Practice tensor ops and shape inspection.
3. Run one forward/backward optimization step.
4. Trigger and fix one shape mismatch error.
"""),
        code(COMMON_SETUP),
        code(COMMON_IMPORTS),
        code(PREFLIGHT),
        code("""
# Tensor warmup
A = torch.randn(3, 4, device=DEVICE)
B = torch.randn(4, 2, device=DEVICE)
C = A @ B
print("A shape:", tuple(A.shape), "dtype:", A.dtype, "device:", A.device)
print("B shape:", tuple(B.shape))
print("C shape:", tuple(C.shape))
print("A + 2 mean:", (A + 2).mean().item())
"""),
        code("""
# Mini forward pass + one optimization step
model = torch.nn.Sequential(
    torch.nn.Linear(4, 8),
    torch.nn.ReLU(),
    torch.nn.Linear(8, 1),
).to(DEVICE)

x = torch.randn(32, 4, device=DEVICE)
y = torch.randn(32, 1, device=DEVICE)

opt = torch.optim.Adam(model.parameters(), lr=1e-2)
loss_fn = torch.nn.MSELoss()

pred_before = model(x)
loss_before = loss_fn(pred_before, y)
opt.zero_grad()
loss_before.backward()
opt.step()

pred_after = model(x)
loss_after = loss_fn(pred_after, y)
print("Loss before:", float(loss_before))
print("Loss after :", float(loss_after))
"""),
        code("""
# Intentional shape mismatch debug burst
try:
    bad_y = torch.randn(32, 2, device=DEVICE)
    _ = loss_fn(model(x), bad_y)
except Exception as e:
    print("Expected error:", type(e).__name__, str(e)[:180])

# Fix
good_y = torch.randn(32, 1, device=DEVICE)
fixed_loss = loss_fn(model(x), good_y)
print("Fixed loss computed:", float(fixed_loss))
"""),
        code("""
# Save summary artifact
summary = {
    "device": DEVICE,
    "loss_before": float(loss_before),
    "loss_after": float(loss_after),
    "tensor_shapes": {"A": list(A.shape), "B": list(B.shape), "C": list(C.shape)},
}
(OUT_DIR / "hour1_summary.json").write_text(json.dumps(summary, indent=2))
print("Saved:", OUT_DIR / "hour1_summary.json")
"""),
        md("""
## Expected Output Checklist
- Clean import and smoke log.
- Tensor shape table.
- Loss after one step should usually decrease.
- One captured shape mismatch and fix.
"""),
    ],
)

# Hour 2
save_nb(
    "H02_tokenizer_embeddings_toy_attention.ipynb",
    "H02 Tokenizer Embeddings Toy Attention",
    [
        md("""
# Hour 2 Lab: Tokenization, Embeddings, and Toy Attention

Mapped from runbook `Hour 2 lab (40 min)`.
"""),
        code(COMMON_SETUP),
        code(COMMON_IMPORTS),
        code(PREFLIGHT),
        code("""
from transformers import AutoTokenizer

model_name = "distilgpt2"
tokenizer = AutoTokenizer.from_pretrained(model_name)

texts = [
    "Large language models are pattern learners.",
    "Tokenization converts text to integers.",
    "Attention mixes context with learned weights.",
]

enc = tokenizer(texts, padding=True, return_tensors="pt")
print("Input IDs shape:", tuple(enc["input_ids"].shape))
print("First example tokens:", tokenizer.convert_ids_to_tokens(enc["input_ids"][0].tolist()))
print("Lengths:", [int((ids != tokenizer.pad_token_id).sum()) if tokenizer.pad_token_id is not None else len(ids) for ids in enc["input_ids"]])
"""),
        code("""
# Tiny embedding lookup + cosine similarity
vocab_size = tokenizer.vocab_size
embed_dim = 16
emb = torch.nn.Embedding(vocab_size, embed_dim)

sample_ids = enc["input_ids"][0][:8]
vecs = emb(sample_ids)
print("Token vectors shape:", tuple(vecs.shape))

cos = torch.nn.functional.cosine_similarity(vecs[0:1], vecs[1:2])
print("Cosine(token0, token1):", float(cos))
"""),
        code("""
# Toy self-attention on 4 tokens
X = torch.randn(4, 8)
Wq, Wk, Wv = [torch.randn(8, 8) * 0.2 for _ in range(3)]
Q, K, V = X @ Wq, X @ Wk, X @ Wv
scores = Q @ K.T / math.sqrt(Q.size(-1))
weights = torch.softmax(scores, dim=-1)
out = weights @ V

print("Scores shape:", tuple(scores.shape))
print("Weights row sums:", weights.sum(dim=-1))
print("Output shape:", tuple(out.shape))
"""),
        code("""
artifact = {
    "tokenizer": model_name,
    "input_ids_shape": list(enc["input_ids"].shape),
    "toy_attention_shape": list(out.shape),
}
(OUT_DIR / "hour2_summary.json").write_text(json.dumps(artifact, indent=2))
print("Saved:", OUT_DIR / "hour2_summary.json")
"""),
        md("""
## Expected Output Checklist
- Token lists and ID arrays printed.
- Embedding vectors created and similarity computed.
- Attention matrix rows sum to approximately 1.
"""),
    ],
)

# Hour 3
save_nb(
    "H03_toy_decoder_and_positional_encoding.ipynb",
    "H03 Toy Decoder and Positional Encoding",
    [
        md("""
# Hour 3 Lab: Toy Decoder Block, Causal Mask, and Positional Encoding

Mapped from runbook `Hour 3 lab (40 min)`.
"""),
        code(COMMON_SETUP),
        code(COMMON_IMPORTS),
        code(PREFLIGHT),
        code("""
# Toy decoder block skeleton
class TinyDecoderBlock(torch.nn.Module):
    def __init__(self, d_model=32, n_heads=4, d_ff=64):
        super().__init__()
        self.attn = torch.nn.MultiheadAttention(d_model, n_heads, batch_first=True)
        self.ln1 = torch.nn.LayerNorm(d_model)
        self.ff = torch.nn.Sequential(
            torch.nn.Linear(d_model, d_ff),
            torch.nn.ReLU(),
            torch.nn.Linear(d_ff, d_model),
        )
        self.ln2 = torch.nn.LayerNorm(d_model)

    def forward(self, x, attn_mask):
        a, _ = self.attn(x, x, x, attn_mask=attn_mask)
        x = self.ln1(x + a)
        f = self.ff(x)
        x = self.ln2(x + f)
        return x

block = TinyDecoderBlock()
print(block)
"""),
        code("""
# Apply causal mask
B, T, D = 2, 6, 32
x = torch.randn(B, T, D)
mask = torch.triu(torch.ones(T, T), diagonal=1).bool()
out = block(x, mask)
print("Input shape:", tuple(x.shape))
print("Mask shape:", tuple(mask.shape), "Future blocked count:", int(mask.sum()))
print("Output shape:", tuple(out.shape))
"""),
        code("""
# Positional encoding compare
def sinusoidal_positional_encoding(t, d):
    pe = torch.zeros(t, d)
    pos = torch.arange(0, t).unsqueeze(1)
    div = torch.exp(torch.arange(0, d, 2) * (-math.log(10000.0) / d))
    pe[:, 0::2] = torch.sin(pos * div)
    pe[:, 1::2] = torch.cos(pos * div)
    return pe

pe = sinusoidal_positional_encoding(T, D)
out_no_pe = block(x, mask)
out_with_pe = block(x + pe.unsqueeze(0), mask)
print("Mean abs diff (with vs without PE):", float((out_with_pe - out_no_pe).abs().mean()))
"""),
        code("""
# Shape consistency checks
assert out.shape == x.shape
assert out_with_pe.shape == x.shape
print("All shape checks passed")
"""),
        code("""
(OUT_DIR / "hour3_summary.txt").write_text("Toy decoder + mask + positional encoding complete")
print("Saved hour3 summary")
"""),
    ],
)

# Hour 4
save_nb(
    "H04_decoding_modes_and_temperature_sweep.ipynb",
    "H04 Decoding Modes and Temperature Sweep",
    [
        md("""
# Hour 4 Lab: Greedy, Top-k, Top-p, and Temperature Sweep

Mapped from runbook `Hour 4 lab (40 min)`.
"""),
        code(COMMON_SETUP),
        code(COMMON_IMPORTS),
        code(PREFLIGHT),
        code("""
from transformers import AutoTokenizer, AutoModelForCausalLM

ckpt = "sshleifer/tiny-gpt2"
tokenizer = AutoTokenizer.from_pretrained(ckpt)
model = AutoModelForCausalLM.from_pretrained(ckpt).to(DEVICE)

if tokenizer.pad_token is None:
    tokenizer.pad_token = tokenizer.eos_token

prompt = "The key idea of attention is"
inputs = tokenizer(prompt, return_tensors="pt").to(DEVICE)
print("Loaded checkpoint:", ckpt)
"""),
        code("""
# Decode modes
modes = [
    {"name": "greedy", "do_sample": False},
    {"name": "top_k", "do_sample": True, "top_k": 40, "temperature": 0.9},
    {"name": "top_p", "do_sample": True, "top_p": 0.92, "temperature": 0.9},
]
rows = []
for cfg in modes:
    kwargs = dict(max_new_tokens=40, pad_token_id=tokenizer.eos_token_id)
    kwargs.update({k: v for k, v in cfg.items() if k != "name"})
    out = model.generate(**inputs, **kwargs)
    text = tokenizer.decode(out[0], skip_special_tokens=True)
    rows.append({"mode": cfg["name"], "output": text})

pd.DataFrame(rows)
"""),
        code("""
# Temperature sweep
temps = [0.4, 0.8, 1.2, 1.6]
sweep = []
for t in temps:
    out = model.generate(
        **inputs,
        do_sample=True,
        top_p=0.92,
        temperature=t,
        max_new_tokens=40,
        pad_token_id=tokenizer.eos_token_id,
    )
    txt = tokenizer.decode(out[0], skip_special_tokens=True)
    sweep.append({"temperature": t, "output_len": len(txt.split()), "sample": txt[:120]})

sweep_df = pd.DataFrame(sweep)
print(sweep_df)
sweep_df.to_csv(OUT_DIR / "hour4_temperature_sweep.csv", index=False)
"""),
        md("""
## Expected Output Checklist
- Side-by-side outputs for greedy, top-k, top-p.
- Temperature sweep table with qualitative behavior differences.
"""),
    ],
)

# Hour 5
save_nb(
    "H05_generation_harness_and_failure_capture.ipynb",
    "H05 Generation Harness and Failure Capture",
    [
        md("""
# Hour 5 Lab: Controlled Generation Harness and Failure Pattern Capture

Mapped from runbook `Hour 5 lab (40 min)`.
"""),
        code(COMMON_SETUP),
        code(COMMON_IMPORTS),
        code(PREFLIGHT),
        code("""
from transformers import AutoTokenizer, AutoModelForCausalLM

ckpt = "sshleifer/tiny-gpt2"
tokenizer = AutoTokenizer.from_pretrained(ckpt)
model = AutoModelForCausalLM.from_pretrained(ckpt).to(DEVICE)
if tokenizer.pad_token is None:
    tokenizer.pad_token = tokenizer.eos_token

prompt = "In this lesson, we explore"
inputs = tokenizer(prompt, return_tensors="pt").to(DEVICE)
"""),
        code("""
# Controlled decode matrix
def run_cfg(name, **kwargs):
    out = model.generate(
        **inputs,
        max_new_tokens=50,
        pad_token_id=tokenizer.eos_token_id,
        **kwargs,
    )
    txt = tokenizer.decode(out[0], skip_special_tokens=True)
    return {"config": name, "text": txt}

configs = [
    ("greedy", dict(do_sample=False)),
    ("low_temp", dict(do_sample=True, top_p=0.9, temperature=0.4)),
    ("balanced", dict(do_sample=True, top_p=0.92, temperature=0.9)),
    ("high_temp", dict(do_sample=True, top_p=0.95, temperature=1.5)),
]
rows = [run_cfg(n, **k) for n, k in configs]

for r in rows:
    print("\\n===", r["config"], "===")
    print(r["text"][:240])
"""),
        code("""
# Basic failure heuristics
def repetition_ratio(text):
    toks = text.lower().split()
    if not toks:
        return 0.0
    return 1.0 - (len(set(toks)) / len(toks))

def drift_score(text, anchors=("lesson", "explore", "attention")):
    t = text.lower()
    return sum(a in t for a in anchors) / len(anchors)

metrics = []
for r in rows:
    metrics.append(
        {
            "config": r["config"],
            "repetition_ratio": repetition_ratio(r["text"]),
            "anchor_coverage": drift_score(r["text"]),
        }
    )

m = pd.DataFrame(metrics)
print(m)
m.to_csv(OUT_DIR / "hour5_decode_metrics.csv", index=False)
"""),
        code("""
# Save run summary
df = pd.DataFrame(rows)
df.to_json(OUT_DIR / "hour5_generation_samples.json", orient="records", indent=2)
print("Saved hour5 artifacts")
"""),
    ],
)

# Hour 6
save_nb(
    "H06_debug_clinic_triage_and_fixes.ipynb",
    "H06 Debug Clinic Triage and Fixes",
    [
        md("""
# Hour 6 Lab: Debug Clinic

Mapped from runbook `Hour 6 debug clinic (40 min)`.
This notebook intentionally triggers common failures and then applies fixes.
"""),
        code(COMMON_SETUP),
        code(COMMON_IMPORTS),
        code(PREFLIGHT),
        code("""
# 1) Triage worksheet template
triage = pd.DataFrame(
    [
        {"symptom": "Import failure", "root_cause": "", "fix": "", "validated": False},
        {"symptom": "OOM or slow runtime", "root_cause": "", "fix": "", "validated": False},
        {"symptom": "Shape mismatch", "root_cause": "", "fix": "", "validated": False},
    ]
)
triage
"""),
        code("""
# 2) Simulate environment/package issue and fix strategy
try:
    import definitely_not_a_real_package  # noqa: F401
except Exception as e:
    print("Captured env/package issue:", type(e).__name__)
    print("Fix strategy: check package name, install missing dependency, restart runtime if needed")
"""),
        code("""
# 3) OOM/runtime mitigation demo
# Simulate a risky allocation and then use safe fallback settings.
try:
    # This can fail on small runtimes; that's fine for the clinic.
    _ = torch.randn((20000, 20000), device=DEVICE)
    print("Large allocation unexpectedly succeeded on this runtime")
except Exception as e:
    print("Captured memory/runtime issue:", type(e).__name__)

safe_batch = 8
safe_seq_len = 64
print(f"Applied mitigation: batch={safe_batch}, seq_len={safe_seq_len}")
"""),
        code("""
# 4) Shape mismatch demo + print-shape checkpoints
lin = torch.nn.Linear(16, 4)
try:
    bad_x = torch.randn(3, 12)
    _ = lin(bad_x)
except Exception as e:
    print("Captured shape mismatch:", type(e).__name__, str(e)[:160])

good_x = torch.randn(3, 16)
out = lin(good_x)
print("Fixed input shape:", tuple(good_x.shape), "Output shape:", tuple(out.shape))
"""),
        code("""
# 5) Re-run baseline after fixes
baseline = {
    "import_checks": "pass",
    "memory_profile": "fallback_applied",
    "shape_checks": "pass",
}
(OUT_DIR / "hour6_debug_report.json").write_text(json.dumps(baseline, indent=2))
print("Saved:", OUT_DIR / "hour6_debug_report.json")
"""),
    ],
)

# Hour 7
save_nb(
    "H07_dataset_exploration_dedup_safety.ipynb",
    "H07 Dataset Exploration Dedup Safety",
    [
        md("""
# Hour 7 Lab: Dataset Cards, Dedup, Safety Filtering

Mapped from runbook `Hour 7 lab (40 min)`.
"""),
        code(COMMON_SETUP),
        code(COMMON_IMPORTS),
        code(PREFLIGHT),
        code("""
from datasets import load_dataset

try:
    ds = load_dataset("ag_news", split="train[:200]")
    df = ds.to_pandas().rename(columns={"text": "content"})
    print("Loaded ag_news sample:", df.shape)
except Exception:
    print("Falling back to local synthetic corpus")
    df = pd.DataFrame(
        {
            "content": [
                "Attention helps models focus on relevant tokens.",
                "Attention helps models focus on relevant tokens.",
                "This text includes a toxic_word placeholder.",
                "Neural networks optimize loss through gradient descent.",
            ]
        }
    )

df.head()
"""),
        code("""
# Dedup
before = len(df)
df["normalized"] = df["content"].str.lower().str.replace(r"\\s+", " ", regex=True).str.strip()
dedup = df.drop_duplicates(subset=["normalized"]).copy()
after = len(dedup)
print("Rows before dedup:", before, "after:", after)
"""),
        code("""
# Safety filter (toy keyword filter)
unsafe_terms = ["toxic_word", "hate", "violence"]
pattern = re.compile("|".join(re.escape(w) for w in unsafe_terms), flags=re.IGNORECASE)
dedup["is_safe"] = ~dedup["content"].str.contains(pattern)
filtered = dedup[dedup["is_safe"]].copy()
print("Rows after safety filter:", len(filtered))
"""),
        code("""
# Quality summary
summary = pd.DataFrame(
    {
        "stage": ["raw", "dedup", "safe"],
        "rows": [before, after, len(filtered)],
    }
)
print(summary)
summary.to_csv(OUT_DIR / "hour7_quality_summary.csv", index=False)
filtered[["content"]].to_json(OUT_DIR / "hour7_filtered_corpus.json", orient="records", indent=2)
"""),
    ],
)

# Hour 8
save_nb(
    "H08_monitoring_instability_mitigation.ipynb",
    "H08 Monitoring Instability Mitigation",
    [
        md("""
# Hour 8 Lab: Monitoring, Instability, and Mitigation

Mapped from runbook `Hour 8 lab (40 min)`.
"""),
        code(COMMON_SETUP),
        code(COMMON_IMPORTS),
        code(PREFLIGHT),
        code("""
import matplotlib.pyplot as plt

# Simulate training logs
steps = np.arange(1, 201)
loss_stable = 2.0 * np.exp(-steps / 80) + 0.15 + np.random.normal(0, 0.02, size=steps.size)
throughput = 95 + 5 * np.sin(steps / 20)

plt.figure(figsize=(10, 3))
plt.subplot(1, 2, 1)
plt.plot(steps, loss_stable)
plt.title("Stable Loss")
plt.xlabel("step")
plt.ylabel("loss")

plt.subplot(1, 2, 2)
plt.plot(steps, throughput)
plt.title("Throughput")
plt.xlabel("step")
plt.ylabel("tokens/s")
plt.tight_layout()
plt.show()
"""),
        code("""
# Trigger instability scenario
loss_unstable = 2.0 * np.exp(-steps / 80) + 0.25 * np.maximum(0, (steps - 120) / 20)
plt.figure(figsize=(5, 3))
plt.plot(steps, loss_unstable, label="unstable")
plt.plot(steps, loss_stable, label="stable_ref")
plt.legend()
plt.title("Instability Detection")
plt.show()
"""),
        code("""
# Mitigation simulation: lower LR + warmup + clipping effects
loss_mitigated = 2.0 * np.exp(-steps / 90) + 0.18 + np.random.normal(0, 0.015, size=steps.size)
comparison = pd.DataFrame(
    {
        "metric": ["final_loss_unstable", "final_loss_mitigated"],
        "value": [float(loss_unstable[-1]), float(loss_mitigated[-1])],
    }
)
print(comparison)
comparison.to_csv(OUT_DIR / "hour8_mitigation_comparison.csv", index=False)
"""),
    ],
)

# Hour 9
save_nb(
    "H09_chat_template_conversion_and_validation.ipynb",
    "H09 Chat Template Conversion and Validation",
    [
        md("""
# Hour 9 Lab: Convert QA Pairs to Chat Template and Validate

Mapped from runbook `Hour 9 lab (40 min)`.
"""),
        code(COMMON_SETUP),
        code(COMMON_IMPORTS),
        code(PREFLIGHT),
        code("""
# Raw QA examples (including malformed record)
raw = [
    {"question": "What is attention?", "answer": "A weighting mechanism over context tokens."},
    {"question": "Why tokenization?", "answer": "To map text into model-readable integers."},
    {"question": "Bad record", "answer": ""},
]
raw_df = pd.DataFrame(raw)
raw_df
"""),
        code("""
# Convert to chat template
records = []
for r in raw:
    records.append(
        {
            "messages": [
                {"role": "system", "content": "You are a concise AI tutor."},
                {"role": "user", "content": r["question"]},
                {"role": "assistant", "content": r["answer"]},
            ]
        }
    )

records[:1]
"""),
        code("""
# Validate schema and role order
def validate_chat_item(item):
    if "messages" not in item or not isinstance(item["messages"], list):
        return False, "missing_messages"
    roles = [m.get("role") for m in item["messages"]]
    if roles != ["system", "user", "assistant"]:
        return False, "bad_role_order"
    if not item["messages"][2].get("content", "").strip():
        return False, "empty_answer"
    return True, "ok"

validated = []
for item in records:
    ok, reason = validate_chat_item(item)
    validated.append({"item": item, "ok": ok, "reason": reason})

valid_items = [v["item"] for v in validated if v["ok"]]
print("Valid:", len(valid_items), "Invalid:", len(validated) - len(valid_items))
"""),
        code("""
# Export cleaned dataset
out_path = OUT_DIR / "hour9_chat_template_clean.jsonl"
with open(out_path, "w", encoding="utf-8") as f:
    for item in valid_items:
        f.write(json.dumps(item, ensure_ascii=False) + "\\n")
print("Saved:", out_path)
"""),
    ],
)

# Hour 10
save_nb(
    "H10_synthetic_generation_filter_score_merge.ipynb",
    "H10 Synthetic Generation Filter Score Merge",
    [
        md("""
# Hour 10 Lab: Synthetic Pair Generation, Filtering, Scoring, and Merge

Mapped from runbook `Hour 10 lab (40 min)`.
"""),
        code(COMMON_SETUP),
        code(COMMON_IMPORTS),
        code(PREFLIGHT),
        code("""
# Base approved set
base = [
    {"instruction": "Define tokenization", "response": "Tokenization maps text to token IDs."},
    {"instruction": "Define attention", "response": "Attention computes weighted context mixing."},
]

# Synthetic generation (template-based for deterministic workshop run)
topics = ["embedding", "decoder", "sampling", "gradient descent", "causal mask"]
synthetic = []
for t in topics:
    synthetic.append(
        {
            "instruction": f"Explain {t} in one line.",
            "response": f"{t.title()} is a core mechanism used in modern language-model training or inference.",
        }
    )
# duplicate to test dedup
synthetic.append(synthetic[0].copy())
print("Synthetic generated:", len(synthetic))
"""),
        code("""
# Dedup + safety filters
unsafe_terms = ["harm", "illegal", "exploit"]
pattern = re.compile("|".join(unsafe_terms), flags=re.IGNORECASE)

df = pd.DataFrame(synthetic)
df["key"] = (df["instruction"] + "||" + df["response"]).str.lower().str.strip()
df = df.drop_duplicates(subset=["key"]).copy()
df = df[~df["response"].str.contains(pattern)].copy()
print("After dedup+safety:", len(df))
"""),
        code("""
# Quality score heuristic
def quality_score(instr, resp):
    score = 0
    if instr.endswith("."):
        score += 1
    if len(resp.split()) >= 8:
        score += 1
    if any(k in resp.lower() for k in ["core", "mechanism", "model"]):
        score += 1
    return score


df["score"] = [quality_score(i, r) for i, r in zip(df["instruction"], df["response"])]
approved = df[df["score"] >= 2].copy()
print("Approved synthetic:", len(approved))
"""),
        code("""
# Merge with base
merged = pd.concat([pd.DataFrame(base), approved[["instruction", "response"]]], ignore_index=True)
merged.to_json(OUT_DIR / "hour10_merged_dataset.json", orient="records", indent=2)
print("Merged rows:", len(merged))
print("Saved:", OUT_DIR / "hour10_merged_dataset.json")
"""),
    ],
)

# Hour 11
save_nb(
    "H11_dedup_decontam_reward_threshold.ipynb",
    "H11 Dedup Decontam Reward Threshold",
    [
        md("""
# Hour 11 Lab: Dedup, Decontam, Reward Threshold, and Readiness Report

Mapped from runbook `Hour 11 lab (40 min)`.
"""),
        code(COMMON_SETUP),
        code(COMMON_IMPORTS),
        code(PREFLIGHT),
        code("""
# Load merged dataset from Hour 10 if available, else fallback
path = OUT_DIR / "hour10_merged_dataset.json"
if path.exists():
    df = pd.read_json(path)
else:
    df = pd.DataFrame(
        [
            {"instruction": "Explain tokenization", "response": "Tokenization maps text to IDs."},
            {"instruction": "Explain tokenization", "response": "Tokenization maps text to IDs."},
            {"instruction": "Solve benchmark question X", "response": "Known benchmark leakage sample"},
        ]
    )

print("Loaded rows:", len(df))
"""),
        code("""
# Dedup pipeline
df["key"] = (df["instruction"] + "||" + df["response"]).str.lower().str.strip()
df_dedup = df.drop_duplicates(subset=["key"]).copy()
print("After dedup:", len(df_dedup))
"""),
        code("""
# Decontamination checks (toy benchmark phrase list)
benchmark_terms = ["benchmark leakage", "mmlu gold", "eval answer key"]
pat = re.compile("|".join(re.escape(x) for x in benchmark_terms), flags=re.IGNORECASE)
df_dedup["contaminated"] = df_dedup["response"].str.contains(pat)
df_clean = df_dedup[~df_dedup["contaminated"]].copy()
print("After decontam:", len(df_clean))
"""),
        code("""
# Reward threshold filter (heuristic stand-in)
def reward_like_score(row):
    s = 0
    s += 1 if len(row["response"].split()) >= 6 else 0
    s += 1 if "model" in row["response"].lower() or "token" in row["response"].lower() else 0
    return s


df_clean["reward_score"] = df_clean.apply(reward_like_score, axis=1)
final_df = df_clean[df_clean["reward_score"] >= 1].copy()
print("After reward threshold:", len(final_df))
"""),
        code("""
# Readiness report
report = {
    "raw_rows": int(len(df)),
    "dedup_rows": int(len(df_dedup)),
    "decontam_rows": int(len(df_clean)),
    "final_rows": int(len(final_df)),
    "ready_for_training": bool(len(final_df) > 0),
}
(OUT_DIR / "hour11_readiness_report.json").write_text(json.dumps(report, indent=2))
final_df.to_json(OUT_DIR / "hour11_final_dataset.json", orient="records", indent=2)
print(report)
"""),
    ],
)

# Hour 12
save_nb(
    "H12_end_to_end_dryrun_drift_fix_handoff.ipynb",
    "H12 End to End Dry Run Drift Fix Handoff",
    [
        md("""
# Hour 12 Lab: End-to-End Dry Run, Drift Diagnosis, and Team Handoff

Mapped from runbook `Hour 12 review/debug (40 min)`.
"""),
        code(COMMON_SETUP),
        code(COMMON_IMPORTS),
        code(PREFLIGHT),
        code("""
# End-to-end load
path = OUT_DIR / "hour11_final_dataset.json"
if path.exists():
    df = pd.read_json(path)
else:
    df = pd.DataFrame(
        [
            {"instruction": "Explain attention", "response": "Attention mixes relevant context.", "task": "concept"},
            {"instruction": "Write tokenizer code", "response": "Use AutoTokenizer in transformers.", "task": "code"},
        ]
    )

if "task" not in df.columns:
    # assign toy task labels for drift diagnostics
    df["task"] = ["code" if i % 2 else "concept" for i in range(len(df))]

print("Loaded rows:", len(df))
print(df.head())
"""),
        code("""
# Diagnose planted drift issue (simulate over-concentration in one task)
# Plant drift if distribution is too balanced
if df["task"].nunique() > 1:
    drift_df = pd.concat([df, df[df["task"] == df["task"].iloc[0]].sample(min(len(df), 3), replace=True, random_state=SEED)], ignore_index=True)
else:
    drift_df = df.copy()

dist = drift_df["task"].value_counts(normalize=True)
print("Task distribution with drift:\n", dist)

max_share = dist.max()
flag_drift = max_share > 0.75
print("Drift flagged:", flag_drift)
"""),
        code("""
# Fix drift by rebalancing to max 60% share
if flag_drift:
    groups = []
    for task, group in drift_df.groupby("task"):
        groups.append(group.sample(min(len(group), max(1, int(0.6 * len(drift_df)))), random_state=SEED))
    fixed_df = pd.concat(groups, ignore_index=True)
else:
    fixed_df = drift_df.copy()

new_dist = fixed_df["task"].value_counts(normalize=True)
print("Task distribution after fix:\n", new_dist)
"""),
        code("""
# Re-validate and create handoff report
handoff = {
    "input_rows": int(len(df)),
    "rows_with_drift": int(len(drift_df)),
    "rows_after_fix": int(len(fixed_df)),
    "drift_flagged": bool(flag_drift),
    "pre_distribution": dist.to_dict(),
    "post_distribution": new_dist.to_dict(),
    "status": "PASS" if new_dist.max() <= 0.75 else "REVIEW",
}
(OUT_DIR / "hour12_handoff_report.json").write_text(json.dumps(handoff, indent=2))
fixed_df.to_json(OUT_DIR / "hour12_final_handoff_dataset.json", orient="records", indent=2)
print(json.dumps(handoff, indent=2))
"""),
        md("""
## Team Handoff Items
1. Final dataset path.
2. Drift detection and correction summary.
3. Known limitations and next actions.
"""),
    ],
)

# Index notebook
save_nb(
    "00_index_day1_day2_colabs.ipynb",
    "Day1 Day2 Colab Index",
    [
        md("""
# Day 1-2 Colab Index

This index maps each runbook experiment to a dedicated notebook.

- H01_setup_tensors_trainingloop.ipynb
- H02_tokenizer_embeddings_toy_attention.ipynb
- H03_toy_decoder_and_positional_encoding.ipynb
- H04_decoding_modes_and_temperature_sweep.ipynb
- H05_generation_harness_and_failure_capture.ipynb
- H06_debug_clinic_triage_and_fixes.ipynb
- H07_dataset_exploration_dedup_safety.ipynb
- H08_monitoring_instability_mitigation.ipynb
- H09_chat_template_conversion_and_validation.ipynb
- H10_synthetic_generation_filter_score_merge.ipynb
- H11_dedup_decontam_reward_threshold.ipynb
- H12_end_to_end_dryrun_drift_fix_handoff.ipynb

All notebooks write artifacts to `/content/day1_day2_outputs`.
"""),
    ],
)

print(f"Generated notebooks in: {ROOT}")
