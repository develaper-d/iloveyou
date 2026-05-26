#!/usr/bin/env bash
set -e

usage() {
  echo "Usage: $0 <github-username> <repo-name>"
  exit 2
}

if [ "$#" -ne 2 ]; then
  usage
fi

USERNAME="$1"
REPO="$2"

HERE=$(pwd)
echo "Working in $HERE"

if [ ! -d .git ]; then
  git init
fi

git add iloveyou.py README.md import_helper.py || true
if git diff --staged --quiet; then
  echo "No changes staged; committing anyway to ensure repository has at least one commit"
fi
git commit -m "Add iloveyou and helpers" || true

if command -v gh >/dev/null 2>&1; then
  echo "gh detected — creating repo and pushing via gh"
  gh repo create "${USERNAME}/${REPO}" --public --source=. --remote=origin --push
else
  REMOTE_URL="https://github.com/${USERNAME}/${REPO}.git"
  echo "gh not found. I'll try to add remote ${REMOTE_URL} and push."
  git remote remove origin 2>/dev/null || true
  git remote add origin "${REMOTE_URL}"
  echo "Pushing to origin (you may be prompted to authenticate)..."
  git push -u origin main || git push -u origin master
fi

echo
echo "If push succeeded, the raw URL will be:" 
echo "https://raw.githubusercontent.com/${USERNAME}/${REPO}/main/iloveyou.py"
echo
echo "If the branch is 'master' instead of 'main', replace '/main/' with '/master/' in the URL above."
