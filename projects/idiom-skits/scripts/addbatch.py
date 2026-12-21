import sys,re,unicodedata
master='/mnt/user-data/outputs/Idiom_Skits_Master_0001-1000.md'
batch=sys.argv[1]; title=sys.argv[2]
def key(t):
    t=unicodedata.normalize('NFKC',t).lower()
    t=re.sub(r'\(.*?\)','',t); t=re.sub(r'[^\w]+',' ',t).strip()
    return t
m=open(master,encoding='utf-8').read()
b=open(batch,encoding='utf-8').read().strip()
rows=lambda s:[l for l in s.splitlines() if re.match(r'^\d{4} \|',l)]
old=rows(m); new=rows(b)
last=int(old[-1][:4]); ids=[int(l[:4]) for l in new]
assert ids==list(range(last+1,last+1+len(new))), f"ID gap: last {last}, got {ids[:3]}..{ids[-1:]}"
seen={key(l.split(' | ')[2]):l[:4] for l in old}
bad=[]
for l in new:
    p=l.split(' | '); assert len(p)==7, f"bad field count {l[:4]} ({len(p)})"
    k=key(p[2])
    if k in seen: bad.append((l[:4],p[2],seen[k]))
    seen[k]=l[:4]
if bad: print("DUPES",bad); sys.exit(1)
open(master,'a',encoding='utf-8').write(f"\n\n## {title}\n\n"+b+"\n")
print("ok",len(old)+len(new))
