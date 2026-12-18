P='/home/user/xep-hang-csdl-prototype/index.html'
s=open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    k=s.count(o); assert k==c,(k,o[:90]); s=s.replace(o,n)
# list: only one DV report per unit/kỳ
rep("let mine=me.laBo?kq.filter(x=>x.nguon===`DV`&&x.coQuan===me.cq):kq;",
    "let mine=kq.filter(x=>x.nguon===`DV`&&x.loaiBC!==`SKKN`&&(!me.laBo||x.coQuan===me.cq));")
# nguồn column -> nguồn dữ liệu đã gắn
rep("{title:`Nguồn`,key:`ng`,render:(e,t)=>DL_H(vC,{color:t.nguon===`DV`?`blue`:`purple`},t.nguon===`DV`?`Đơn vị kê khai`:t.nguon===`STR`?`STR-01`:t.nguon===`CMP`?`CMP-05`:t.nguon===`DPS`?`DPS-08`:`INS-14`)},",
    "{title:`Dữ liệu trong báo cáo`,key:`ng`,render:(e,t)=>dlSrcTags(t,kq)},")
# remove nguồn filter
rep("me.laBo?null:dlFSel(fNg,setFNg,240,Object.entries(DL_NGUON).map(([v,l])=>({value:v,label:l})),`Tất cả nguồn`),","")
# detail view gets kq
rep("r.tieuChi?dlTcView(r):","r.tieuChi?dlTcView(r,kq):")
rep("function dlTcView(r){let tc=r.tieuChi||[],dat=tc.filter(t=>t.tt===`Đạt`).length,tt=r.tonTai||[];\nreturn DL_H(`div`,null,",
    "function dlTcView(r,kq){let tc=r.tieuChi||[],dat=tc.filter(t=>t.tt===`Đạt`).length,tt=r.tonTai||[],src=dlSrcOf(r,kq||[]);\nreturn DL_H(`div`,null,")
rep("xhmBox(null,xhmTitle(`Tồn tại, vướng mắc, kiến nghị`,`BR-10.4.1c · ${tt.length} nội dung`)",
    "src.length?xhmBox(null,xhmTitle(`Kết quả từ nghiệp vụ nguồn đã gắn vào báo cáo`,`Hệ thống tự lấy theo cơ quan và kỳ; địa phương không nhập lại (BR-10.4.1a, BR-10.4.1b)`),xhmTable([{title:`Nguồn`,key:`n`,width:130,render:(e,t)=>DL_H(vC,{color:`purple`},dlSrcLbl(t.nguon))},{title:`Nội dung`,key:`nd`,render:(e,t)=>t.nd},{title:`Chỉ tiêu`,key:`c`,width:120,render:(e,t)=>t.chiTieu},{title:`Kết quả`,key:`k`,width:150,render:(e,t)=>t.ketQua},{title:`Đánh giá`,key:`d`,width:100,render:(e,t)=>DL_H(vC,{color:t.danhGia===`Đạt`?`green`:`red`},t.danhGia)},{title:`Ngày nhận`,key:`g`,width:110,render:(e,t)=>dlDt(t.ngay)}],src.map((x,i)=>({key:i,...x})))):null,\nxhmBox(null,xhmTitle(`Tồn tại, vướng mắc, kiến nghị`,`BR-10.4.1c · ${tt.length} nội dung`)")
# helpers
rep("function dlTcLv(ma){",
 "function dlSrcLbl(n){return n===`STR`?`STR-01`:n===`CMP`?`CMP-05`:n===`DPS`?`DPS-08`:n===`INS`?`INS-14`:n}\nfunction dlSrcOf(r,kq){return kq.filter(x=>x.nguon!==`DV`&&x.nguon!==`DPS`&&x.coQuan===r.coQuan&&x.kyId===r.kyId).flatMap(x=>(x.chiTieu||[]).map(c=>({...c,nguon:x.nguon,ngay:x.ngayGui})))}\nfunction dlSrcTags(r,kq){let ns=[...new Set(kq.filter(x=>x.nguon!==`DV`&&x.nguon!==`DPS`&&x.coQuan===r.coQuan&&x.kyId===r.kyId).map(x=>x.nguon))];if(r.tieuChi&&!ns.includes(`CMP`)&&r.tieuChi.some(t=>t.nguon===`CMP`&&t.tt))ns.unshift(`CMP`);if(r.tieuChi&&!ns.includes(`INS`)&&r.tieuChi.some(t=>t.ins))ns.push(`INS`);return DL_H(cx,{gap:4,wrap:!0},DL_H(vC,{color:`blue`},`Kê khai`),ns.map(n=>DL_H(vC,{key:n,color:`purple`},dlSrcLbl(n))))}\nfunction dlTcLv(ma){")
# form: remove SKKN option
rep("dlField(`Loại kết quả`,1,dlSel(ed,setEd,`loaiBC`,[`PL6T`,`PL1N`,`SKKN`].map(v=>({value:v,label:DL_LOAIBC[v]})))),\ndlField(`Tóm tắt kết quả`,1,dlTa(ed,setEd,`tomTat`,`Tình hình triển khai trong kỳ`,2),1),",
    "dlField(`Loại báo cáo`,1,dlSel(ed,setEd,`loaiBC`,[`PL6T`,`PL1N`].map(v=>({value:v,label:DL_LOAIBC[v]})))),\ndlField(`Tóm tắt kết quả`,1,dlTa(ed,setEd,`tomTat`,`Tình hình triển khai trong kỳ`,2),1),")
open(P,'w',encoding='utf-8').write(s); print('ok')
