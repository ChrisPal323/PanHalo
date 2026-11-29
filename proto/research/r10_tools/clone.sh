#!/bin/bash
# usage: clone.sh owner/repo [sparse-path ...]
# Shallow clone into the scratch r10 directory (one new directory per repository). Read-only use afterwards.
# With sparse paths: partial clone (no blobs until checkout) + sparse checkout of only those paths.
BASE="${R10_SCRATCH:?set R10_SCRATCH to the session scratch directory}/r10"
LIST=/home/user/panhalo/proto/research/r10_tools/clones.tsv
repo="$1"; shift
dir="$BASE/$(echo "$repo" | tr '/' '__' | sed 's#/#__#')"
dir="$BASE/${repo//\//__}"
if [ -d "$dir/.git" ]; then echo "exists: $dir"; else
  if [ $# -gt 0 ]; then
    git -c core.hooksPath=/dev/null clone --quiet --depth 1 --filter=blob:none --sparse "https://github.com/$repo.git" "$dir" || { echo "CLONE FAILED $repo"; exit 1; }
    git -C "$dir" -c core.hooksPath=/dev/null sparse-checkout set --no-cone "$@" >/dev/null 2>&1 || git -C "$dir" sparse-checkout set "$@"
  else
    git -c core.hooksPath=/dev/null clone --quiet --depth 1 "https://github.com/$repo.git" "$dir" || { echo "CLONE FAILED $repo"; exit 1; }
  fi
fi
h=$(git -C "$dir" rev-parse HEAD)
d=$(git -C "$dir" log -1 --format=%cI)
lic=$(cd "$dir" && ls | grep -i -E '^(licen[sc]e|copying|unlicense)' | tr '\n' ' ')
sz=$(du -sm "$dir" | cut -f1)
grep -q "^$repo	" "$LIST" 2>/dev/null || printf '%s\t%s\t%s\t%s\t%s\n' "$repo" "$h" "$d" "${lic:-none}" "$*" >> "$LIST"
echo "$repo  $h  $d  licfiles=[${lic:-none}]  ${sz} MB"
