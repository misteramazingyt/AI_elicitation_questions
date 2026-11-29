#!/bin/bash
# Publish docs/index.html to the gh-pages branch, which GitHub Pages serves at
# https://misteramazingyt.github.io/AI_elicitation_questions/
# Run after scripts/build_viewer_html.py; needs push access to origin.
set -euo pipefail
cd "$(dirname "$0")/.."
src="$PWD/docs/index.html"
tmp=$(mktemp -d)
trap 'git worktree remove --force "$tmp"' EXIT
git fetch -q origin gh-pages
git worktree add -q "$tmp" origin/gh-pages --detach
cp "$src" "$tmp/index.html"
cd "$tmp"
git add index.html
git diff --cached --quiet && { echo "gh-pages already up to date"; exit 0; }
git commit -q -m "Publish the panel viewer (from main $(git -C "$OLDPWD" rev-parse --short HEAD))"
git push -q origin HEAD:gh-pages
echo "published; live in about a minute"
