---
name: ceip-linkedin-outreach-draft-generator
description: Generate compliant, personalized LinkedIn outreach draft batches for CEIP campaigns using CrewAI research, personalization, drafting, auditing, and optimization agents. Use when a user asks to run or improve CEIP/LinkedIn outreach workflows, produce campaign-specific connection note + follow-up A/B drafts, enforce forbidden-claim rules, or operationalize a reusable agentic outreach pipeline.
---

# CEIP LinkedIn Outreach Draft Generator

## Overview

Run a reusable CrewAI pipeline that researches public LinkedIn prospects, extracts personalization signals, drafts A/B connection and follow-up messages, audits compliance, and ranks approved variants.

Use the bundled scripts for deterministic execution instead of rebuilding the workflow each run.

## Quick Start

1. Install dependencies.

```bash
pip install "crewai[all]" langchain-openai
```

2. Set required environment variables.

```bash
export OPENAI_API_KEY="..."
export SERPER_API_KEY="..."
```

3. Run a dry check for Campaign 1.

```bash
python scripts/ceip_linkedin_outreach.py --campaign-id 1 --batch-size 10 --dry-run
```

4. Run the full batch.

```bash
python scripts/ceip_linkedin_outreach.py --campaign-id 1 --batch-size 10 --output-dir ./outreach_outputs
```

5. Run unattended daily rotation (Mon->Fri maps to campaigns 1->5).

```bash
python scripts/run_daily_campaign.py --batch-size 10 --output-dir ./outreach_outputs
```

## Execution Plan

Run this sequence in order:

1. Validate campaign config and template limits.
- Enforce connection template length <= 250 chars.
- Refuse placeholder campaigns.

2. Select model with fallback.
- Probe `gpt-5.3-codex` first.
- Fall back to `gpt-5.2-codex`/`gpt-5-codex`, then `o1-preview`, then `gpt-4o`.
- Override with `--model` or `CEIP_MODEL` when needed.

3. Run hierarchical CrewAI workflow.
- `LinkedIn Prospect Researcher` uses `SerperDevTool` + `ScrapeWebsiteTool`.
- `Personalization Insight Extractor` pulls verifiable public details.
- `Message Crafter` generates A/B drafts from campaign templates.
- `Ethics and Compliance Auditor` rejects forbidden claims or limit violations.
- `Template Optimizer` ranks approved variants with optional human gate.

4. Persist outputs.
- Save raw crew output (`*-raw.md`).
- Save approved rows (`*-approved.json` and `*-approved.csv`) when parseable.

5. Apply manual send policy.
- Copy/paste manually into LinkedIn.
- Do not auto-send messages.

## Campaign Configuration

Edit `scripts/campaigns.py` to maintain campaign playbook settings.

- Campaign 1 is fully configured from your provided playbook.
- Campaigns 2-5 are placeholders by design and fail fast until exact templates/queries are added.
- Keep claim guardrails in `forbidden_claims` strict and campaign-specific.

Use `python scripts/ceip_linkedin_outreach.py --list-campaigns` to check ready vs placeholder status.

## High-Value Flags

- `--human-input` / `--no-human-input`: enable or disable approval gate in optimization task.
- `--no-model-probe`: skip availability probing if your model route is guaranteed.
- `--max-rpm <n>`: tune request rate for reliability.
- `--verbose 0|1|2`: control execution verbosity.

## Resources

- `scripts/ceip_linkedin_outreach.py`: Main production runner.
- `scripts/run_daily_campaign.py`: Unattended daily runner with weekday campaign rotation.
- `scripts/campaigns.py`: Campaign playbook source-of-truth.
- `references/research-notes.md`: Current design rationale + official source links.
- `references/campaign-template.md`: Fill-in checklist for campaigns 2-5.
