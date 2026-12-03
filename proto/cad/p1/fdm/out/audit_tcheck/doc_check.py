"""T-check: scripted checks of BUILD_PROTO.md (links, zip, files named in steps, buy lines, step numbers, quantities)."""
import re, json, os, zipfile, collections
R='/home/user/PanHalo'
t=open(R+'/BUILD_PROTO.md').read()
lines=t.split('\n')
# 1 links
links=re.findall(r'\]\(([^)]+)\)',t)
bad=[l for l in links if not l.startswith('http') and not os.path.exists(os.path.join(R,l))]
print('links',len(links),'local',sum(not l.startswith('http') for l in links),'missing',bad)
# 2 zip vs table
d=json.load(open(R+'/build_proto/print_table.json'))
tab=sorted(os.path.basename(p['file']) for p in d['parts'])
z=sorted(os.path.basename(n) for n in zipfile.ZipFile(R+'/build_proto/P1_proto_stl.zip').namelist() if not n.endswith('/'))
print('zip==table',z==tab,len(z),len(tab), set(z)^set(tab))
stl=sorted(os.listdir(R+'/build_proto/stl')); print('stl dir==table',stl==tab)
# zip bytes equal to files
zf=zipfile.ZipFile(R+'/build_proto/P1_proto_stl.zip'); import hashlib
diff=[n for n in zf.namelist() if not n.endswith('/') and hashlib.md5(zf.read(n)).hexdigest()!=hashlib.md5(open(R+'/build_proto/stl/'+os.path.basename(n),'rb').read()).hexdigest()]
print('zip content differs from stl/:',diff)
# table rows in md vs json
mdrows=re.findall(r'^\| (\d\d[a-c]?) \| ([^|]+)\| (\d+) \| \[([^\]]+)\]',t,re.M)
print('md print rows',len(mdrows))
for no,name,q,f in mdrows:
    p=[p for p in d['parts'] if os.path.basename(p['file'])==f]
    if not p: print('row not in json',f); continue
    p=p[0]
    if int(q)!=p['qty'] or p['number']!=no: print('qty/number mismatch',no,q,p['qty'],p['number'])
    print(f"{no:4} md_supp? json supports_n={p['supports_n']} supports={p['supports']} min={p['minutes']} g={p['filament_g']} settings={p['settings']}")
# 3 steps
sec3=t.split('## 3. Assembly')[1].split('## 4.')[0]
steps=re.findall(r'^(\d+)\. (.*)$',sec3,re.M)
nums=[int(n) for n,_ in steps]
print('steps',nums[0],'..',nums[-1],'count',len(nums),'run through',nums==list(range(1,len(nums)+1)))
nos=[n for n,_,_,_ in mdrows]
named=set()
for n,s in steps:
    for m in re.findall(r'files? (\d\d[a-c]?)(?:(?:, | and | or |, or )(\d\d[a-c]?))*',s): pass
    for m in re.findall(r'\b(\d\d[a-c]?)\b',' '.join(re.findall(r'\(files? [^)]*\)|files? \d\d[a-c]?(?:,? (?:and|or)? ?\d\d[a-c]?)*',s))): named.add(m)
print('files named in steps (whole sec3 regex):',sorted(named))
allfile=set(re.findall(r'\b(\d\d[a-c]?)\b',' '.join(re.findall(r'files? [0-9a-c ,andor()]+',sec3))))
print('print rows never named in sec 3:',[n for n in nos if n not in allfile])
print('names in sec3 not in table:',sorted(x for x in allfile if x not in nos))
# buy lines
buy=re.findall(r'^\| (\d+[a-k]?|-) \| ([^|]+)\|',t.split('## 2.')[0],re.M)
buyids=[b for b,_ in buy if b!='-' and b!='#']
refs=re.findall(r'#(\d+[a-z]?)',sec3)
print('buy ids',buyids)
print('refs in sec3',collections.Counter(refs))
print('buy lines never named in sec3:',[b for b in buyids if b not in refs])
print('refs not in buy tables:',[r for r in set(refs) if r not in buyids])
