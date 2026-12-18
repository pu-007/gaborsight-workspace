#!/usr/bin/env bash
# Keep existing branches and uncommitted work intact.
set -euo pipefail
cd "$(dirname "$0")/.."
if [[ -n ${1:-} && $1 != --with-archive ]]; then
  echo 'Usage: scripts/bootstrap.sh [--with-archive]' >&2; exit 2
fi
moonx scripts/skills.mbtx
while IFS=$'\t' read -r dir origin ref; do
  [[ -z $dir || $dir == '#'* ]] && continue
  if [[ $dir == gaborsight-archive && ${1:-} != --with-archive ]]; then continue; fi
  if [[ -e $dir || -L $dir ]]; then
    if [[ ! -e $dir/.git || $(git -C "$dir" remote get-url origin) != "$origin" ]]; then
      echo "Check existing directory or origin: $dir" >&2; exit 1
    fi
    echo "Keeping $dir"
  elif [[ $dir == gaborsight-archive ]]; then
    git clone --depth=1 --branch main -- "$origin" "$dir"
  else
    git clone --branch main -- "$origin" "$dir"
  fi
done < repositories.tsv
