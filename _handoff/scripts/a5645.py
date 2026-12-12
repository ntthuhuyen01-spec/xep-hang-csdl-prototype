import re,json
P=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','..','index.html')
s=open(P,encoding='utf-8').read()
bc={int(k):{int(a):b for a,b in v.items()} for k,v in json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','bangchung_5645.json'))).items()}
def esc(t): return t.replace('\\','\\\\').replace('`','\\`').replace('${','\\${')
# 1 catalog
a='[`LOAI_BANG_CHUNG`,`VAN_BAN_GIAI_TRINH`,`Văn bản giải trình`]'
assert s.count(a)==1
tup=''.join(f',[`LOAI_BANG_CHUNG`,`MTT_CS{c:02d}_M{m}`,`CS{c:02d} · Mức {m}: {esc(bc[c][m])}`]' for c in range(1,17) for m in range(1,6))
s=s.replace(a,a+tup)
# 2 xhTcDoc nguong
for c in range(1,17):
  k=f'"CS{c:02d}": {{"ten"'; i=s.find(k); assert i>0 and s.count(k)==1
  j=s.find('"nguonMinhChung"',i); seg=s[i:j]
  def rep(m):
    d=int(m.group(1)); return f'"diem": {d}, "bangChung": '+(f'"MTT_CS{c:02d}_M{d}"' if d>0 else 'null')
  seg2,n=re.subn(r'"diem": (\d+), "bangChung": (?:"[A-Z_0-9]+"|null)',rep,seg); assert n==6,(c,n)
  s=s[:i]+seg2+s[j:]
# 3 global map
a='var xhTcDoc;'; assert s.count(a)==1
mp={f'MTT_CS{c:02d}_M{m}':bc[c][m] for c in range(1,17) for m in range(1,6)}
s=s.replace(a,a+'var xh5645='+json.dumps(mp,ensure_ascii=False).replace('</','<\\/')+';')
# 4 oLi BC map + UI
a='VAN_BAN_GIAI_TRINH:`Văn bản giải trình`},f2=v=>'; assert s.count(a)==1
s=s.replace(a,'VAN_BAN_GIAI_TRINH:`Văn bản giải trình`,...xh5645},f2=v=>')
a="children:DP(tc,g)},k))})"; assert s.count(a)==1
s=s.replace(a,"children:[J(`div`,{children:DP(tc,g)}),g.bangChung&&J(`div`,{className:`xh-tc-lvbc`,children:[J(qw,{size:12}),` `,BC[g.bangChung]??g.bangChung]})]},k))})")
a="J(`span`,{children:req?BC[req]??req:reqs.map(x=>BC[x]??x).join(`; `)})"; assert s.count(a)==1
s=s.replace(a,"J(`span`,{className:req?`xh-tc-bcreq`:``,children:req?BC[req]??req:t?`Theo mức tự đánh giá đã chọn (bằng chứng của từng mức ghi dưới mỗi mức ở trên)`:reqs.map(x=>BC[x]??x).join(`; `)})")
a='</style></head>\n  <body>'; assert s.count(a)==1
css='.xh-tc-lvbc{font-size:12px;color:#64748b;margin-top:2px;display:flex;gap:4px;align-items:flex-start}.xh-tc-lvbc svg{flex:none;margin-top:3px}.xh-tc-lv li.is-sel .xh-tc-lvbc{color:#1d4ed8}.xh-tc-bcreq{font-weight:500;color:#0f172a}'
s=s.replace(a,css+a)
open(P,'w',encoding='utf-8').write(s);print('ok')
