"""T-fix: after generation, check BUILD_PROTO.md: steps run through, every print file and buy line named in section 3, step-number refs."""
import json, re, sys
md = open(sys.argv[1]).read()
s3 = md.split("## 3. Assembly")[1].split("## 4.")[0]
nums = [int(m) for m in re.findall(r"^(\d+)\. ", s3, re.M)]
print("steps", nums[0], "to", nums[-1], "gapless:", nums == list(range(1, len(nums) + 1)))
rows = json.load(open(sys.argv[2]))
rows = rows if isinstance(rows, list) else rows.get("parts", rows.get("rows"))
ids = [r["number"] for r in rows]
named = set(re.findall(r"files? ([0-9]{2}[a-c]?)", s3)) | set(re.findall(r"(?:files|,|and) ([0-9]{2}[a-c]?)\b", s3))
print("print rows not named in section 3:", [i for i in ids if i not in named and i not in s3])
buys = re.findall(r"^\| ([0-9]+[a-k]?) \|", md.split("## 2.")[0], re.M)
print("buy lines not named in section 3:", [b for b in buys if "#" + b not in s3])
for m in re.finditer(r"steps? (\d+)(?: and (\d+))?", md):
    for n in filter(None, m.groups()):
        line = re.search(r"^%s\. (.{0,60})" % n, s3, re.M)
        print("ref", m.group(0), "->", line.group(1) if line else "MISSING")
