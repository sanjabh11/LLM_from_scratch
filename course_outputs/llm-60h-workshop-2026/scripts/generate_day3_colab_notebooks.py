from __future__ import annotations

import json
from pathlib import Path

ROOT = Path("/Users/sanjayb/Documents/New project/course_outputs/llm-60h-workshop-2026/Colab_notebooks/day3")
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
            "language_info": {"name": "python"},
        },
        "nbformat": 4,
        "nbformat_minor": 0,
    }


def save_nb(filename: str, title: str, cells: list[dict]) -> None:
    path = ROOT / filename
    path.write_text(json.dumps(notebook(cells, title), indent=2), encoding="utf-8")


COMMON_SETUP = """
# Baseline setup for Day 3 labs.
!pip -q install transformers datasets peft trl accelerate sentencepiece pandas matplotlib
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

OUT_DIR = Path("/content/day3_outputs")
OUT_DIR.mkdir(parents=True, exist_ok=True)
print("Output dir:", OUT_DIR)
"""

PREFLIGHT = """
print("Torch version:", torch.__version__)
print("CUDA available:", torch.cuda.is_available())
print("GPU count:", torch.cuda.device_count())
smoke = torch.tensor([[1.0, 2.0], [3.0, 4.0]], device=DEVICE)
print("Smoke tensor sum:", float(smoke.sum()))
with open(OUT_DIR / "session_log.txt", "a") as f:
    f.write(f"Session start: {time.time()} | device={DEVICE}\\n")
"""


# Hour 13
save_nb(
    "H13_sft_peft_lora_qlora_foundations.ipynb",
    "H13 SFT PEFT LoRA QLoRA Foundations",
    [
        md("""
# Hour 13 Lab: SFT Methods, PEFT, LoRA, QLoRA Foundations

Objectives:
1. Compare full fine-tuning vs LoRA trainable parameters.
2. Estimate memory impact.
3. Check QLoRA path feasibility on current runtime.
"""),
        code(COMMON_SETUP),
        code(COMMON_IMPORTS),
        code(PREFLIGHT),
        code("""
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import LoraConfig, get_peft_model

ckpt = "sshleifer/tiny-gpt2"
tokenizer = AutoTokenizer.from_pretrained(ckpt)
model_full = AutoModelForCausalLM.from_pretrained(ckpt)
if tokenizer.pad_token is None:
    tokenizer.pad_token = tokenizer.eos_token

print("Checkpoint loaded:", ckpt)
"""),
        code("""
# Parameter counting utilities

def count_params(m):
    total = sum(p.numel() for p in m.parameters())
    trainable = sum(p.numel() for p in m.parameters() if p.requires_grad)
    return total, trainable

full_total, full_train = count_params(model_full)
print("Full FT total params:", full_total)
print("Full FT trainable:", full_train)
"""),
        code("""
# LoRA attach and compare
lora_cfg = LoraConfig(
    r=8,
    lora_alpha=16,
    target_modules=["c_attn", "c_proj"],
    lora_dropout=0.05,
    bias="none",
    task_type="CAUSAL_LM",
)

model_lora = AutoModelForCausalLM.from_pretrained(ckpt)
model_lora = get_peft_model(model_lora, lora_cfg)
lora_total, lora_train = count_params(model_lora)

cmp = pd.DataFrame(
    [
        {"mode": "full_finetune", "total": full_total, "trainable": full_train, "trainable_pct": 100 * full_train / full_total},
        {"mode": "lora", "total": lora_total, "trainable": lora_train, "trainable_pct": 100 * lora_train / lora_total},
    ]
)
print(cmp)
cmp.to_csv(OUT_DIR / "hour13_param_comparison.csv", index=False)
"""),
        code("""
# QLoRA feasibility gate (safe check only)
qlora_ready = False
reason = ""
try:
    import bitsandbytes as bnb  # noqa: F401
    qlora_ready = torch.cuda.is_available()
    reason = "bitsandbytes present" if qlora_ready else "bitsandbytes present but no GPU"
except Exception as e:
    reason = f"bitsandbytes unavailable: {type(e).__name__}"

report = {"qlora_ready": qlora_ready, "reason": reason}
(OUT_DIR / "hour13_qlora_gate.json").write_text(json.dumps(report, indent=2))
print(report)
"""),
        md("""
## Expected Output Checklist
- Full vs LoRA trainable parameter table saved.
- QLoRA readiness gate decision logged.
"""),
    ],
)

# Hour 14
save_nb(
    "H14_unsloth_setup_safe_colab_run.ipynb",
    "H14 Unsloth Setup Safe Colab Run",
    [
        md("""
# Hour 14 Lab: Unsloth Setup and First Safe Run

Objectives:
1. Attempt Unsloth setup.
2. Execute minimal safe generation path.
3. Fall back to Transformers path if Unsloth is unavailable.
"""),
        code(COMMON_SETUP),
        code(COMMON_IMPORTS),
        code(PREFLIGHT),
        code("""
# Attempt Unsloth install (best-effort)
# Kept in a separate cell so failures are easy to isolate.
!pip -q install unsloth || true
"""),
        code("""
from transformers import AutoModelForCausalLM, AutoTokenizer

unsloth_available = False
try:
    from unsloth import FastLanguageModel  # type: ignore
    unsloth_available = True
except Exception as e:
    print("Unsloth import failed, fallback to transformers:", type(e).__name__)

ckpt = "sshleifer/tiny-gpt2"
if unsloth_available:
    # Safe path note: for workshop reliability we still use tiny model here.
    print("Unsloth available: running safe compatibility path")

tokenizer = AutoTokenizer.from_pretrained(ckpt)
model = AutoModelForCausalLM.from_pretrained(ckpt).to(DEVICE)
if tokenizer.pad_token is None:
    tokenizer.pad_token = tokenizer.eos_token

prompt = "Supervised fine-tuning helps by"
inputs = tokenizer(prompt, return_tensors="pt").to(DEVICE)
out = model.generate(**inputs, max_new_tokens=30, do_sample=True, top_p=0.9, temperature=0.9, pad_token_id=tokenizer.eos_token_id)
text = tokenizer.decode(out[0], skip_special_tokens=True)
print(text)
"""),
        code("""
report = {
    "unsloth_available": bool(unsloth_available),
    "device": DEVICE,
    "sample_output_preview": text[:180],
}
(OUT_DIR / "hour14_unsloth_setup_report.json").write_text(json.dumps(report, indent=2))
print("Saved:", OUT_DIR / "hour14_unsloth_setup_report.json")
"""),
        md("""
## Expected Output Checklist
- Unsloth availability report.
- One successful generation output via primary or fallback path.
"""),
    ],
)

# Hour 15
save_nb(
    "H15_hyperparams_schedules_monitoring.ipynb",
    "H15 Hyperparams Schedules Monitoring",
    [
        md("""
# Hour 15 Lab: Hyperparameters, Schedules, and Monitoring

Objectives:
1. Run short sweeps for LR/batch choices.
2. Track and compare final losses.
3. Produce monitoring plots.
"""),
        code(COMMON_SETUP),
        code(COMMON_IMPORTS),
        code(PREFLIGHT),
        code("""
import matplotlib.pyplot as plt

# Tiny synthetic supervised setup
X = torch.randn(512, 16)
W_true = torch.randn(16, 16)
y = X @ W_true + 0.1 * torch.randn(512, 16)

configs = [
    {"lr": 1e-2, "batch": 16},
    {"lr": 5e-3, "batch": 32},
    {"lr": 1e-3, "batch": 64},
]

results = []
all_curves = {}
for cfg in configs:
    model = torch.nn.Sequential(torch.nn.Linear(16, 32), torch.nn.ReLU(), torch.nn.Linear(32, 16))
    opt = torch.optim.AdamW(model.parameters(), lr=cfg["lr"])
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=30)
    loss_fn = torch.nn.MSELoss()

    losses = []
    for step in range(30):
        idx = torch.randint(0, X.size(0), (cfg["batch"],))
        xb, yb = X[idx], y[idx]
        pred = model(xb)
        loss = loss_fn(pred, yb)
        opt.zero_grad()
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
        opt.step()
        sched.step()
        losses.append(float(loss))

    results.append({
        "lr": cfg["lr"],
        "batch": cfg["batch"],
        "final_loss": losses[-1],
        "best_loss": min(losses),
    })
    all_curves[f"lr={cfg['lr']},batch={cfg['batch']}"] = losses

res_df = pd.DataFrame(results)
print(res_df)
res_df.to_csv(OUT_DIR / "hour15_sweep_results.csv", index=False)
"""),
        code("""
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 4))
for name, losses in all_curves.items():
    plt.plot(losses, label=name)
plt.title("Hour 15 Loss Curves")
plt.xlabel("step")
plt.ylabel("loss")
plt.legend()
plt.tight_layout()
plt.savefig(OUT_DIR / "hour15_loss_curves.png", dpi=150)
plt.show()
print("Saved curve plot")
"""),
        md("""
## Expected Output Checklist
- Sweep results table with final/best loss.
- Loss curve plot saved.
"""),
    ],
)

# Hour 16
save_nb(
    "H16_short_sft_run_and_curve_reading.ipynb",
    "H16 Short SFT Run and Curve Reading",
    [
        md("""
# Hour 16 Lab: Short SFT Run and Curve Reading

Objectives:
1. Run a tiny instruction SFT loop.
2. Save and interpret loss trends.
3. Generate validation samples.
"""),
        code(COMMON_SETUP),
        code(COMMON_IMPORTS),
        code(PREFLIGHT),
        code("""
from transformers import AutoModelForCausalLM, AutoTokenizer

ckpt = "sshleifer/tiny-gpt2"
tokenizer = AutoTokenizer.from_pretrained(ckpt)
model = AutoModelForCausalLM.from_pretrained(ckpt).to(DEVICE)
if tokenizer.pad_token is None:
    tokenizer.pad_token = tokenizer.eos_token

pairs = [
    ("Explain tokenization.", "Tokenization maps text into integer token IDs."),
    ("What is LoRA?", "LoRA trains low-rank adapters instead of all model weights."),
    ("Why use causal mask?", "It prevents attending to future tokens during autoregressive training."),
    ("What is DPO?", "DPO aligns a model using chosen and rejected response pairs."),
]
"""),
        code("""
# Tiny SFT loop (language-model loss on concatenated prompt-response)
opt = torch.optim.AdamW(model.parameters(), lr=2e-5)
loss_history = []

for step in range(20):
    prompt, answer = pairs[step % len(pairs)]
    text = f"Instruction: {prompt}\\nAnswer: {answer}"
    batch = tokenizer(text, return_tensors="pt", truncation=True, max_length=128).to(DEVICE)
    out = model(**batch, labels=batch["input_ids"])
    loss = out.loss

    opt.zero_grad()
    loss.backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
    opt.step()

    loss_history.append(float(loss))

print("Final loss:", loss_history[-1])
"""),
        code("""
# Save curve and generate validation samples
curve_df = pd.DataFrame({"step": list(range(len(loss_history))), "loss": loss_history})
curve_df.to_csv(OUT_DIR / "hour16_loss_curve.csv", index=False)

val_prompt = "Instruction: Explain preference alignment.\\nAnswer:"
inputs = tokenizer(val_prompt, return_tensors="pt").to(DEVICE)
out = model.generate(**inputs, max_new_tokens=40, do_sample=True, top_p=0.9, temperature=0.8, pad_token_id=tokenizer.eos_token_id)
val_text = tokenizer.decode(out[0], skip_special_tokens=True)

(OUT_DIR / "hour16_validation_sample.txt").write_text(val_text)
print(val_text)
print("Saved hour16 artifacts")
"""),
        md("""
## Expected Output Checklist
- Loss curve CSV generated.
- Validation sample generated.
- Basic curve interpretation possible from trend.
"""),
    ],
)

# Hour 17
save_nb(
    "H17_preference_data_and_rejection_sampling.ipynb",
    "H17 Preference Data and Rejection Sampling",
    [
        md("""
# Hour 17 Lab: Preference Data Creation and Rejection Sampling

Objectives:
1. Generate candidate responses per prompt.
2. Rank candidates using quality heuristics.
3. Build chosen/rejected pairs.
"""),
        code(COMMON_SETUP),
        code(COMMON_IMPORTS),
        code(PREFLIGHT),
        code("""
from transformers import AutoModelForCausalLM, AutoTokenizer

ckpt = "sshleifer/tiny-gpt2"
tokenizer = AutoTokenizer.from_pretrained(ckpt)
model = AutoModelForCausalLM.from_pretrained(ckpt).to(DEVICE)
if tokenizer.pad_token is None:
    tokenizer.pad_token = tokenizer.eos_token

prompts = [
    "Explain why we use LoRA.",
    "Describe causal masking in one paragraph.",
    "What does preference alignment improve?",
]
"""),
        code("""
# Generate multiple candidates per prompt
all_candidates = []
for p in prompts:
    inputs = tokenizer(p, return_tensors="pt").to(DEVICE)
    cands = []
    for t in [0.7, 1.0, 1.3]:
        out = model.generate(**inputs, max_new_tokens=50, do_sample=True, top_p=0.92, temperature=t, pad_token_id=tokenizer.eos_token_id)
        txt = tokenizer.decode(out[0], skip_special_tokens=True)
        cands.append({"temperature": t, "text": txt})
    all_candidates.append({"prompt": p, "candidates": cands})

print("Generated candidate sets:", len(all_candidates))
"""),
        code("""
# Heuristic scorer + rejection sampling

def quality_score(text):
    toks = text.split()
    score = 0
    score += 1 if len(toks) >= 18 else 0
    score += 1 if len(set(toks)) / max(len(toks), 1) > 0.55 else 0
    score += 1 if any(k in text.lower() for k in ["model", "token", "attention", "alignment"]) else 0
    return score

pairs = []
for item in all_candidates:
    scored = []
    for c in item["candidates"]:
        scored.append({**c, "score": quality_score(c["text"])})
    scored = sorted(scored, key=lambda x: x["score"], reverse=True)
    chosen = scored[0]
    rejected = scored[-1]
    pairs.append(
        {
            "prompt": item["prompt"],
            "chosen": chosen["text"],
            "rejected": rejected["text"],
            "chosen_score": chosen["score"],
            "rejected_score": rejected["score"],
        }
    )

pairs_df = pd.DataFrame(pairs)
print(pairs_df[["prompt", "chosen_score", "rejected_score"]])
"""),
        code("""
# Export preference artifact
pref_path = OUT_DIR / "hour17_preference_pairs.json"
pref_path.write_text(json.dumps(pairs, indent=2))
print("Saved:", pref_path)
"""),
        md("""
## Expected Output Checklist
- Preference pair artifact with chosen/rejected responses.
- Scoring summary table.
"""),
    ],
)

# Hour 18
save_nb(
    "H18_dpo_practical_and_debug_clinic.ipynb",
    "H18 DPO Practical and Debug Clinic",
    [
        md("""
# Hour 18 Lab: DPO Practical + OOM/Gradient Debug Clinic

Objectives:
1. Compute toy DPO objective and inspect trend.
2. Optional mini DPO trainer path when stack is available.
3. Diagnose and fix OOM/gradient instability scenarios.
"""),
        code(COMMON_SETUP),
        code(COMMON_IMPORTS),
        code(PREFLIGHT),
        code("""
# Toy DPO objective simulation (always runnable)
# L = -log(sigmoid(beta * ((pi_c - pi_r) - (ref_c - ref_r))))
beta = 0.1
steps = 30
pi_c = torch.linspace(0.2, 1.2, steps)
pi_r = torch.linspace(0.9, 0.3, steps)
ref_c = torch.linspace(0.15, 0.5, steps)
ref_r = torch.linspace(0.6, 0.4, steps)

margin = (pi_c - pi_r) - (ref_c - ref_r)
dpo_loss = -torch.log(torch.sigmoid(beta * margin) + 1e-8)

print("Toy DPO loss first/last:", float(dpo_loss[0]), float(dpo_loss[-1]))
pd.DataFrame({"step": list(range(steps)), "dpo_loss": dpo_loss.tolist()}).to_csv(OUT_DIR / "hour18_toy_dpo_loss.csv", index=False)
"""),
        code("""
# Optional mini TRL path (best-effort, safe fallback)
trl_available = False
try:
    import trl  # noqa: F401
    trl_available = True
except Exception as e:
    print("TRL unavailable, staying on toy DPO path:", type(e).__name__)

print("trl_available:", trl_available)
"""),
        code("""
# Debug clinic: OOM-like + gradient instability and mitigation
# 1) OOM-like stress (safe capture)
try:
    _ = torch.randn((22000, 22000), device=DEVICE)
    print("Large allocation succeeded unexpectedly")
except Exception as e:
    print("Captured OOM/runtime issue:", type(e).__name__)

# 2) Gradient instability simulation
lin = torch.nn.Linear(8, 8)
opt = torch.optim.SGD(lin.parameters(), lr=1.0)  # intentionally aggressive
x = torch.randn(64, 8)
y = 10 * torch.randn(64, 8)
loss_fn = torch.nn.MSELoss()

unstable_losses = []
for _ in range(8):
    pred = lin(x)
    loss = loss_fn(pred, y)
    opt.zero_grad()
    loss.backward()
    opt.step()
    unstable_losses.append(float(loss))

# Mitigation: lower LR + grad clipping
lin2 = torch.nn.Linear(8, 8)
opt2 = torch.optim.SGD(lin2.parameters(), lr=0.05)
stable_losses = []
for _ in range(8):
    pred = lin2(x)
    loss = loss_fn(pred, y)
    opt2.zero_grad()
    loss.backward()
    torch.nn.utils.clip_grad_norm_(lin2.parameters(), 1.0)
    opt2.step()
    stable_losses.append(float(loss))

report = {
    "unstable_final_loss": unstable_losses[-1],
    "stable_final_loss": stable_losses[-1],
    "mitigation": "reduced_lr_plus_grad_clipping",
}
(OUT_DIR / "hour18_debug_report.json").write_text(json.dumps(report, indent=2))
print(report)
"""),
        md("""
## Expected Output Checklist
- Toy DPO loss curve artifact saved.
- OOM/gradient issues captured and mitigated.
- Debug report exported.
"""),
    ],
)

# Index notebook
save_nb(
    "00_index_day3_colabs.ipynb",
    "Day3 Colab Index",
    [
        md("""
# Day 3 Colab Index (Hours 13-18)

- H13_sft_peft_lora_qlora_foundations.ipynb
- H14_unsloth_setup_safe_colab_run.ipynb
- H15_hyperparams_schedules_monitoring.ipynb
- H16_short_sft_run_and_curve_reading.ipynb
- H17_preference_data_and_rejection_sampling.ipynb
- H18_dpo_practical_and_debug_clinic.ipynb

All artifacts are written to `/content/day3_outputs`.
"""),
    ],
)

print(f"Generated Day 3 notebooks in: {ROOT}")
