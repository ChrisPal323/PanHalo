#!/bin/bash
# usage: ghsearch.sh code|repos "query" [limit]
# Runs a GitHub search with the gh CLI (no login needed), prints the hits and appends them to the search log.
kind="$1"; q="$2"; lim="${3:-100}"
LOG=/home/user/panhalo/proto/research/R10_search_log.txt
ts=$(date -u +%Y-%m-%dT%H:%M:%SZ)
if [ "$kind" = code ]; then
  out=$(gh search code "$q" --limit "$lim" --json repository,path 2>&1 | python3 -I -c '
import sys,json
raw=sys.stdin.read()
try:
    d=json.loads(raw)
except Exception:
    print("ERROR: "+raw[:300].replace("\n"," ")); sys.exit()
for r in d:
    print("  "+r["repository"]["nameWithOwner"]+" | "+r["path"])
print("  hits: %d" % len(d))
')
else
  out=$(gh search repos "$q" --limit "$lim" --json fullName,description,updatedAt,license,stargazersCount 2>&1 | python3 -I -c '
import sys,json
raw=sys.stdin.read()
try:
    d=json.loads(raw)
except Exception:
    print("ERROR: "+raw[:300].replace("\n"," ")); sys.exit()
for r in d:
    print("  "+r["fullName"]+" | licence="+str((r.get("license") or {}).get("key"))+" | stars="+str(r["stargazersCount"])+" | updated="+r["updatedAt"][:10]+" | "+(r.get("description") or "")[:120].replace("\n"," "))
print("  hits: %d" % len(d))
')
fi
{ echo "[$ts] gh search $kind \"$q\" (limit $lim)"; echo "$out"; echo; } >> "$LOG"
echo "=== $kind: $q"; echo "$out"
