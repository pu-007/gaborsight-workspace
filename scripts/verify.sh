#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
if [[ -n ${1:-} && $1 != --browser ]]; then
  echo 'Usage: scripts/verify.sh [--browser]' >&2; exit 2
fi
moon version --all
moonx scripts/skills.mbtx
for dir in gaborsight-science gaborsight-lab; do
  [[ -e $dir/.git && -f $dir/moon.mod ]] || { echo "Missing $dir. Run scripts/bootstrap.sh" >&2; exit 1; }
  (
    cd "$dir"
    echo "Checking $dir"
    moon fmt --check
    moon check --deny-warn
    moon build
    moon test --deny-warn
    if [[ $dir == gaborsight-science ]]; then
      moon test --target all --deny-warn
      moonx validation/prove.mbtx
      moon run examples/spacing | python3 validation/spacing.py
      moon run examples/spacing --target js | python3 validation/spacing.py
      moon info --target all
      git diff --exit-code -- '*.mbti'
      moon package --list
    elif [[ ${1:-} == --browser ]]; then
      python3 tests/preview.py
    fi
  )
done
