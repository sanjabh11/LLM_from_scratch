#!/usr/bin/env python3
"""Run one CEIP campaign per day with deterministic weekday rotation."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path


DEFAULT_WEEKDAY_MAP = {
    0: "1",  # Monday
    1: "2",  # Tuesday
    2: "3",  # Wednesday
    3: "4",  # Thursday
    4: "5",  # Friday
    5: "1",  # Saturday
    6: "2",  # Sunday
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run daily CEIP campaign batch")
    parser.add_argument("--batch-size", type=int, default=10)
    parser.add_argument("--output-dir", default="./outreach_outputs")
    parser.add_argument("--history-notes-file")
    parser.add_argument("--campaign-id", help="Override auto-rotation and run a specific campaign")
    parser.add_argument(
        "--env-file",
        default=".env",
        help="Optional env file to load OPENAI_API_KEY and SERPER_API_KEY from.",
    )
    parser.add_argument("--dry-run", action="store_true")
    return parser.parse_args()


def maybe_load_env_file(env_file: str) -> None:
    env_path = Path(env_file)
    if not env_path.exists():
        return
    for line in env_path.read_text().splitlines():
        raw = line.strip()
        if not raw or raw.startswith("#") or "=" not in raw:
            continue
        key, value = raw.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key:
            os.environ[key] = value


def main() -> int:
    args = parse_args()
    maybe_load_env_file(args.env_file)
    provider = (os.getenv("CEIP_LLM_PROVIDER") or "openai").strip().lower()
    if provider not in {"openai", "perplexity"}:
        print(f"Error: Unsupported CEIP_LLM_PROVIDER '{provider}'", file=sys.stderr)
        return 1
    llm_key = "PERPLEXITY_API_KEY" if provider == "perplexity" else "OPENAI_API_KEY"
    if not os.getenv(llm_key):
        print(f"Error: Missing {llm_key}", file=sys.stderr)
        return 1
    if not os.getenv("SERPER_API_KEY"):
        print("Error: Missing SERPER_API_KEY", file=sys.stderr)
        return 1

    campaign_id = args.campaign_id or DEFAULT_WEEKDAY_MAP[datetime.now().weekday()]

    script_path = Path(__file__).with_name("ceip_linkedin_outreach.py")
    command = [
        sys.executable,
        str(script_path),
        "--provider",
        provider,
        "--campaign-id",
        campaign_id,
        "--batch-size",
        str(args.batch_size),
        "--output-dir",
        args.output_dir,
        "--no-human-input",
    ]

    if args.history_notes_file:
        command.extend(["--history-notes-file", args.history_notes_file])
    if args.dry_run:
        command.append("--dry-run")

    print("Running:", " ".join(command))
    return subprocess.call(command)


if __name__ == "__main__":
    raise SystemExit(main())
