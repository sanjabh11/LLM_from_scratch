#!/usr/bin/env python3
"""Validate canonical 30-slide deck markdown files and auto-flag risk patterns."""

from __future__ import annotations

import argparse
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


CANONICAL_HEADERS = [
    "## Deck Metadata",
    "## Global Kimi Prompt (Deck-Level)",
    "## Slide-by-Slide Blueprint",
    "## QA Checklist for This Deck",
]

HYPE_PATTERNS = [
    r"\bguarantee(?:d|s)?\b",
    r"\bperfect(?:ly)?\b",
    r"\b100%\b",
    r"\bzero[- ]risk\b",
    r"\bno[- ]risk\b",
    r"\binstantly\b",
    r"\bmagic(?:al)?\b",
    r"\bbreakthrough\b",
    r"\bunlimited\b",
]


@dataclass
class Check:
    name: str
    status: str
    details: str
    severity: str  # hard | soft


def parse_slide_rows(text: str) -> list[tuple[int, str, str]]:
    lines = text.splitlines()
    rows: list[tuple[int, str, str]] = []
    i = 0
    while i < len(lines):
        m = re.match(r"^(\d+)\. \*\*Slide (\d+) - (.+)\*\*$", lines[i].strip())
        if m:
            list_idx = int(m.group(1))
            slide_idx = int(m.group(2))
            title = m.group(3).strip()
            prompt_line = ""
            if i + 1 < len(lines) and lines[i + 1].strip().startswith("Prompt instruction:"):
                prompt_line = lines[i + 1].strip()
            rows.append((list_idx, slide_idx, f"{title} || {prompt_line}"))
        i += 1
    return rows


def split_by_hour(text: str) -> tuple[str, str]:
    headings = list(re.finditer(r"^### Hour \d+ .*$", text, flags=re.MULTILINE))
    if len(headings) < 2:
        return text, ""
    second_start = headings[1].start()
    return text[:second_start], text[second_start:]


def second_hour_heading_pos(text: str) -> int:
    headings = list(re.finditer(r"^### Hour \d+ .*$", text, flags=re.MULTILINE))
    return headings[1].start() if len(headings) >= 2 else -1


def find_hype_hits(text: str) -> list[str]:
    hits: list[str] = []
    for pattern in HYPE_PATTERNS:
        if re.search(pattern, text, flags=re.IGNORECASE):
            hits.append(pattern)
    return hits


def find_duplicate_items(items: Iterable[str]) -> list[str]:
    seen: set[str] = set()
    dupes: set[str] = set()
    for item in items:
        norm = re.sub(r"\s+", " ", item.strip().lower())
        if not norm:
            continue
        if norm in seen:
            dupes.add(item.strip())
        seen.add(norm)
    return sorted(dupes)


def overlong_prompt_lines(text: str, max_words: int = 24) -> list[str]:
    bad: list[str] = []
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("Prompt instruction:"):
            words = len(re.findall(r"\b\w+\b", s))
            if words > max_words:
                bad.append(f"{words}w: {s}")
    return bad


def validate_deck(path: Path) -> list[Check]:
    text = path.read_text(encoding="utf-8")
    checks: list[Check] = []

    # Canonical headers
    missing_headers = [h for h in CANONICAL_HEADERS if h not in text]
    checks.append(
        Check(
            "Canonical headers",
            "PASS" if not missing_headers else "FAIL",
            "All required sections present" if not missing_headers else f"Missing: {', '.join(missing_headers)}",
            "hard",
        )
    )

    # Slide parsing and numbering
    rows = parse_slide_rows(text)
    list_ids = [r[0] for r in rows]
    slide_ids = [r[1] for r in rows]
    checks.append(
        Check(
            "30 slides exactly",
            "PASS" if len(rows) == 30 else "FAIL",
            f"Found {len(rows)} slide rows",
            "hard",
        )
    )
    checks.append(
        Check(
            "List numbering 1..30",
            "PASS" if list_ids == list(range(1, 31)) else "FAIL",
            "Sequential list ids" if list_ids == list(range(1, 31)) else f"Observed: {list_ids[:5]} ... {list_ids[-5:] if list_ids else []}",
            "hard",
        )
    )
    checks.append(
        Check(
            "Slide ids 1..30",
            "PASS" if slide_ids == list(range(1, 31)) else "FAIL",
            "Sequential slide ids" if slide_ids == list(range(1, 31)) else f"Observed: {slide_ids[:5]} ... {slide_ids[-5:] if slide_ids else []}",
            "hard",
        )
    )

    # Hour split at slide 16
    second_hour_pos = text.find("16. **Slide 16")
    hour2_heading_pos = second_hour_heading_pos(text)
    hour_split_ok = second_hour_pos != -1 and hour2_heading_pos != -1 and hour2_heading_pos < second_hour_pos
    checks.append(
        Check(
            "Hour split at slide 16",
            "PASS" if hour_split_ok else "FAIL",
            "Second hour heading is present before slide 16 entry" if hour_split_ok else "Heading/slide boundary mismatch",
            "hard",
        )
    )

    # One primary concept proxy: one prompt line per slide entry
    prompt_line_count = len(re.findall(r"^Prompt instruction:", text, flags=re.MULTILINE))
    checks.append(
        Check(
            "One primary concept proxy",
            "PASS" if prompt_line_count == 30 else "FAIL",
            f"Prompt instruction lines: {prompt_line_count}",
            "hard",
        )
    )

    # Hands-on fallback explicit in both hours
    hour1, hour2 = split_by_hour(text)
    hour1_fallback = bool(re.search(r"Fallback Path", hour1, flags=re.IGNORECASE))
    hour2_fallback = bool(re.search(r"Fallback Path", hour2, flags=re.IGNORECASE))
    checks.append(
        Check(
            "Fallback path explicit",
            "PASS" if (hour1_fallback and hour2_fallback) else "FAIL",
            f"Hour1 fallback: {hour1_fallback}, Hour2 fallback: {hour2_fallback}",
            "hard",
        )
    )

    # Conservative language
    hype_hits = find_hype_hits(text)
    checks.append(
        Check(
            "Hype/unsafe claims",
            "PASS" if not hype_hits else "FLAG",
            "None detected" if not hype_hits else f"Patterns: {', '.join(hype_hits)}",
            "soft",
        )
    )

    # Duplicate content
    titles = [re.split(r"\|\|", row[2])[0].strip() for row in rows]
    prompts = [re.split(r"\|\|", row[2])[1].strip() for row in rows]
    title_dupes = find_duplicate_items(titles)
    prompt_dupes = find_duplicate_items(prompts)
    checks.append(
        Check(
            "Duplicated content",
            "PASS" if not title_dupes and not prompt_dupes else "FLAG",
            "No duplicate slide titles/prompts"
            if not title_dupes and not prompt_dupes
            else f"Title dupes: {len(title_dupes)}, Prompt dupes: {len(prompt_dupes)}",
            "soft",
        )
    )

    # Overlong slide bodies
    long_lines = overlong_prompt_lines(text)
    checks.append(
        Check(
            "Overlong slide bodies",
            "PASS" if not long_lines else "FLAG",
            "No overlong prompt lines" if not long_lines else f"Over limit lines: {len(long_lines)}",
            "soft",
        )
    )

    # Canonical alignment breaks (extra hard check)
    footer_link = re.search(r"`/Users/.+hands_on_runbook_detailed\.md`", text) is not None
    checks.append(
        Check(
            "Canonical execution link",
            "PASS" if footer_link else "FAIL",
            "Runbook link present" if footer_link else "Missing detailed hands-on runbook link",
            "hard",
        )
    )

    return checks


def render_report(paths: list[Path], all_checks: dict[Path, list[Check]]) -> str:
    out: list[str] = []
    out.append("# Deck Validation Report")
    out.append("")
    out.append("| Deck File | Check | Severity | Status | Details |")
    out.append("| --- | --- | --- | --- | --- |")
    for path in paths:
        for check in all_checks[path]:
            out.append(
                f"| `{path.name}` | {check.name} | {check.severity} | {check.status} | {check.details} |"
            )
    out.append("")
    hard_fail = sum(1 for checks in all_checks.values() for c in checks if c.severity == "hard" and c.status == "FAIL")
    soft_flag = sum(1 for checks in all_checks.values() for c in checks if c.severity == "soft" and c.status in {"FAIL", "FLAG"})
    out.append(f"- Hard failures: `{hard_fail}`")
    out.append(f"- Soft flags: `{soft_flag}`")
    return "\n".join(out) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate canonical Day deck markdown files.")
    parser.add_argument("decks", nargs="+", help="Deck markdown files")
    parser.add_argument("--report", required=True, help="Output markdown report path")
    args = parser.parse_args()

    deck_paths = [Path(d).expanduser().resolve() for d in args.decks]
    for path in deck_paths:
        if not path.exists() or not path.is_file():
            raise SystemExit(f"Invalid deck path: {path}")

    all_checks = {path: validate_deck(path) for path in deck_paths}

    report = render_report(deck_paths, all_checks)
    report_path = Path(args.report).expanduser().resolve()
    report_path.write_text(report, encoding="utf-8")

    hard_failures = [c for checks in all_checks.values() for c in checks if c.severity == "hard" and c.status == "FAIL"]
    return 1 if hard_failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
