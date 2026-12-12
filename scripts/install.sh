#!/bin/sh
# Install (or update) day-one-spec as a global Claude Code skill.
#   sh -c "$(curl -fsSL https://raw.githubusercontent.com/tirandagan/day-one-spec/main/scripts/install.sh)"
set -e

REPO="https://github.com/tirandagan/day-one-spec.git"
DEST="${DAY_ONE_SPEC_HOME:-$HOME/.claude/skills/day-one-spec}"

command -v git >/dev/null 2>&1 || { echo "git is required but was not found." >&2; exit 1; }

if [ -d "$DEST/.git" ]; then
  echo "Updating $DEST"
  git -C "$DEST" pull --ff-only
else
  echo "Installing to $DEST"
  mkdir -p "$(dirname "$DEST")"
  git clone --depth 1 "$REPO" "$DEST"
fi

[ -f "$DEST/SKILL.md" ] || { echo "Install failed: $DEST/SKILL.md is missing." >&2; exit 1; }

echo
echo "Installed. Start a new Claude Code session and type /day-one-spec."
