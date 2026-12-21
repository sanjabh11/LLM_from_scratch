#!/usr/bin/env python3
"""Semantic validator for slide prompt decks with profile-based rules."""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path


@dataclass
class CheckResult:
    name: str
    target: str
    actual: str
    status: str
    critical: bool


def count(pattern: str, text: str, flags: int = re.MULTILINE) -> int:
    return len(re.findall(pattern, text, flags))


def split_slides(text: str) -> list[tuple[str, str]]:
    matches = list(re.finditer(r"^### Slide\s+\d+:.*$", text, re.MULTILINE))
    slides: list[tuple[str, str]] = []
    for i, m in enumerate(matches):
        start = m.start()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        title = m.group(0).strip()
        body = text[start:end]
        slides.append((title, body))
    return slides


def has_all(lines: list[str], required: list[str]) -> bool:
    joined = "\n".join(lines)
    return all(r in joined for r in required)


def parse_callout_block(block: str) -> list[int]:
    nums: list[int] = []
    for m in re.finditer(r"^\s*(\d+)\.\s", block, re.MULTILINE):
        nums.append(int(m.group(1)))
    return nums


def find_block(text: str, header_regex: str) -> str:
    m = re.search(header_regex, text, re.MULTILINE)
    if not m:
        return ""
    start = m.start()
    next_header = re.search(r"^\s*(?:### Slide\s+\d+:|---|# )", text[m.end() :], re.MULTILINE)
    if next_header:
        end = m.end() + next_header.start()
    else:
        end = len(text)
    return text[start:end]


def validate_semantic(text: str, profile: str, target_slides: int) -> list[CheckResult]:
    checks: list[CheckResult] = []

    def add(name: str, target: str, actual: str, ok: bool, critical: bool = True) -> None:
        checks.append(CheckResult(name, target, actual, "PASS" if ok else "FAIL", critical))

    slides = split_slides(text)
    slide_count = len(slides)

    add("Total slides", f"== {target_slides}", str(slide_count), slide_count == target_slides)
    add("Slide separators", f">= {target_slides - 1}", str(count(r"^---$", text)), count(r"^---$", text) >= target_slides - 1)
    add("Prompt labels", f">= {target_slides}", str(count(r"\*\*Prompt:\*\*", text)), count(r"\*\*Prompt:\*\*", text) >= target_slides)

    # Profile-specific top sections
    if profile == "golden-sample":
        add("Critical instructions block", ">=1", str(count(r"CRITICAL INSTRUCTIONS FOR", text)), count(r"CRITICAL INSTRUCTIONS FOR", text) >= 1)
        add(
            "Abbreviation reference block",
            ">=1",
            str(count(r"ABBREVIATION REFERENCE FOR BEGINNERS", text)),
            count(r"ABBREVIATION REFERENCE FOR BEGINNERS", text) >= 1,
        )
        add("Master theme block", ">=1", str(count(r"MASTER THEME", text)), count(r"MASTER THEME", text) >= 1)
        add("Final quality gate section", ">=1", str(count(r"^#\s*📊\s*QUALITY GATE", text)), count(r"^#\s*📊\s*QUALITY GATE", text) >= 1)

    # Forbidden tokens
    owl_box = count(r"OWL BOX", text)
    add("Forbidden OWL BOX", "== 0", str(owl_box), owl_box == 0)

    defense_terms = count(r"Defense:|DRDO:", text)
    add("Forbidden Defense/DRDO", "== 0", str(defense_terms), defense_terms == 0)

    leakage = count(r"Coffee-Shop Intuition|First-Principles Blueprint", text)
    add("Feynman label leakage", "== 0", str(leakage), leakage == 0, critical=False)

    # Global counts
    add("VISUAL STORY blocks", ">= 12", str(count(r"VISUAL STORY", text)), count(r"VISUAL STORY", text) >= 12, critical=False)
    add("THOUGHT EXPERIMENT blocks", ">= 6", str(count(r"THOUGHT EXPERIMENT", text)), count(r"THOUGHT EXPERIMENT", text) >= 6, critical=False)
    add("- Visual lines", ">= 84", str(count(r"^- Visual:", text)), count(r"^- Visual:", text) >= 84, critical=False)
    add("NEXT connectors", ">= 10", str(count(r"NEXT:", text)), count(r"NEXT:", text) >= 10, critical=False)

    # Agenda lab markers
    agenda_block = ""
    for title, body in slides:
        if "Session Agenda" in title or "Agenda" in title:
            agenda_block = body
            break
    agenda_labs = count(r"🔬", agenda_block)
    add("Agenda lab markers", ">= 2", str(agenda_labs), agenda_labs >= 2, critical=False)

    # Per-slide semantic checks
    concept_slides = 0
    concept_failures = 0
    callout15_fail = 0
    lab_slides = 0
    lab_obj_fail = 0

    for _, body in slides:
        is_concept = "PANEL 1 (" in body or "7-panel" in body or "7-PANEL" in body
        is_lab = "Hands-on Lab" in body or "Hands-On Lab" in body

        if is_concept:
            concept_slides += 1
            reqs = ["VISUAL STORY", "CALLOUTS (15)", "BEGINNER", "NEXT:"]
            if not has_all([body], reqs):
                concept_failures += 1

            cb = find_block(body, r"CALLOUTS \(15\):")
            nums = parse_callout_block(cb)
            if nums != list(range(1, 16)):
                callout15_fail += 1

            if count(r"^- Visual:", body) < 7:
                concept_failures += 1

        if is_lab:
            lab_slides += 1
            if "OBJECTIVE:" not in body:
                lab_obj_fail += 1

    add("Concept slide semantic failures", "== 0", str(concept_failures), concept_failures == 0)
    add("Callout(15) order failures", "== 0", str(callout15_fail), callout15_fail == 0)
    add("Lab OBJECTIVE failures", "== 0", str(lab_obj_fail), lab_obj_fail == 0, critical=False)
    add("Detected concept slides", ">= 12", str(concept_slides), concept_slides >= 12, critical=False)
    add("Detected lab slides", ">= 2", str(lab_slides), lab_slides >= 2, critical=False)

    # Required anchors
    add("CALLOUTS (12)", ">= 4", str(count(r"CALLOUTS \(12\)", text)), count(r"CALLOUTS \(12\)", text) >= 4, critical=False)
    add("ANSWER KEY", ">= 1", str(count(r"ANSWER KEY", text)), count(r"ANSWER KEY", text) >= 1)
    add("SKILLS GAINED", ">= 1", str(count(r"SKILLS GAINED", text)), count(r"SKILLS GAINED", text) >= 1)

    return checks


def validate_basic(text: str, target_slides: int) -> list[CheckResult]:
    checks: list[CheckResult] = []

    def add(name: str, target: str, actual: int, ok: bool, critical: bool = True) -> None:
        checks.append(CheckResult(name, target, str(actual), "PASS" if ok else "FAIL", critical))

    add("Total slides", f"== {target_slides}", count(r"^### Slide", text), count(r"^### Slide", text) == target_slides)
    add("Separators", f">= {target_slides - 1}", count(r"^---$", text), count(r"^---$", text) >= target_slides - 1)
    add("Prompt labels", f">= {target_slides}", count(r"\*\*Prompt:\*\*", text), count(r"\*\*Prompt:\*\*", text) >= target_slides)
    add("Forbidden OWL BOX", "== 0", count(r"OWL BOX", text), count(r"OWL BOX", text) == 0)
    return checks


def print_report(checks: list[CheckResult], path: Path, profile: str, strict: bool) -> None:
    mode = "semantic" if strict else "basic"
    print(f"Deck validation report: {path}")
    print(f"Profile: {profile} | Mode: {mode}")
    print("| Check | Target | Actual | Status | Critical |")
    print("| --- | --- | --- | --- | --- |")
    for c in checks:
        print(f"| {c.name} | {c.target} | {c.actual} | {c.status} | {'yes' if c.critical else 'no'} |")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a markdown slide prompt deck.")
    parser.add_argument("deck", help="Path to deck markdown file")
    parser.add_argument("--target-slides", type=int, default=30, help="Expected number of slides (default: 30)")
    parser.add_argument("--profile", choices=["golden-sample", "nb3-strict"], default="nb3-strict")
    parser.add_argument("--strict-semantic", action="store_true", help="Enable semantic validation rules")
    args = parser.parse_args()

    path = Path(args.deck).expanduser().resolve()
    if not path.exists() or not path.is_file():
        print(f"[ERROR] Invalid file: {path}")
        return 2

    text = path.read_text(encoding="utf-8")
    checks = validate_semantic(text, args.profile, args.target_slides) if args.strict_semantic else validate_basic(text, args.target_slides)
    print_report(checks, path, args.profile, args.strict_semantic)

    critical_failures = [c for c in checks if c.critical and c.status == "FAIL"]
    if critical_failures:
        print(f"\n[FAIL] Critical checks failed: {len(critical_failures)}")
        return 1

    soft_failures = [c for c in checks if not c.critical and c.status == "FAIL"]
    if soft_failures:
        print(f"\n[WARN] Non-critical checks failed: {len(soft_failures)}")
    else:
        print("\n[PASS] All checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
