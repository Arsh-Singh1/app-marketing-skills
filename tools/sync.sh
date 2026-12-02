#!/bin/sh
# Copies the shared helper into every skill that uses it, and the shared limits file,
# so each skill still works when installed on its own.
set -e
cd "$(dirname "$0")/.."
for d in skills/*/; do
  if grep -q "scripts/store.py" "$d/SKILL.md"; then
    mkdir -p "$d/scripts"; cp scripts/store.py "$d/scripts/store.py"
  else
    rm -rf "$d/scripts"
  fi
done
mkdir -p skills/app-store-keywords/references
cp skills/aso-audit/references/store-limits.md skills/app-store-keywords/references/store-limits.md
echo "synced"
