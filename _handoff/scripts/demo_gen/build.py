import json,sys,re
exec(open('/tmp/w/gen.py').read())
exec(open('/tmp/w/steps.py').read())
src='/home/user/xep-hang-csdl-prototype/index.html'
s=open(src,encoding='utf-8').read()
# 1) gỡ khối demo cũ nếu có
s=re.sub(r'<script id="xh-demo-seed">.*?</script>\n?','',s,flags=re.S)
data=json.dumps(OUT,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
lsx=json.dumps(LSX,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
js=open('/tmp/w/demo.js',encoding='utf-8').read().replace('__STAMP__',STAMP).replace('__DATA__',data).replace('__LSX__',lsx)
block='<script id="xh-demo-seed">'+js+'</script>\n'
anchor='<script type="module" crossorigin>'
assert s.count(anchor)==1
s=s.replace(anchor,block+anchor)
old='d(t,typeof window<`u`&&window.xhB26?window.xhB26(t,n):n)'
new='d(t,(e=>typeof window<`u`&&window.xhDemo?window.xhDemo(t,e):e)(typeof window<`u`&&window.xhB26?window.xhB26(t,n):n))'
if old in s: s=s.replace(old,new)
assert s.count(new)==1
o2='for(let p of o.phieu){if(p.loaiDanhGia!==RP.MTT)continue;let c=o.nguCanh(p);'
n2='for(let p of o.phieu){if(p.loaiDanhGia!==RP.MTT)continue;if(window.xhDemoSkip&&window.xhDemoSkip(p))continue;let c=o.nguCanh(p);'
if o2 in s: s=s.replace(o2,n2)
assert s.count(n2)==1
open(src,'w',encoding='utf-8').write(s)
print({k:len(v) for k,v in OUT.items()}, len(block))
