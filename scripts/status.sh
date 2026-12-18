#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
printf 'workspace\n'
git status --short --branch
while IFS=$'\t' read -r dir origin ref; do
  [[ -z $dir || $dir == '#'* ]] && continue
  if [[ ! -e $dir/.git ]]; then printf '\n%s (absent)\n' "$dir"; continue; fi
  head=$(git -C "$dir" rev-parse --verify HEAD)
  printf '\n%s %s' "$dir" "${head:0:10}"
  if [[ $head != "$ref" ]]; then printf ' (baseline %s)' "${ref:0:10}"; fi
  if [[ $(git -C "$dir" remote get-url origin) != "$origin" ]]; then printf ' (different origin)'; fi
  printf '\n'
  git -C "$dir" status --short --branch
done < repositories.tsv
