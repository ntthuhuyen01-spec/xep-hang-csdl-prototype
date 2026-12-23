"""23/12/2026: Đơn vị yêu cầu -> Lãnh đạo yêu cầu (droplist tài khoản lãnh đạo của đơn vị);
chia sẻ kết quả 2 tầng (C12 -> mọi cơ quan; lãnh đạo bộ, ngành -> đơn vị con / tài khoản cụ thể);
bộ, ngành, địa phương luôn thấy menu Kết quả phân tích.
Sửa cả index.html và pt.js. ĐÃ ÁP DỤNG, chạy lại sẽ lỗi assert."""
import os
D = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(D, "pt.js")
I = os.path.join(D, "../../../index.html")
rd = lambda p: open(p, encoding="utf-8", newline="").read()
pt, ix = rd(P), rd(I)


def both(a, b):
    """Sửa đồng thời trong pt.js và index.html."""
    global pt, ix
    assert pt.count(a) == 1, ("pt", pt.count(a), a[:120])
    assert ix.count(a) == 1, ("ix", ix.count(a), a[:120])
    pt, ix = pt.replace(a, b), ix.replace(a, b)


def only(a, b):
    """Sửa phần ngoài khối SM-10.5 của index.html."""
    global ix
    assert ix.count(a) == 1, (ix.count(a), a[:120])
    ix = ix.replace(a, b)


def khoi(dau, cuoi, moi):
    """Thay nguyên đoạn từ `dau` đến trước `cuoi`."""
    i = pt.index(dau)
    j = pt.index(cuoi, i) if cuoi else len(pt.rstrip())
    both(pt[i:j], moi)


# ---------- Danh mục: đơn vị và tài khoản lấy từ Quản trị đơn vị, Quản trị tài khoản ----------
both("function ptUseDm(){let{store,dataVersion}=YC(),[ds,setDs]=(0,Y.useState)([]);(0,Y.useEffect)(()=>{let on=!0;store.list(`ban-ghi-dung-chung`).then(r=>{on&&setDs(r.items)})",
     """/* Mã đơn vị đã lưu theo danh mục dùng chung ở bản trước -> mã trong Quản trị đơn vị */
var PT_DV_CU={BTC:`BO_TAI_CHINH`,BTC_THUE:`TCT`,BCA:`BO_CONG_AN`,BCA_C06:`C06`,BCA_C12:`TT_DLQG`,BYT:`BO_Y_TE`,BTP:`BO_TU_PHAP`,HN:`UBND_TP_HN`},PT_DV_C12=`TT_DLQG`,PT_VT_LD_BN=`c2000000-0000-4000-8000-000000000005`,PT_VT_LD_C12=`c2000000-0000-4000-8000-000000000003`;
function ptUseDm(){let{store,dataVersion}=YC(),[ds,setDs]=(0,Y.useState)([]),[tc,setTc]=(0,Y.useState)(null);(0,Y.useEffect)(()=>{let on=!0;Promise.all([store.list(`organization-units`),store.list(`users`)]).then(([u,t])=>{on&&setTc({dv:u.items,tk:t.items})}).catch(()=>{on&&Ux.error(`Không tải được danh sách đơn vị, tài khoản.`)});store.list(`ban-ghi-dung-chung`).then(r=>{on&&setDs(r.items)})""")
both("donVi=lay(`DM_DON_VI`),csdl=lay(`DM_CSDL`)", "csdl=lay(`DM_CSDL`)")
both("return{donVi,csdl:csdl.filter(dung)", """let dvAll=(tc?.dv??[]).map(d=>d.code===PT_DV_C12?{...d,name:`${d.name} (C12)`}:d),dvDung=dvAll.filter(d=>!d.deletedAt&&d.status===`active`),tk=(tc?.tk??[]).filter(u=>!u.deletedAt&&(u.status??`active`)===`active`),tenTk=u=>`${u.profile?.firstName??``} ${u.profile?.lastName??``}`.trim(),dv=ma=>dvAll.find(d=>d.code===ma)??dvAll.find(d=>d.code===PT_DV_CU[ma]),con=id=>dvDung.filter(d=>d.parentId===id).flatMap(d=>[d,...con(d.id)]);
return{san:!!tc,goc:dvDung.filter(d=>!d.parentId),con,dv,dvId:id=>dvAll.find(d=>d.id===id),tk,tenTk,tkTheo:n=>(tc?.tk??[]).find(u=>u.username===n),
/* tài khoản vai trò lãnh đạo của một đơn vị */
lanhDaoDv:d=>d?tk.filter(u=>(u.roleIds??[]).includes(PT_VT_LD_BN)&&u.organizationUnitId===d.id||d.code===PT_DV_C12&&(u.roleIds??[]).includes(PT_VT_LD_C12)):[],csdl:csdl.filter(dung)""")
both("donViDung:donVi.filter(dung),tenDv:m=>ten(donVi,m),", "tenDv:m=>dv(m)?.name??m??`—`,")
both("tenTs:m=>ten(taiSan,m)}},[ds])}", "tenTs:m=>ten(taiSan,m)}},[ds,tc])}")

# ---------- Form Ghi nhận yêu cầu ----------
khoi("/* Đơn vị trong danh mục dùng chung, nhóm theo đơn vị cấp trên */", "function ptYcForm(",
     """/* Đơn vị đang hoạt động, nhóm theo cơ quan cấp cao nhất */
function ptNhomDv(dm,bo){return dm.goc.map(g=>({label:g.name,options:[g,...dm.con(g.id)].filter(d=>d.code!==bo).map(d=>({value:d.code,label:d.name}))})).filter(g=>g.options.length)}
""")
both("lanhDao:x.lanhDao,donViYC:ptDvYc(x),ngayYC:x.ngayYC,tep:x.tep||[]", "lanhDaoTk:x.lanhDaoTk??dm.lanhDaoDv(dm.dv(ptDvYc(x))).find(u=>dm.tenTk(u)===x.lanhDao)?.username,donViYC:dm.dv(ptDvYc(x))?.code,ngayYC:x.ngayYC,tep:x.tep||[]")
both("let csdl=f.csdl.filter(m=>dm.csdl.some(c=>c.ma===m)),ts=", "let ldDs=dm.lanhDaoDv(dm.dv(f.donViYC)),ld=ldDs.find(u=>u.username===f.lanhDaoTk),csdl=f.csdl.filter(m=>dm.csdl.some(c=>c.ma===m)),ts=")
both("lanhDao:gon(`lanhDao`)?null:`Nhập lãnh đạo yêu cầu.`,donViYC:f.donViYC?null:`Chọn đơn vị của người yêu cầu.`,", "donViYC:f.donViYC?null:`Chọn đơn vị yêu cầu.`,lanhDao:ld?null:`Chọn lãnh đạo yêu cầu.`,")
both("lanhDao:gon(`lanhDao`),donViYC:f.donViYC,ngayYC:f.ngayYC", "lanhDao:dm.tenTk(ld),lanhDaoTk:ld.username,donViYC:f.donViYC,ngayYC:f.ngayYC")
khoi("ptO(`Lãnh đạo yêu cầu`,1,", "ptO(`Ngày yêu cầu`,1,",
     """ptO(`Đơn vị yêu cầu`,1,e(`donViYC`),(0,Z.jsx)(Kg,{"aria-label":`Đơn vị yêu cầu`,showSearch:!0,optionFilterProp:`label`,value:f.donViYC||void 0,placeholder:`Chọn đơn vị`,style:{width:`100%`},options:ptNhomDv(dm),labelRender:o=>o.label??dm.tenDv(o.value),onChange:v=>{let l=dm.lanhDaoDv(dm.dv(v));setF({...f,donViYC:v,lanhDaoTk:l.length===1?l[0].username:void 0})}})),
ptO(`Lãnh đạo yêu cầu`,1,e(`lanhDao`),(0,Z.jsx)(Kg,{"aria-label":`Lãnh đạo yêu cầu`,showSearch:!0,optionFilterProp:`label`,disabled:!ldDs.length,value:ld?.username,placeholder:f.donViYC?ldDs.length?`Chọn lãnh đạo`:`Đơn vị chưa có tài khoản lãnh đạo`:`Chọn đơn vị yêu cầu trước`,style:{width:`100%`},options:ldDs.map(u=>({value:u.username,label:`${dm.tenTk(u)} (${u.username})`})),onChange:v=>setF({...f,lanhDaoTk:v})})),
""")
both("[`Lãnh đạo yêu cầu`,r.lanhDao],[`Đơn vị của người yêu cầu`,ptDvYc(r)?dm.tenDv(ptDvYc(r)):`—`],", "[`Đơn vị yêu cầu`,ptDvYc(r)?dm.tenDv(ptDvYc(r)):`—`],[`Lãnh đạo yêu cầu`,r.lanhDao],")
both("{title:`Đơn vị của người yêu cầu`,key:`dv`", "{title:`Đơn vị yêu cầu`,key:`dv`")

# ---------- Kết quả: ai được xem, ai được chia sẻ ----------
both("/* ===== Màn Kết quả phân tích ===== */\n", """/* ===== Màn Kết quả phân tích ===== */
/* Lượt chia sẻ: donVi (mã đơn vị nhận, tài khoản lãnh đạo của đơn vị đó xem được) hoặc taiKhoan (tài khoản nhận); tuDv = mã đơn vị của lãnh đạo bộ, ngành chia sẻ tiếp, trống = C12 chia sẻ.
   Chỉ lãnh đạo cơ quan được C12 chia sẻ trực tiếp mới chia sẻ tiếp; người nhận ở tầng sau chỉ xem. */
function ptQuyenKq(me,dm){if(me.xem)return{c12:!0,choToi:()=>!0,xem:()=>!0,chia:()=>me.tongHop||me.lanhDao};let u=dm.tkTheo(me.role),dv=u&&dm.dvId(u.organizationUnitId),ld=!!u&&(u.roleIds??[]).includes(PT_VT_LD_BN),choToi=c=>c.taiKhoan?c.taiKhoan===me.role:ld&&!!dv&&dm.dv(c.donVi)?.id===dv.id;return{c12:!1,dv,choToi,xem:k=>k.chiaSe.some(choToi),chia:k=>k.chiaSe.some(c=>!c.tuDv&&!c.taiKhoan&&choToi(c))}}
function ptTenNhan(ds,l){return ds.length>3?`${ds.length} ${l}`:ds.join(`; `)}
""")
both("if(!me.xem)return dlDeny(`Kết quả phân tích`);\nlet ycOf=", """if(!me.xem&&!dm.san)return DL_H(s7,{title:`Kết quả phân tích`,kieu:`xem`});
let qu=ptQuyenKq(me,dm);if(!qu.c12&&!qu.dv)return dlDeny(`Kết quả phân tích`);
let ycOf=""")
both("actCs=k=>[{l:`Chia sẻ`", "actCs=k=>!qu.c12&&!qu.chia(k)?[]:[{l:`Chia sẻ`")
both("khoaCs=me.tongHop||me.lanhDao?null:", "khoaCs=!qu.c12||me.tongHop||me.lanhDao?null:")
khoi("let popup=cs?DL_H(ptChiaSe", "if(id){let r=kq.find(",
     """let chiaSe=v=>{let k=cs,tkNhan=v.taiKhoan.map(dm.tkTheo).filter(Boolean),ten=[ptTenNhan(v.donVi.map(dm.tenDv),`đơn vị`),ptTenNhan(tkNhan.map(dm.tenTk),`tài khoản`)].filter(Boolean).join(`; `),chung={hinhThuc:v.hinhThuc,ngay:ptNay(),nguoi:me.ten,canCu:v.canCu,tep:v.tep,...(qu.c12?{}:{tuDv:qu.dv.code})};
save(xhmLoad(`ptKetQua_v1`,[]).map(x=>x.id===k.id?ptLog({...x,chiaSe:[...x.chiaSe,...v.donVi.map(d=>({donVi:d,...chung})),...tkNhan.map(u=>({taiKhoan:u.username,...chung}))]},me.ten,`Chia sẻ cho ${ten}`,v.hinhThuc):x));setCs(null);Ux.success(`Đã chia sẻ ${k.id} cho ${ten}; lượt chia sẻ được lưu vết.`);
let nhan=new Set([...v.donVi.flatMap(d=>dm.lanhDaoDv(dm.dv(d)).map(u=>u.username)),...v.taiKhoan]);for(let n of nhan)ptBao(store,me,{username:n,subject:`Kết quả phân tích được chia sẻ`,body:`${me.ten} đã chia sẻ kết quả phân tích ${k.id}: ${ptGon(k.ten)}.`,link:`${DL_P5}/ket-qua-phan-tich?id=${k.id}`})};
let popup=cs?DL_H(ptChiaSe,{key:cs.id,k:cs,dm,qu,me,onHuy:()=>setCs(null),onLuu:chiaSe}):null;
""")
both("title:`Không tìm thấy kết quả ${id}.`}));let y=ycOf(r),pham=[...new Set([`BCA_C12`,...r.chiaSe.map(c=>c.donVi)])].map(dm.tenDv).join(`; `);",
     """title:`Không tìm thấy kết quả ${id}.`}));if(!qu.xem(r))return DL_H(s7,{title:`Kết quả phân tích`,kieu:`xem`,onBack:()=>setSp({})},DL_H(zf,{type:`warning`,showIcon:!0,title:`Kết quả ${id} không được chia sẻ cho tài khoản của bạn.`}));
let y=ycOf(r),tenNhan=c=>{let u=c.taiKhoan&&dm.tkTheo(c.taiKhoan);return c.taiKhoan?u?dm.tenTk(u):c.taiKhoan:dm.tenDv(c.donVi)},pham=[...new Set([dm.tenDv(PT_DV_C12),...r.chiaSe.map(tenNhan)])].join(`; `),luot=qu.c12?r.chiaSe:r.chiaSe.filter(c=>qu.choToi(c)||qu.chia(r)&&c.tuDv===qu.dv.code);""")
both("ptInfo([[`Yêu cầu`,DL_H(`a`,{onClick:()=>nav(`${DL_P5}/yeu-cau-phan-tich?id=${r.yeuCau}`)},`${r.yeuCau}${y.noiDung?` · ${y.noiDung}`:``}`),1]",
     "ptInfo([[`Yêu cầu`,qu.c12?DL_H(`a`,{onClick:()=>nav(`${DL_P5}/yeu-cau-phan-tich?id=${r.yeuCau}`)},`${r.yeuCau}${y.noiDung?` · ${y.noiDung}`:``}`):`${r.yeuCau}${y.noiDung?` · ${y.noiDung}`:``}`,1]")
both("[`Phạm vi sử dụng`,pham,1]])),", "...(qu.c12?[[`Phạm vi sử dụng`,pham,1]]:[])])),")
both("{title:`Đơn vị xem báo cáo`,key:`d`,render:(e,t)=>DL_H(`span`,{className:`pt-wrap`,style:{fontWeight:500}},dm.tenDv(t.donVi))}",
     "{title:`Đơn vị, tài khoản nhận`,key:`d`,render:(e,t)=>DL_H(`div`,{className:`pt-wrap`},DL_H(`span`,{style:{fontWeight:500}},tenNhan(t)),t.taiKhoan?DL_H(`div`,{className:`text-xs text-gray-500`},`${t.taiKhoan} · ${dm.dvId(dm.tkTheo(t.taiKhoan)?.organizationUnitId)?.name??`—`}`):null)}")
both("{title:`Người thực hiện`,key:`p`,width:160,render:(e,t)=>t.nguoi}],r.chiaSe.map(", "{title:`Người thực hiện`,key:`p`,width:180,render:(e,t)=>DL_H(`div`,{className:`pt-wrap`},t.nguoi,DL_H(`div`,{className:`text-xs text-gray-500`},dm.tenDv(t.tuDv||PT_DV_C12)))}],luot.map(")
both("xhmBox(null,xhmTitle(`Lịch sử`),ptLichSu(r)),popup)}\nlet kw=ptKhongDau(q),list=kq.filter(k=>!kw||",
     "qu.c12?xhmBox(null,xhmTitle(`Lịch sử`),ptLichSu(r)):null,popup)}\nlet kw=ptKhongDau(q),cuaToi=kq.filter(qu.xem),list=cuaToi.filter(k=>!kw||")
both("return DL_H(s7,{title:`Kết quả phân tích`,subtitle:`Kết quả đồng bộ từ hệ thống nền tảng phân tích dữ liệu khi bấm «Đồng bộ»; chia sẻ cho đơn vị xem báo cáo`,kieu:`xem`,actions:",
     """if(!qu.c12&&!cuaToi.length)return DL_H(s7,{title:`Kết quả phân tích`,subtitle:`Kết quả phân tích được chia sẻ cho bạn`,kieu:`xem`},xhmBox(null,DL_H(`div`,{className:`pt-trong`},DL_H(Lg,{description:`Không có kết quả phân tích được chia sẻ cho tài khoản của bạn.`}))));
return DL_H(s7,{title:`Kết quả phân tích`,subtitle:qu.c12?`Kết quả đồng bộ từ hệ thống nền tảng phân tích dữ liệu khi bấm «Đồng bộ»; chia sẻ cho cơ quan, đơn vị`:`Kết quả phân tích được chia sẻ cho bạn`,kieu:`xem`,actions:!qu.c12?null:""")

# ---------- Popup chia sẻ ----------
khoi("function ptChiaSe({", None, """function ptChiaSe({k,dm,qu,me,onLuu,onHuy}){let[f,setF]=(0,Y.useState)({donVi:[],taiKhoan:[],hinhThuc:PT_HINHTHUC[0],canCu:``,tep:[]}),[bam,setBam]=(0,Y.useState)(!1),cc=f.canCu.trim(),
conDv=qu.c12?[]:dm.con(qu.dv.id).filter(d=>d.code!==PT_DV_C12),
nhom=qu.c12?ptNhomDv(dm,PT_DV_C12):conDv.map(d=>({value:d.code,label:d.name})),
nhomTk=qu.c12?[]:[qu.dv,...conDv].map(d=>({label:d.name,options:dm.tk.filter(u=>u.organizationUnitId===d.id&&u.username!==me.role).map(u=>({value:u.username,label:`${dm.tenTk(u)} (${u.username})`}))})).filter(g=>g.options.length),
loi={donVi:f.donVi.length||f.taiKhoan.length?null:qu.c12?`Chọn đơn vị nhận.`:`Chọn đơn vị nhận hoặc tài khoản nhận.`,hinhThuc:f.hinhThuc?null:`Chọn hình thức.`,canCu:cc?null:`Nhập căn cứ / ý kiến chỉ đạo.`},e=x=>bam?loi[x]:null;
return DL_H(Wx,{open:!0,title:`Chia sẻ ${k.id}`,okText:`Chia sẻ`,cancelText:`Hủy`,okButtonProps:{icon:ptIcShare({size:14})},width:qu.c12?640:760,maskClosable:!1,destroyOnClose:!0,onCancel:onHuy,onOk:()=>{if(Object.values(loi).some(Boolean)){setBam(!0);return}onLuu({...f,canCu:cc})}},DL_H(`div`,{className:`dl-form`},
ptO(`Đơn vị nhận`,!f.taiKhoan.length,e(`donVi`),ptChonNhieu(`Đơn vị nhận`,f.donVi,v=>setF({...f,donVi:v}),nhom,nhom.length?`Chọn đơn vị nhận`:`Cơ quan không có đơn vị con`,!nhom.length,!0),qu.c12,`Tài khoản lãnh đạo của đơn vị nhận xem được kết quả.`),
qu.c12?null:ptO(`Tài khoản nhận`,0,null,ptChonNhieu(`Tài khoản nhận`,f.taiKhoan,v=>setF({...f,taiKhoan:v}),nhomTk,`Chọn tài khoản cụ thể`,!nhomTk.length),0,`Tài khoản thuộc cơ quan mình hoặc đơn vị con. Người nhận chỉ xem, không chia sẻ tiếp.`),
ptO(`Hình thức`,1,e(`hinhThuc`),(0,Z.jsx)(Kg,{"aria-label":`Hình thức`,value:f.hinhThuc,style:{width:`100%`},options:PT_HINHTHUC.map(o=>({value:o,label:o})),onChange:v=>setF({...f,hinhThuc:v})}),1),
ptO(`Căn cứ / ý kiến chỉ đạo`,1,e(`canCu`),ptTa(f,setF,`canCu`,`Căn cứ / ý kiến chỉ đạo`),1),
ptO(`Tệp căn cứ`,0,null,DL_H(ptChonTep,{tep:f.tep,label:`Tệp căn cứ`,onTep:t=>setF({...f,tep:t})}),1,`Chỉ nhận PDF, tối đa ${PT_MAX_MB} MB/tệp.`)))}""")

# ---------- Dữ liệu mẫu: KP-26-01 được C12 chia sẻ thêm cho Bộ Công an, Bộ Tài chính ----------
MAU = "canCu:`Ý kiến chỉ đạo của Lãnh đạo TTDLQG tại cuộc họp giao ban ngày 01/12/2026`,tep:[]}"
both("chiaSe:[{donVi:`BYT`,hinhThuc:PT_HINHTHUC[0],ngay:`2026-12-02`,nguoi:hn," + MAU + "]",
     "chiaSe:[`BO_Y_TE`,`BO_CONG_AN`,`BO_TAI_CHINH`].map(donVi=>({donVi,hinhThuc:PT_HINHTHUC[0],ngay:`2026-12-02`,nguoi:hn," + MAU + "))")
both("nd:`Chia sẻ cho Bộ Y tế`", "nd:`Chia sẻ cho Bộ Y tế; Bộ Công an; Bộ Tài chính`")

# ---------- Menu, quyền, tài khoản lãnh đạo mẫu ----------
only("label:`Kết quả phân tích`,resource:`DataAnalysis`}", "label:`Kết quả phân tích`,resource:`DataAnalysisResult`}")
only("[`OFFICER_C12_REPORTER`,`OFFICER_C12_CREATOR`,`OFFICER_C12_REVIEWER`,`LEADER_C12`]]],UE=new Map",
     "[`OFFICER_C12_REPORTER`,`OFFICER_C12_CREATOR`,`OFFICER_C12_REVIEWER`,`LEADER_C12`]],[`DataAnalysisResult`,`read`,`Xem kết quả phân tích dữ liệu được chia sẻ`,`Quản lý yêu cầu phân tích`,[`OFFICER_C12_REPORTER`,`OFFICER_C12_CREATOR`,`OFFICER_C12_REVIEWER`,`LEADER_C12`,`OFFICER_BN`,`LEADER_BN`]]],UE=new Map")
only("[`SelfScoring.read`,`SelfScoring.export`].map(oAt)]", "[`SelfScoring.read`,`SelfScoring.export`,`DataAnalysisResult.read`].map(oAt)]")
LD = [("btc.2", "Nguyễn Hữu", "Phước", "PE.BO_TAI_CHINH"), ("bca.2", "Lương Thế", "Vinh", "PE.BO_CONG_AN"), ("byt.2", "Trần Quốc", "Hưng", "PE.BO_Y_TE"),
      ("cahcm", "Phan Thanh", "Bình", "PE.CA_TP_HCM"), ("bgddt", "Đoàn Minh", "Tú", "FE(1)"), ("bnv", "Hồ Thị", "Vân", "FE(2)"), ("btp", "Lê Hoàng", "Long", "FE(3)"),
      ("bxd", "Ngô Quang", "Hiếu", "FE(4)"), ("bct", "Đặng Hải", "Yến", "FE(5)"), ("bkhcn", "Bùi Anh", "Dũng", "FE(6)"), ("vpcp", "Trịnh Thu", "Hiền", "FE(7)"),
      ("hn", "Nguyễn Đình", "Khang", "FE(8)"), ("hcm", "Võ Minh", "Trí", "FE(9)"), ("a05", "Hoàng Xuân", "Trường", "FE(10)"), ("thue", "Mai Đức", "Cường", "FE(12)"),
      ("kbnn", "Tạ Thị", "Loan", "FE(13)"), ("tthyt", "Đỗ Hồng", "Quân", "FE(15)"), ("stttthn", "Phùng Văn", "Tiến", "FE(16)"), ("hoankiem", "Lý Thu", "Trà", "FE(17)"),
      ("pa05hn", "Dương Văn", "Lực", "FE(18)"), ("ctk", "Vương Thị", "Mai", "FE(20)"), ("dkkd", "Cao Xuân", "Bách", "FE(21)"), ("cnttyt", "Hà Ngọc", "Ánh", "FE(22)"),
      ("htqtct", "Đinh Thị", "Thơm", "FE(23)"), ("bnnmt", "Trương Quốc", "Khánh", "FE(24)"), ("qldd", "Lâm Tuấn", "Kiệt", "FE(25)"), ("bhxh", "Chu Thị", "Hạnh", "FE(26)"),
      ("bhxhcntt", "Kiều Đức", "Mạnh", "FE(27)"), ("skhcnhn", "Quách Thị", "Dung", "FE(28)")]
only("teams:[],status:`active`,phone:null,deleted:!0}],hAt=",
     "teams:[],status:`active`,phone:null,deleted:!0}," + ",".join(
         "{username:`bn.lanhdao.%s`,label:``,firstName:`%s`,lastName:`%s`,role:`LEADER_BN`,unit:%s,teams:[],status:`active`,phone:null}" % t for t in LD) + "],hAt=")

# Trình duyệt đã có dữ liệu: bổ sung quyền, tài khoản, lượt chia sẻ mẫu; không đụng dữ liệu đã nhập
only("ptBoSung(e.seed,s,l),", "ptBoSung(e.seed,s,l),ptBoSung2(e.seed,s,l),")
only("function igt(e){let t=e.storage===void 0?", "function ptBoSung2(seed,doc,ghi){if(doc(`ptBoSung2`)===1)return;let ten=`DataAnalysisResult`,q=(seed.permissions??[]).find(e=>e.name===`${ten}.read`),laQ=e=>e.name===`${ten}.read`,laR=e=>e.resource===ten,laU=e=>/^bn\\.lanhdao\\./.test(e.username);for(let[k,loc,khoa]of[[`permissions`,laQ,e=>e.name],[`resource-actions`,laR,e=>`${e.resource}.${e.action}`],[`users`,laU,e=>e.username]]){let ds=doc(`data:${k}`)??[],them=(seed[k]??[]).filter(e=>loc(e)&&!ds.some(t=>khoa(t)===khoa(e))).map((e,i)=>ds.some(t=>t.id===e.id)?{...e,id:`${String(e.id).slice(0,24)}${String(900000+i).padStart(12,`0`)}`}:e);them.length&&ghi(`data:${k}`,[...ds,...them])}let qId=(doc(`data:permissions`)??[]).find(laQ)?.id??q?.id;qId&&ghi(`data:roles`,(doc(`data:roles`)??[]).map(e=>/^(OFFICER_C12_\\w+|LEADER_C12|OFFICER_BN|LEADER_BN|UNIT_COORDINATOR)$/.test(e.name)&&!e.permissionIds.includes(qId)?{...e,permissionIds:[...e.permissionIds,qId]}:e));try{let ks=JSON.parse(localStorage.getItem(`ptKetQua_v1`)||`null`);if(ks){let k=ks.find(e=>e.id===`KP-26-01`),m=k?.chiaSe.find(c=>c.donVi===`BYT`&&c.ngay===`2026-12-02`);if(m){for(let d of[`BO_CONG_AN`,`BO_TAI_CHINH`])k.chiaSe.push({...m,donVi:d});localStorage.setItem(`ptKetQua_v1`,JSON.stringify(ks))}}}catch{}ghi(`ptBoSung2`,1)}function igt(e){let t=e.storage===void 0?")
CSS = ".pt-trong{padding:56px 16px}\n"
css = os.path.join(D, "pt.css")
moc = rd(css)
only(moc, moc + CSS)
open(css, "w", encoding="utf-8", newline="").write(moc + CSS)
for p, s in ((P, pt), (I, ix)):
    open(p, "w", encoding="utf-8", newline="").write(s)
print("OK")
