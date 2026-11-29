import json,sys,collections
d=json.load(open(sys.argv[1])); nets=collections.defaultdict(set)
for r,f in d.items():
    for p in f['pads']:
        if p[6] and p[0]: nets[p[6]].add(f"{r}.{p[0]}({f['value'][:14]})")
want=sys.argv[2:] 
for n in sorted(nets):
    if not want or any(w in n for w in want): print(n,':',' '.join(sorted(nets[n])))
