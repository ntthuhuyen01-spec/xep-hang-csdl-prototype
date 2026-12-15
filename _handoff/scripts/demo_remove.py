"""Gỡ dữ liệu demo (Bộ Tài chính, mỗi bước 1 kỳ) khỏi index.html.
Chạy từ gốc repo:  python3 _handoff/scripts/demo_remove.py
- Xoá khối <script id="xh-demo-seed"> (dữ liệu demo nạp kèm dữ liệu mẫu).
- Chèn khối <script id="xh-demo-cleanup">: khi người dùng mở lại trang, tự gỡ mọi bản ghi demo
  đã lưu trong localStorage (bản ghi có "_demo" hoặc mã chứa "DEMO"), kể cả bản ghi phát sinh khi bấm thử trong buổi demo.
"""
import re, sys, os
p=os.path.join(os.path.dirname(__file__),'..','..','index.html')
s=open(p,encoding='utf-8').read()
n=len(re.findall(r'<script id="xh-demo-seed">.*?</script>\n?',s,flags=re.S))
assert n==1, f'không thấy khối demo (n={n})'
CLEAN=r'''<script id="xh-demo-cleanup">(function(){try{if(localStorage.getItem('xhDemo_v')==null)return;var P='poc:xhcsdl:data:',ks=[];for(var i=0;i<localStorage.length;i++)ks.push(localStorage.key(i));ks.forEach(function(k){if(!(k.indexOf(P)===0||/^xhMtt/.test(k)))return;var raw=localStorage.getItem(k);if(!raw||(raw.indexOf('DEMO')<0&&raw.indexOf('_demo')<0&&raw.toLowerCase().indexOf('demo-')<0))return;var v;try{v=JSON.parse(raw)}catch(e){return}var bad=function(e){var t=JSON.stringify(e);return /DEMO|"_demo"|demo-(xh|mtt|\d)|de\d{4}"/i.test(t)};if(Array.isArray(v))v=v.filter(function(e){return !bad(e)});else if(v&&typeof v==='object')Object.keys(v).forEach(function(q){if(/DEMO/i.test(q)||bad(v[q]))delete v[q]});localStorage.setItem(k,JSON.stringify(v))});localStorage.removeItem('xhDemo_v')}catch(e){}})();</script>
'''
s=re.sub(r'<script id="xh-demo-seed">.*?</script>\n?',lambda m:CLEAN,s,flags=re.S)
open(p,'w',encoding='utf-8').write(s)
print('Đã gỡ dữ liệu demo. Kiểm thử err.py rồi commit + push.')
