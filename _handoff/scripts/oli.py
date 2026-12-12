import re
p=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','..','index.html');s=open(p).read()
i=s.index('function oLi(e){'); j=s.index('function sLi(',i)
old=s[i:j]
bc=dict(re.findall(r'\[`LOAI_BANG_CHUNG`,`([A-Z_]+)`,`([^`]+)`\]',s))
bcjs='{'+','.join(f'{k}:`{v}`' for k,v in bc.items())+'}'
# keep viPham alert part from old
vp=old[old.index('t&&!!e.viPham?.length&&'):]
vp=vp[:vp.rindex(']})}')]
new=r'''function oLi(e){let t=e.phieu.loaiDanhGia===RP.MTT,J=Z.jsx,S=Z.jsxs,[mo,setMo]=(0,Y.useState)({}),[cdl,setCdl]=(0,Y.useState)({}),BC=__BC__,f2=v=>String(v).replace(`.`,`,`);return S(`div`,{className:`xh-tc-wrap`,children:[e.nhom.map((n,ni)=>{let r=e.nhomTieuChi.find(e=>e.id===n.nhomId),i=e.diem.nhom.find(e=>e.nhomId===n.nhomId),open=!!mo[n.nhomId];return S(`div`,{className:`xh-tc-grp${open?` is-open`:``}`,children:[S(`button`,{type:`button`,className:`xh-tc-gh`,onClick:()=>setMo(m=>({...m,[n.nhomId]:!m[n.nhomId]})),children:[J(open?fw:pw,{size:16,className:`xh-tc-chev`}),S(`div`,{className:`xh-tc-gt`,children:[S(`div`,{className:`xh-tc-gn`,children:[r?.ma?`${r.ma}: `:``,r?.ten??n.nhomId,n.mien&&J(vC,{color:`default`,style:{marginLeft:8},children:`N/A (ngoại lệ)`})]}),S(`div`,{className:`xh-tc-gm`,children:[t?null:`Trọng số: ${f2(n.trongSo)}% · `,`${n.dong.length} ${t?`chỉ số`:`tiêu chí`}`,n.phanBoLai&&!n.mien?` · Trọng số gốc ${n.trongSoGoc}% (đã phân bổ lại theo ngoại lệ)`:``]})]}),S(`div`,{className:`xh-tc-gs`,children:[J(`strong`,{children:f2(i?.diem??0)}),` / `,t?5:f2(n.trongSo)]})]}),open&&S(`div`,{className:`xh-tc-gb`,children:[n.mien&&J(`div`,{className:`xh-tc-note`,children:`Nhóm miễn áp dụng theo ngoại lệ đã duyệt; trọng số ${n.trongSoGoc}% phân bổ cho các nhóm còn lại.`}),n.dong.map(d=>{let tc=d.tc,vp=e.viPham?.some(x=>x.tieuChiId===tc.id),bn=e.phieu.bangChung.filter(x=>x.tieuChiId===tc.id).length,req=d.mien?null:NP(e.phieu,tc),cd=!!cdl[tc.id],dm=d.mien?null:EP(e.phieu.loaiDanhGia,tc,AP(e.phieu,tc)),ys=!d.mien&&e.phieu.trangThai===`phieu-tu-cham-supplement-requested`&&e.phieu.yeuCau?.tieuChi.includes(tc.id),ng=(tc.nguong||[]).map(g=>`${DP(tc,g)}: ${g.diem}`),reqs=t?[...new Set((tc.nguong||[]).filter(g=>g.bangChung).map(g=>g.bangChung))]:[];return S(`div`,{className:`xh-tc-card${vp?` is-vp`:``}`,children:[S(`div`,{className:`xh-tc-l`,children:[S(`div`,{className:`xh-tc-t`,children:[J(`span`,{className:`xh-tc-ma`,children:tc.ma}),J(`span`,{children:tc.ten}),J(vC,{color:tc.phanLoai===`c12`?`blue`:`default`,children:tc.phanLoai===`c12`?`C12 chấm`:`Bộ, ngành chấm`}),t&&tc.phanLoai===`c12`&&J(vC,{color:`geekblue`,children:`Đối chiếu NDOP`}),d.mien&&J(vC,{children:`N/A — miễn theo ngoại lệ`}),ys&&J(vC,{color:`orange`,children:`Yêu cầu bổ sung`})]}),tc.noiDung&&S(`div`,{className:`xh-tc-row`,children:[J(`span`,{className:`xh-tc-k`,children:`Cách đo lường`}),J(`span`,{children:tc.noiDung})]}),ng.length>0&&S(`div`,{className:`xh-tc-row`,children:[J(`span`,{className:`xh-tc-k`,children:t?`Mức đánh giá`:`Ngưỡng điểm`}),t?J(`ul`,{className:`xh-tc-lv`,children:(tc.nguong||[]).slice().sort((a,b)=>a.diem-b.diem).map((g,k)=>J(`li`,{className:AP(e.phieu,tc)!==null&&EP(e.phieu.loaiDanhGia,tc,AP(e.phieu,tc))===g.diem?`is-sel`:``,children:DP(tc,g)},k))}):J(`span`,{className:`xh-tc-ng`,children:ng.join(`  |  `)})]}),!d.mien&&(req||reqs.length>0)&&S(`div`,{className:`xh-tc-row`,children:[J(`span`,{className:`xh-tc-k`,children:`Bằng chứng bắt buộc`}),J(`span`,{children:req?BC[req]??req:reqs.map(x=>BC[x]??x).join(`; `)})]})]}),S(`div`,{className:`xh-tc-r`,children:[S(`div`,{className:`xh-tc-in`,children:[S(`div`,{className:`xh-tc-val`,children:[J(`div`,{className:`xh-tc-lbl`,children:t?`Mức tự đánh giá`:`Giá trị`}),cd?J(`div`,{className:`xh-tc-cdl`,children:`Chưa đo lường được`}):J(sLi,{phieu:e.phieu,tc,mien:d.mien,chiXem:e.chiXem,onChon:e.onChon})]}),S(`div`,{className:`xh-tc-pt`,children:[J(`div`,{className:`xh-tc-lbl`,children:`Điểm`}),J(`div`,{className:`xh-tc-pv`,children:d.mien?`N/A`:cd||dm===null?`---`:f2(dm)})]})]}),!d.mien&&tc.phanLoai!==`c12`&&J(Zy,{checked:cd,disabled:e.chiXem,onChange:x=>{let v=x.target.checked;setCdl(m=>({...m,[tc.id]:v}));v&&e.onChon?.(tc.id,null)},children:`Chưa đo lường được`}),!d.mien&&S(`div`,{className:`xh-tc-ev`,children:[bn>0?S(`span`,{className:`xh-tc-ok`,children:[J(dw,{size:14}),` ${bn} bằng chứng`]}):S(`span`,{className:req?`xh-tc-miss`:`xh-tc-none`,children:[J(_w,{size:14}),req?` Thiếu bằng chứng`:` Chưa có`]}),J(hv,{size:`small`,icon:J(Yw,{size:13}),onClick:()=>e.onBangChung?.(tc.id),disabled:!e.onBangChung,children:`Cập nhật bằng chứng`})]})]})]},tc.id)})]})]},n.nhomId)}),__VP__]})}'''
new=new.replace('__BC__',bcjs).replace('__VP__',vp)
s=s[:i]+new+s[j:]
css='''.xh-tc-wrap{display:flex;flex-direction:column;gap:12px}
.xh-tc-grp{border:1px solid rgba(17,24,39,.11);border-radius:12px;overflow:hidden;background:#fff}
.xh-tc-gh{width:100%;display:flex;align-items:center;gap:12px;padding:14px 18px;background:#f8fafc;border:0;cursor:pointer;text-align:left}
.xh-tc-grp.is-open .xh-tc-gh{border-bottom:1px solid rgba(17,24,39,.08)}
.xh-tc-gh:hover{background:#f1f5f9}.xh-tc-chev{color:#64748b;flex-shrink:0}
.xh-tc-gt{flex:1;min-width:0}.xh-tc-gn{font-size:14px;font-weight:600;color:#2f2f2f}
.xh-tc-gm{font-size:12px;color:#696969;margin-top:2px}
.xh-tc-gs{font-size:15px;color:#c10800;white-space:nowrap}.xh-tc-gs strong{font-size:18px}
.xh-tc-gb{padding:14px;display:flex;flex-direction:column;gap:12px}
.xh-tc-note{font-size:12px;color:#696969}
.xh-tc-card{display:grid;grid-template-columns:minmax(0,1fr) 340px;gap:24px;border:1px solid rgba(17,24,39,.09);border-radius:10px;padding:16px 18px;background:#fff}
.xh-tc-card.is-vp{background:#fef2f2;border-color:#fecaca}
.xh-tc-t{display:flex;flex-wrap:wrap;align-items:center;gap:8px;font-size:14px;font-weight:600;color:#2f2f2f;margin-bottom:8px}
.xh-tc-t .ant-tag{margin:0;font-weight:500}.xh-tc-ma{color:#c10800}
.xh-tc-row{display:grid;grid-template-columns:150px minmax(0,1fr);gap:12px;font-size:13px;color:#2f2f2f;padding:4px 0;line-height:20px}
.xh-tc-k{color:#696969}.xh-tc-ng{color:#475569}
.xh-tc-lv{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:2px}
.xh-tc-lv li{padding:2px 8px;border-radius:6px}.xh-tc-lv li.is-sel{background:#fef2f2;color:#c10800;font-weight:500}
.xh-tc-r{display:flex;flex-direction:column;gap:10px;border-left:1px solid rgba(17,24,39,.08);padding-left:20px}
.xh-tc-in{display:flex;gap:12px;align-items:flex-start}.xh-tc-val{flex:1;min-width:0}
.xh-tc-lbl{font-size:12px;color:#696969;margin-bottom:6px}
.xh-tc-pt{width:72px;text-align:center}.xh-tc-pv{height:36px;display:flex;align-items:center;justify-content:center;border-radius:8px;background:#eff6ff;color:#1d4ed8;font-size:16px;font-weight:700}
.xh-tc-cdl{height:32px;display:flex;align-items:center;padding:0 10px;border-radius:8px;background:#f1f5f9;color:#64748b;font-size:13px}
.xh-tc-ev{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;font-size:12px}
.xh-tc-ev>span{display:inline-flex;align-items:center;gap:4px}
.xh-tc-ok{color:#067647}.xh-tc-miss{color:#b42318}.xh-tc-none{color:#64748b}
@media (max-width:1200px){.xh-tc-card{grid-template-columns:1fr}.xh-tc-r{border-left:0;padding-left:0;border-top:1px solid rgba(17,24,39,.08);padding-top:12px}}'''.replace('\n','')
a='</style></head>\n  <body>'; assert s.count(a)==1
s=s.replace(a,a.replace('</style></head>',css+'</style></head>'))
open(p,'w').write(s)
print('ok',len(bc))
