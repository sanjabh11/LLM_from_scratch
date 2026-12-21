#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'USAGE'
Usage:
  scripts/project-bootstrap.sh <target-repo-path> [--force]

Description:
  Copies the local prompts template into <target-repo-path>/prompts.

Options:
  --force   If target prompts exists, move it to a timestamped backup, then copy.
USAGE
}

if [[ ${1:-} == "-h" || ${1:-} == "--help" || $# -lt 1 || $# -gt 2 ]]; then
  usage
  exit $([[ $# -ge 1 ]] && echo 0 || echo 1)
fi

TARGET_PATH="$1"
FORCE="false"
if [[ ${2:-} == "--force" ]]; then
  FORCE="true"
elif [[ $# -eq 2 ]]; then
  echo "Error: Unknown option '$2'"
  usage
  exit 1
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SOURCE_PROMPTS_DIR="$(cd "$SCRIPT_DIR/../prompts" && pwd)"
TARGET_REPO="$(cd "$TARGET_PATH" && pwd)"
TARGET_PROMPTS_DIR="$TARGET_REPO/prompts"
SOURCE_REPO="$(cd "$SCRIPT_DIR/.." && pwd)"

if [[ "$TARGET_REPO" == "$SOURCE_REPO" ]]; then
  echo "Error: target repo is this template repo. Use a different destination."
  exit 1
fi

if [[ -e "$TARGET_PROMPTS_DIR" ]]; then
  if [[ "$FORCE" != "true" ]]; then
    echo "Error: $TARGET_PROMPTS_DIR already exists. Re-run with --force to replace with backup."
    exit 1
  fi

  TS="$(date +%Y%m%d%H%M%S)"
  BACKUP_DIR="$TARGET_REPO/prompts.backup.$TS"
  mv "$TARGET_PROMPTS_DIR" "$BACKUP_DIR"
  echo "Backed up existing prompts to: $BACKUP_DIR"
fi

cp -R "$SOURCE_PROMPTS_DIR" "$TARGET_PROMPTS_DIR"

echo "Installed prompts template to: $TARGET_PROMPTS_DIR"
echo "Next step: fill $TARGET_PROMPTS_DIR/templates/spec-kit/project-spec-template.md"
