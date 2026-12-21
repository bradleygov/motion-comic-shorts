#!/usr/bin/env python3
"""master_to_json.py master.md episodes.json
Turns a pipe-format master list ("NNNN | Region | Term | Hook (F1 VO): "..." | Literal vs. Real: "..." |
Beat Sheet (0-45s): "..." | Dry Punchline: "...") into the studio page's episodes.json (one record per line)."""
import re, json, sys
src, dst = sys.argv[1:3]
rows = [l for l in open(src, encoding='utf-8') if re.match(r'^\d{4} \|', l)]
g = lambda s: re.sub(r'^[^:]+:\s*"?', '', s).rstrip('"')
out = []
for l in rows:
    f = [x.strip() for x in l.rstrip('\n').split(' | ')]
    out.append({"id": f[0], "region": f[1], "term": f[2], "hook": g(f[3]), "lit": g(f[4]), "beats": g(f[5]), "punch": g(f[6])})
open(dst, 'w', encoding='utf-8').write('[\n' + ',\n'.join(json.dumps(o, ensure_ascii=False) for o in out) + '\n]')
print(len(out), 'episodes ->', dst)
