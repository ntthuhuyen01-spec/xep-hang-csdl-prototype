import sys
P='/home/user/xep-hang-csdl-prototype/index.html'
s=open(P,encoding='utf-8').read()
def rep(old,new,cnt=1):
    global s
    c=s.count(old)
    assert c==cnt,(c,old[:80])
    s=s.replace(old,new)

# 0. bump storage keys
rep('dlKetQuaTrienKhai_v1','dlKetQuaTrienKhai_v2',2)
rep('dlTongHopKy_v1','dlTongHopKy_v2',2)

# 1. constants + helpers before dlKqSeed
HELP=open('/tmp/p104/helpers.js',encoding='utf-8').read()
rep('function dlKqSeed(){', HELP+'\nfunction dlKqSeed(){')

# 2. seed: dvRep adds tieuChi + tonTai
rep("chiTieu:ct,tep:[`BaoCao_${cq.replace(/\\s/g,``)}_${ky}.pdf`],canCu:`Công văn 5591/BCA-TTDLQG`,",
    "chiTieu:ct,tieuChi:dlTcFill(cq,ky,dat,1),tonTai:dlTtSeed(dlTcFill(cq,ky,dat,1)),tep:[`BaoCao_${cq.replace(/\\s/g,``)}_${ky}.pdf`],canCu:`Mẫu DL01 (điều chỉnh) – CV 5591/BCA-TTDLQG`,")
# nh() records 2027
rep("[`Rà soát, làm sạch dữ liệu theo kế hoạch`,`≥ 90% bản ghi`,`93%`,`Đạt`]]),tep:[],canCu:`Công văn 5591/BCA-TTDLQG`,",
    "[`Rà soát, làm sạch dữ liệu theo kế hoạch`,`≥ 90% bản ghi`,`93%`,`Đạt`]]),tieuChi:dlTcFill(cq,`KBC-2027-6T`,2,tt===`NHAP`?0:1),tonTai:tt===`NHAP`?[]:dlTtSeed(dlTcFill(cq,`KBC-2027-6T`,2,1)),tep:[],canCu:`Mẫu DL01 (điều chỉnh) – CV 5591/BCA-TTDLQG`,")

# 3. detail view
rep("xhmBox(null,xhmTitle(`Kết quả theo chỉ tiêu`,`Đạt ${dat}/${r.chiTieu.length} chỉ tiêu`)",
    "r.tieuChi?dlTcView(r):xhmBox(null,xhmTitle(`Kết quả theo chỉ tiêu`,`Đạt ${dat}/${r.chiTieu.length} chỉ tiêu`)")

# 4. new kê khai default
rep("chiTieu:dlCT([[``,``,``,`Đạt`]]),tep:[],canCu:`Công văn 5591/BCA-TTDLQG`}),`go`",
    "chiTieu:[],tieuChi:dlTcFill(me.cq,(ky.find(x=>x.trangThai===`DANG_MO`)||ky[0]).id,2,0),tonTai:[],tep:[],canCu:`Mẫu DL01 (điều chỉnh) – CV 5591/BCA-TTDLQG`}),`go`")

# 5. form
rep("function dlKqForm(ed,setEd,ky,onOk){let ct=ed.chiTieu||[],setCt=v=>setEd({...ed,chiTieu:v});return dlModal(",
    "function dlKqForm(ed,setEd,ky,onOk){if(ed.tieuChi)return dlKqForm2(ed,setEd,ky,onOk);let ct=ed.chiTieu||[],setCt=v=>setEd({...ed,chiTieu:v});return dlModal(")

# 6. calc
rep("function dlCalcTh(kq,kyId){return DL_CQ.map(c=>{let xs=kq.filter(x=>x.kyId===kyId&&x.coQuan===c&&x.trangThai===`DA_TIEP_NHAN`),all=xs.flatMap(x=>x.chiTieu),",
    "function dlCalcTh(kq,kyId){return DL_CQ.map(c=>{let xs=kq.filter(x=>x.kyId===kyId&&x.coQuan===c&&x.trangThai===`DA_TIEP_NHAN`),tcs=xs.flatMap(x=>x.tieuChi||[]).filter(t=>t.tt),lv=DL_LV5.map((_,j)=>dlPct(tcs.filter(t=>dlTcLv(t.ma)===j))),all=tcs.length?tcs.map(t=>({danhGia:t.tt})):xs.flatMap(x=>x.chiTieu),")
rep("return{coQuan:c,soKQ:kq.filter(x=>x.kyId===kyId&&x.coQuan===c&&x.trangThai!==`NHAP`&&x.trangThai!==`CHO_DUYET`).length,soTN:xs.length,tyLe:p,",
    "return{coQuan:c,lv,soKQ:kq.filter(x=>x.kyId===kyId&&x.coQuan===c&&x.trangThai!==`NHAP`&&x.trangThai!==`CHO_DUYET`).length,soTN:xs.length,tyLe:p,")

# 7. tong hop columns + tab
rep("{title:`Tỷ lệ chỉ tiêu đạt`,key:`p`,width:170,render:(e,t)=>t.tyLe==null?`—`:(0,Z.jsx)(Dnt,{percent:t.tyLe,size:`small`,strokeColor:t.tyLe>=80?`#16a34a`:t.tyLe>=50?`#d97706`:`#dc2626`})},",
    "{title:`Tỷ lệ tiêu chí đạt`,key:`p`,width:170,render:(e,t)=>t.tyLe==null?`—`:(0,Z.jsx)(Dnt,{percent:t.tyLe,size:`small`,strokeColor:t.tyLe>=80?`#16a34a`:t.tyLe>=50?`#d97706`:`#dc2626`})},...DL_LV5.map((l,j)=>({title:l,key:`lv${j}`,align:`center`,width:110,render:(e,t)=>dlPctTag(t.lv?t.lv[j]:null)})),")
rep("xhmBox(null,dlTabs([{key:`kq`,label:`Kết quả tổng hợp`,children:tabKq},",
    "xhmBox(null,dlTabs([{key:`kq`,label:`Kết quả tổng hợp`,children:tabKq},{key:`tc`,label:`Theo lĩnh vực`,children:dlThTc(kq,fKy,me)},")

# 8. CSS
CSS=open('/tmp/p104/css.css',encoding='utf-8').read()
rep('</style></head>\n  <body>', CSS+'</style></head>\n  <body>')
open(P,'w',encoding='utf-8').write(s)
print('ok')
