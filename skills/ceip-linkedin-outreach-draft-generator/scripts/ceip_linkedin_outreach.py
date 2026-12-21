#!/usr/bin/env python3
"""Generate compliant LinkedIn outreach drafts for CEIP campaigns using CrewAI."""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Sequence, Tuple

from campaigns import CampaignConfig, get_campaign, list_campaigns

DEFAULT_OPENAI_MODELS: Sequence[str] = (
    "gpt-4.1-mini",
    "gpt-4o-mini",
    "gpt-5.3-codex",  # preferred if available in account/region
    "gpt-5.2-codex",  # current codex-class fallback in public model docs
    "gpt-5-codex",
    "o1-preview",
    "gpt-4o",
)
DEFAULT_PERPLEXITY_MODELS: Sequence[str] = (
    "sonar",
    "sonar-pro",
    "sonar-reasoning",
    "sonar-reasoning-pro",
    "sonar-deep-research",
)
MAX_BATCH_SIZE = 15
CONNECTION_CHAR_LIMIT = 250


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run CEIP LinkedIn outreach draft generation for one campaign batch."
    )
    parser.add_argument("--campaign-id", default="1", help="Campaign ID (1-5).")
    parser.add_argument("--batch-size", type=int, default=10, help="Prospect count (capped at 15).")
    parser.add_argument(
        "--provider",
        choices=["openai", "perplexity"],
        help="LLM provider. Defaults to CEIP_LLM_PROVIDER env or openai.",
    )
    parser.add_argument("--model", help="Optional preferred model ID.")
    parser.add_argument(
        "--no-model-probe",
        action="store_true",
        help="Skip availability probing and use the first selected model directly.",
    )
    parser.add_argument("--temperature", type=float, default=0.3, help="LLM temperature.")
    parser.add_argument(
        "--output-dir",
        default="./outreach_outputs",
        help="Directory for raw and approved outputs.",
    )
    parser.add_argument(
        "--human-input",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Require human approval at optimization step.",
    )
    parser.add_argument(
        "--max-rpm",
        type=int,
        default=10,
        help="Rate-limit for crew execution.",
    )
    parser.add_argument(
        "--verbose",
        type=int,
        default=2,
        choices=[0, 1, 2],
        help="Crew verbosity level.",
    )
    parser.add_argument(
        "--list-campaigns",
        action="store_true",
        help="List campaigns and exit.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Validate config/model setup without running crew kickoff.",
    )
    parser.add_argument(
        "--history-notes-file",
        help="Optional text/markdown file with past acceptance and reply-rate learnings.",
    )
    return parser.parse_args()


def require_env(var_name: str) -> None:
    if not os.getenv(var_name):
        raise RuntimeError(f"Missing required environment variable: {var_name}")


def import_dependencies() -> Dict[str, Any]:
    try:
        from crewai import Agent, Crew, LLM, Process, Task
    except ImportError as exc:
        raise RuntimeError(
            "CrewAI is not installed. Run: pip install crewai crewai-tools"
        ) from exc

    try:
        from crewai_tools import ScrapeWebsiteTool, SerperDevTool
    except ImportError as exc:
        raise RuntimeError("crewai_tools is unavailable. Install: pip install crewai-tools") from exc

    return {
        "Agent": Agent,
        "Task": Task,
        "Crew": Crew,
        "LLM": LLM,
        "Process": Process,
        "SerperDevTool": SerperDevTool,
        "ScrapeWebsiteTool": ScrapeWebsiteTool,
    }


def dedupe_keep_order(values: Iterable[str]) -> List[str]:
    seen = set()
    result: List[str] = []
    for value in values:
        if value and value not in seen:
            seen.add(value)
            result.append(value)
    return result


def get_provider(args_provider: str | None) -> str:
    provider = (args_provider or os.getenv("CEIP_LLM_PROVIDER") or "openai").strip().lower()
    if provider not in {"openai", "perplexity"}:
        raise RuntimeError(f"Unsupported provider '{provider}'. Use openai or perplexity.")
    return provider


def get_default_models(provider: str) -> Sequence[str]:
    return DEFAULT_PERPLEXITY_MODELS if provider == "perplexity" else DEFAULT_OPENAI_MODELS


def get_llm_kwargs(provider: str) -> Dict[str, Any]:
    if provider == "perplexity":
        return {
            "api_key": os.getenv("PERPLEXITY_API_KEY"),
            "base_url": os.getenv("PERPLEXITY_BASE_URL", "https://api.perplexity.ai"),
        }
    return {}


def select_model(
    LLM: Any,
    preferred_model: str | None,
    temperature: float,
    probe: bool,
    provider: str,
) -> Tuple[Any, str]:
    env_model = os.getenv("CEIP_MODEL")
    candidates = dedupe_keep_order([preferred_model, env_model, *get_default_models(provider)])
    if not candidates:
        raise RuntimeError("No model candidates configured.")
    llm_kwargs = get_llm_kwargs(provider)

    if not probe:
        model_name = candidates[0]
        return LLM(model=model_name, temperature=temperature, **llm_kwargs), model_name

    failures: List[str] = []
    for model_name in candidates:
        llm = LLM(model=model_name, temperature=temperature, **llm_kwargs)
        try:
            llm.call("Reply with OK")
            return llm, model_name
        except Exception as exc:  # noqa: BLE001
            failures.append(f"{model_name}: {exc}")

    failure_summary = "\n".join(f"- {item}" for item in failures)
    raise RuntimeError(
        "No candidate model was available. Tried models in order:\n"
        f"{', '.join(candidates)}\n{failure_summary}"
    )


def validate_campaign_config(config: CampaignConfig) -> None:
    for idx, template in enumerate(config.connection_templates, start=1):
        if len(template) > CONNECTION_CHAR_LIMIT:
            raise ValueError(
                f"Connection template {idx} in campaign {config.campaign_id} exceeds "
                f"{CONNECTION_CHAR_LIMIT} chars."
            )
    if not config.forbidden_claims:
        raise ValueError(f"Campaign {config.campaign_id} must define forbidden_claims.")


def build_agents(
    Agent: Any,
    llm: Any,
    config: CampaignConfig,
    batch_size: int,
    search_tool: Any,
    scrape_tool: Any,
    enable_tools: bool,
    enable_memory: bool,
) -> List[Any]:
    research_tools = [search_tool, scrape_tool] if enable_tools else []
    insight_tools = [scrape_tool] if enable_tools else []

    researcher = Agent(
        role="LinkedIn Prospect Researcher",
        goal=(
            f"Find {batch_size} high-fit prospects for {config.name} using only public "
            "LinkedIn pages discoverable by web search"
        ),
        backstory=(
            "Use ethical public web search patterns with site:linkedin.com filters. "
            "Extract only verifiable details such as role, company, recent public activity, and profile URL."
        ),
        tools=research_tools,
        llm=llm,
        verbose=True,
    )

    insight = Agent(
        role="Personalization Insight Extractor",
        goal="Extract 2-3 specific personalization points per prospect from verifiable public data",
        backstory=(
            "Read profiles and public pages closely. Avoid speculation and private-data assumptions."
        ),
        tools=insight_tools,
        llm=llm,
        verbose=True,
    )

    crafter = Agent(
        role="Message Crafter",
        goal=f"Craft A/B outreach variants per prospect in tone: {config.tone}",
        backstory=(
            "Write concise, conversational LinkedIn messages. Lead with value, avoid hard selling, "
            "and keep connection notes under platform limits."
        ),
        llm=llm,
        verbose=True,
    )

    compliance = Agent(
        role="Ethics and Compliance Auditor",
        goal=(
            "Reject any claims that violate campaign rules, enforce character limits, "
            "and keep only compliant drafts"
        ),
        backstory=(
            "Strict reviewer for language risk, overclaiming, and policy constraints. "
            f"Never allow: {', '.join(config.forbidden_claims)}."
        ),
        llm=llm,
        verbose=True,
    )

    optimizer = Agent(
        role="Template Optimizer",
        goal="Rank variants by estimated acceptance and suggest measurable improvements",
        backstory=(
            "Use outreach heuristics and prior batch patterns to improve acceptance quality over time."
        ),
        llm=llm,
        verbose=True,
        memory=enable_memory,
    )

    return [researcher, insight, crafter, compliance, optimizer]


def build_tasks(
    Task: Any,
    agents: Sequence[Any],
    config: CampaignConfig,
    batch_size: int,
    human_input: bool,
    history_notes: str,
) -> List[Any]:
    template_bundle = {
        "connection_templates": config.connection_templates,
        "followup_templates": config.followup_templates,
        "forbidden_claims": config.forbidden_claims,
        "connection_char_limit": CONNECTION_CHAR_LIMIT,
        "tone": config.tone,
    }

    research = Task(
        description=(
            f"Run this query exactly: {config.search_query}\n"
            f"Return {batch_size} prospects with public LinkedIn URLs. "
            "Prioritize relevance and recency."
        ),
        expected_output=(
            "Markdown table with columns: Name | Company | Title | Profile URL | "
            "Recent Activity Snippet"
        ),
        agent=agents[0],
    )

    insight = Task(
        description=(
            "For each researched profile URL, extract 2-3 verifiable personalization details "
            "from public profile/post content only."
        ),
        expected_output=(
            "JSON array, one object per prospect: prospect_name, profile_url, "
            "personalization_points[], confidence_notes"
        ),
        context=[research],
        agent=agents[1],
    )

    craft = Task(
        description=(
            "Generate outreach drafts using these campaign rules and templates:\n"
            f"{json.dumps(template_bundle, indent=2)}\n"
            "For each prospect include: engagement_comment, connection_variant_a, "
            "connection_variant_b, followup_a, followup_b."
        ),
        expected_output=(
            "JSON array with one object per prospect and all five text fields above. "
            "Connection variants must be <= 250 chars."
        ),
        context=[insight],
        agent=agents[2],
    )

    audit = Task(
        description=(
            "Audit each draft for forbidden claims and tone compliance. Reject violating rows and "
            "return only approved rows. Include rejected rows with reasons in a separate list."
        ),
        expected_output=(
            "JSON object with keys approved[] and rejected[]. approved[] objects contain: "
            "prospect_name, profile_url, engagement_comment, connection_variant_a, "
            "connection_variant_b, followup_a, followup_b."
        ),
        context=[craft],
        agent=agents[3],
    )

    optimize = Task(
        description=(
            "Rank approved variants by estimated connection acceptance probability and add concise "
            "optimization notes for next batch experimentation.\n"
            "Use this historical performance context when available:\n"
            f"{history_notes}"
        ),
        expected_output=(
            "Final output with: ranked markdown table of approved drafts + optimization notes section"
        ),
        context=[audit],
        agent=agents[4],
        human_input=human_input,
    )

    return [research, insight, craft, audit, optimize]


def extract_text(result: Any) -> str:
    if hasattr(result, "raw"):
        return str(result.raw)
    if hasattr(result, "output"):
        return str(result.output)
    return str(result)


def extract_json_payload(text: str) -> Dict[str, Any] | None:
    code_block_match = re.search(r"```json\s*(.*?)\s*```", text, flags=re.IGNORECASE | re.DOTALL)
    if code_block_match:
        payload = code_block_match.group(1).strip()
        try:
            return json.loads(payload)
        except json.JSONDecodeError:
            pass

    object_match = re.search(r"\{[\s\S]*\}", text)
    if object_match:
        candidate = object_match.group(0)
        try:
            return json.loads(candidate)
        except json.JSONDecodeError:
            return None
    return None


def text_blob(value: Any) -> str:
    if isinstance(value, dict):
        return " ".join(text_blob(v) for v in value.values())
    if isinstance(value, list):
        return " ".join(text_blob(v) for v in value)
    return str(value)


def filter_approved_rows(payload: Dict[str, Any], config: CampaignConfig) -> List[Dict[str, Any]]:
    approved_rows = payload.get("approved", [])
    if not isinstance(approved_rows, list):
        return []

    cleaned: List[Dict[str, Any]] = []
    forbidden_lower = [claim.lower() for claim in config.forbidden_claims]

    for row in approved_rows:
        if not isinstance(row, dict):
            continue

        blob = text_blob(row).lower()
        if any(claim in blob for claim in forbidden_lower):
            continue

        too_long = False
        for key, value in row.items():
            if "connection" in key.lower() and isinstance(value, str) and len(value) > CONNECTION_CHAR_LIMIT:
                too_long = True
                break
        if too_long:
            continue

        cleaned.append(row)

    return cleaned


def write_outputs(
    output_dir: Path,
    campaign_id: str,
    model_name: str,
    raw_text: str,
    approved_rows: List[Dict[str, Any]],
) -> Tuple[Path, Path | None, Path | None]:
    output_dir.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")

    raw_path = output_dir / f"ceip-campaign-{campaign_id}-{timestamp}-raw.md"
    raw_path.write_text(
        f"# CEIP Outreach Raw Output\n\n- Campaign: {campaign_id}\n- Model: {model_name}\n- Timestamp (UTC): {timestamp}\n\n{raw_text}\n"
    )

    if not approved_rows:
        return raw_path, None, None

    approved_json_path = output_dir / f"ceip-campaign-{campaign_id}-{timestamp}-approved.json"
    approved_json_path.write_text(json.dumps(approved_rows, indent=2))

    approved_csv_path = output_dir / f"ceip-campaign-{campaign_id}-{timestamp}-approved.csv"
    fieldnames = sorted({key for row in approved_rows for key in row.keys()})
    with approved_csv_path.open("w", newline="") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(approved_rows)

    return raw_path, approved_json_path, approved_csv_path


def print_campaigns() -> None:
    print("Available campaigns:")
    for config in list_campaigns():
        status = "READY" if not config.is_placeholder else "PLACEHOLDER"
        print(f"- {config.campaign_id}: {config.name} [{status}]")


def main() -> int:
    args = parse_args()

    if args.list_campaigns:
        print_campaigns()
        return 0

    try:
        config = get_campaign(args.campaign_id)
        validate_campaign_config(config)
        batch_size = max(1, min(args.batch_size, MAX_BATCH_SIZE))
        provider = get_provider(args.provider)
        model_candidates = dedupe_keep_order(
            [args.model, os.getenv("CEIP_MODEL"), *get_default_models(provider)]
        )

        if args.dry_run:
            print("Dry run complete (planning mode).")
            print(f"Campaign: {config.campaign_id} - {config.name}")
            print(f"Batch size: {batch_size}")
            print(f"Provider: {provider}")
            print(
                "Model fallback order: "
                + " -> ".join(model_candidates)
            )
            print("Tools: web_search=SerperDevTool, browse_page=ScrapeWebsiteTool")
            llm_key_name = "PERPLEXITY_API_KEY" if provider == "perplexity" else "OPENAI_API_KEY"
            print(
                f"Env status: {llm_key_name}="
                + ("set" if os.getenv(llm_key_name) else "missing")
                + ", SERPER_API_KEY="
                + ("set" if os.getenv("SERPER_API_KEY") else "missing")
            )
            return 0

        if provider == "perplexity":
            require_env("PERPLEXITY_API_KEY")
        else:
            require_env("OPENAI_API_KEY")
        require_env("SERPER_API_KEY")

        deps = import_dependencies()
        llm, selected_model = select_model(
            deps["LLM"],
            preferred_model=args.model,
            temperature=args.temperature,
            probe=not args.no_model_probe,
            provider=provider,
        )
        provider_supports_tool_calling = provider == "openai"
        provider_supports_memory = provider == "openai"

        history_notes = "No prior metrics provided for this run."
        if args.history_notes_file:
            history_path = Path(args.history_notes_file)
            history_notes = history_path.read_text().strip() or history_notes

        search_tool = deps["SerperDevTool"]()
        scrape_tool = deps["ScrapeWebsiteTool"]()

        agents = build_agents(
            deps["Agent"],
            llm,
            config,
            batch_size,
            search_tool,
            scrape_tool,
            enable_tools=provider_supports_tool_calling,
            enable_memory=provider_supports_memory,
        )
        tasks = build_tasks(
            deps["Task"],
            agents,
            config,
            batch_size,
            human_input=args.human_input,
            history_notes=history_notes,
        )

        crew_kwargs: Dict[str, Any] = {
            "agents": agents,
            "tasks": tasks,
            "verbose": args.verbose > 0,
            "memory": provider_supports_memory,
            "cache": True,
            "max_rpm": args.max_rpm,
            "planning": False,
        }
        if provider == "perplexity":
            crew_kwargs["process"] = deps["Process"].sequential
        else:
            crew_kwargs["process"] = deps["Process"].hierarchical
            crew_kwargs["manager_agent"] = deps["Agent"](
                role="Campaign Workflow Manager",
                goal="Coordinate outreach workflow tasks and enforce final quality gates.",
                backstory=(
                    "Ensure all task outputs are coherent, compliant, and production-ready before finalization."
                ),
                llm=llm,
                verbose=args.verbose > 0,
            )

        crew = deps["Crew"](**crew_kwargs)

        result = crew.kickoff()
        raw_text = extract_text(result)
        payload = extract_json_payload(raw_text) or {}
        approved_rows = filter_approved_rows(payload, config)

        raw_path, json_path, csv_path = write_outputs(
            Path(args.output_dir),
            args.campaign_id,
            selected_model,
            raw_text,
            approved_rows,
        )

        print("\nCEIP outreach batch complete.")
        print(f"Campaign: {config.campaign_id} - {config.name}")
        print(f"Model used: {selected_model}")
        print(f"Raw output: {raw_path}")
        if json_path and csv_path:
            print(f"Approved drafts (JSON): {json_path}")
            print(f"Approved drafts (CSV): {csv_path}")
            print(f"Approved rows: {len(approved_rows)}")
        else:
            print("No machine-parseable approved rows found; review raw output manually.")

        print("Manual LinkedIn action only: copy/paste approved drafts; do not auto-send.")
        return 0

    except Exception as exc:  # noqa: BLE001
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
