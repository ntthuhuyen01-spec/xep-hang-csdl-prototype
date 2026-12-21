# Hiển thị bằng chứng Bộ, ngành trong phiếu thẩm định/kiểm tra (Qzi) + popup xem trước (PDF).
# Chạy 1 lần từ gốc repo: python3 _handoff/scripts/bc_preview/patch.py  (chạy lại sẽ lỗi assert)
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','..','..','index.html')
s=open(P,encoding='utf-8').read()
def rep(old,new):
    global s
    assert s.count(old)==1,(s.count(old),old[:80])
    s=s.replace(old,new)

# 1) Component danh sách bằng chứng (module scope, cạnh xhFC)
rep('function xhFC({ds,set,lbl,ro}){',
r'''function xhBcMeta(tc,b,mtt){let h=document.querySelector(`h1.xh-ttl`),dt=h?[...h.childNodes].filter(x=>x.nodeType===3).map(x=>x.textContent).join(``).trim():``,dv=[...document.querySelectorAll(`.xh-info>span`)].map(x=>x.textContent.trim()).find(x=>x&&!/^[A-Z0-9_-]+$/.test(x)&&x!==dt);return{ma:tc.ma,tieuChi:`${tc.ma} — ${tc.ten}`,doiTuong:dt,donVi:mtt?dt:(dv||dt),loai:(typeof xh5645<`u`&&xh5645[b.loai])||b.loai||``}}function xhBcIc(n){let x=(window.xhBcExt?window.xhBcExt(n):``);return x===`pdf`?`is-pdf`:x===`xlsx`||x===`xls`||x===`csv`?`is-xls`:x===`docx`||x===`doc`?`is-doc`:x===`png`||x===`jpg`||x===`jpeg`?`is-img`:`is-oth`}function xhBcList({ds,tc,mtt,none}){if(!ds.length)return none?(0,Z.jsx)(`div`,{className:`xh-bcl is-empty`,children:`Bộ, ngành chưa đính kèm bằng chứng`}):null;return (0,Z.jsxs)(`div`,{className:`xh-bcl`,children:[(0,Z.jsxs)(`div`,{className:`xh-bcl-h`,children:[(0,Z.jsx)(qw,{size:12}),`Bằng chứng Bộ, ngành (${ds.length})`]}),...ds.map(b=>(0,Z.jsxs)(`button`,{type:`button`,className:`xh-bcl-f ${b.kieu===`duong-dan`?`is-lnk`:xhBcIc(b.ten)}`,title:`Xem trước: ${b.ten}`,"aria-label":`Xem trước bằng chứng ${b.ten}`,onClick:ev=>{ev.stopPropagation();window.xhBcPv&&window.xhBcPv(b,xhBcMeta(tc,b,mtt))},children:[(0,Z.jsx)(`span`,{className:`xh-bcl-x`,children:b.kieu===`duong-dan`?`URL`:b.kieu===`x-or`?`X-OR`:((window.xhBcExt?window.xhBcExt(b.ten):``)||`tệp`).toUpperCase()}),(0,Z.jsx)(`span`,{className:`xh-bcl-n`,children:b.ten})]},b.id))]})}function xhFC({ds,set,lbl,ro}){''')

# 2) Cột Tiêu chí/Chỉ số của phiếu thẩm định/kiểm tra/sơ bộ: liệt kê bằng chứng đã gửi (theo phiên bản đã gửi TW)
rep('!n.mien&&e.dangYeuCau?.includes(n.tc.id)&&(0,Z.jsx)(vC,{color:`orange`,children:`Yêu cầu bổ sung`})]})]})}],t0=t',
    '!n.mien&&e.dangYeuCau?.includes(n.tc.id)&&(0,Z.jsx)(vC,{color:`orange`,children:`Yêu cầu bổ sung`})]}),!n.mien&&e.pb&&(0,Z.jsx)(xhBcList,{ds:(e.pb.bangChung??[]).filter(b=>b.tieuChiId===n.tc.id),tc:n.tc,mtt:e.phieu.loaiDanhGia===RP.MTT,none:e.phieu.loaiDanhGia===RP.MTT||n.tc.phanLoai!==`c12`})]})}],t0=t')

# 3) Màn tự chấm (popup bằng chứng): tên tệp bấm được để xem trước; giữ tệp thật trong IndexedDB
rep('t.kieu===`duong-dan`&&(0,Z.jsx)(vC,{children:`Đường dẫn`}),t.ten]',
    't.kieu===`duong-dan`&&(0,Z.jsx)(vC,{children:`Đường dẫn`}),(0,Z.jsx)(`a`,{className:`xh-bcl-a`,title:`Xem trước`,onClick:()=>window.xhBcPv&&window.xhBcPv(t,xhBcMeta(Ce,t,z.loaiDanhGia===RP.MTT)),children:t.ten})]')
rep('beforeUpload:e=>{let t=U3(e,HP,20);return t?s.error(t):F(e.name),!1}',
    'beforeUpload:e=>{let t=U3(e,HP,20);return t?s.error(t):(window.xhBcFile&&xhBcFile.pend(e),F(e.name)),!1}')
rep('a={...e,id:`BC-${Date.now()}`,tieuChiId:Ce.id,nguoiTai:i,luc:n};',
    'a={...e,id:`BC-${Date.now()}`,tieuChiId:Ce.id,nguoiTai:i,luc:n};a.kieu===`tep`?window.xhBcFile&&await xhBcFile.save(a.id):window.xhBcFile&&xhBcFile.pend(null);')

# 4) CSS
css=open(os.path.join(D,'pv.css'),encoding='utf-8').read().strip()
rep('</style></head>\n  <body>', css+'</style></head>\n  <body>')

# 5) Script popup (trước </body>)
js=open(os.path.join(D,'pv.js'),encoding='utf-8').read().strip()
k=s.rfind('</body>')
s=s[:k]+js+'\n'+s[k:]
open(P,'w',encoding='utf-8').write(s)
print('ok')
