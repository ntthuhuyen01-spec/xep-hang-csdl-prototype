import re,json
L=open('/tmp/d5645/t.txt',encoding='utf-8').read().split('\n')
out={};cur=None
for i,l in enumerate(L):
  m=re.match(r'^[a-zđ]\) Chỉ số (\d+)',l.strip())
  if m: cur=int(m.group(1))
  if l.startswith('Điểm || Tiêu chí') and cur and cur not in out:
    rows={}
    for r in L[i+1:i+8]:
      p=r.split(' || ')
      if len(p)==3 and p[0].strip().isdigit(): rows[int(p[0])]=p[2].strip()
    out[cur]=rows
json.dump(out,open('/tmp/d5645/bc.json','w'),ensure_ascii=False,indent=0)
print(sorted(out), [len(v) for v in out.values()])
for k in out: print(k, out[k].get(0)[:60])
