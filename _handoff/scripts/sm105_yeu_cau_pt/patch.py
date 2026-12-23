# ĐÃ ÁP DỤNG 23/12/2026 (để tham khảo). Cập nhật SM-10.5 «Quản lý yêu cầu phân tích». Chạy lại sẽ lỗi assert.
# Chạy từ gốc repo: python3 _handoff/scripts/sm105_yeu_cau_pt/patch.py
import os
D = os.path.dirname(os.path.abspath(__file__))
P = os.path.abspath(os.path.join(D, "..", "..", "..", "index.html"))
s = open(P, encoding="utf-8", newline="").read()
rd = lambda n: open(os.path.join(D, n), encoding="utf-8").read()

def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)

# 1. Hai màn: thay toàn bộ khối Yêu cầu + Kết quả phân tích
a = s.index("/* ===== Yêu cầu phân tích (QT-DL-06")
b = s.index("function xhKhnPage(){")
assert a < b
s = s[:a] + rd("pt.js") + s[b:]
rep("var DL_TT_YC={MOI:{t:`Mới tiếp nhận`,c:`default`},DANG_THUC_HIEN:{t:`Đang thực hiện`,c:`blue`},HOAN_THANH:{t:`Hoàn thành`,c:`green`}};\n", "")

# 2. Menu: đổi tên nhóm, bỏ mục Phạm vi (route vẫn giữ), quyền xem riêng
rep("label:`Phân tích, tổng hợp dữ liệu`,children:xhPfx(DL_P5,`pt`,[{key:`pham-vi-khai-thac`,icon:(0,Z.jsx)(lw,{size:14}),label:`Phạm vi dữ liệu được khai thác`,resource:cE.RESULT_PUBLICATION},",
    "label:`Quản lý yêu cầu phân tích`,children:xhPfx(DL_P5,`pt`,[")
rep("label:`Yêu cầu phân tích`,resource:cE.RESULT_PUBLICATION}", "label:`Yêu cầu phân tích`,resource:`DataAnalysis`}")
rep("label:`Kết quả phân tích`,resource:cE.RESULT_PUBLICATION}", "label:`Kết quả phân tích`,resource:`DataAnalysis`}")

# 3. Vai trò, quyền, tài khoản demo «Cán bộ tổng hợp, báo cáo C12»
rep("`Dashboard`,[`OFFICER_C12_CREATOR`,`OFFICER_C12_REVIEWER`,`LEADER_C12`,`OFFICER_BN`,`LEADER_BN`]]],UE=new Map",
    "`Dashboard`,[`OFFICER_C12_CREATOR`,`OFFICER_C12_REVIEWER`,`LEADER_C12`,`OFFICER_BN`,`LEADER_BN`]],[`DataAnalysis`,`read`,`Xem yêu cầu, kết quả phân tích dữ liệu`,`Quản lý yêu cầu phân tích`,[`OFFICER_C12_REPORTER`,`OFFICER_C12_CREATOR`,`OFFICER_C12_REVIEWER`,`LEADER_C12`]]],UE=new Map")
rep("`OWN_TEAM`,!1,[Qkt.id]]],cAt=", "`OWN_TEAM`,!1,[Qkt.id]],[HE(`c2000000`,7),`OFFICER_C12_REPORTER`,`Cán bộ tổng hợp, báo cáo C12`,`Ghi nhận yêu cầu phân tích, đồng bộ và chia sẻ kết quả phân tích`,`GLOBAL`,!1,GE(`OFFICER_C12_REPORTER`)]],cAt=")
rep("firstName:`Lê Thị`,lastName:`Phương`,role:`HOI_DONG`,unit:null,teams:[]}],fAt=",
    "firstName:`Lê Thị`,lastName:`Phương`,role:`HOI_DONG`,unit:null,teams:[]},{username:`c12.tonghop`,label:`Cán bộ tổng hợp, báo cáo C12`,firstName:`Nguyễn Thu`,lastName:`Hà`,role:`OFFICER_C12_REPORTER`,unit:null,teams:[]}],fAt=")

# 4. Danh mục dùng chung «Danh mục tài sản dữ liệu»
rep("dongBoLanCuoi:`2026-11-22T08:00:00`,thuTu:2}],$Wt=",
    "dongBoLanCuoi:`2026-11-22T08:00:00`,thuTu:2},{id:`DM_TAI_SAN_DU_LIEU`,ma:`DM_TAI_SAN_DU_LIEU`,ten:`Danh mục tài sản dữ liệu`,moTa:`Tài sản dữ liệu thuộc từng CSDL (mã, Tên nghiệp vụ) — đồng bộ từ phân hệ Từ điển dữ liệu`,ngayHieuLuc:`2026-01-01`,ngayHetHieuLuc:null,endpoint:`https://tu-dien-du-lieu.example.local/api/catalogs/tai-san-du-lieu`,trangThai:iN,dongBoLanCuoi:`2026-11-22T08:00:00`,thuTu:3}],$Wt=")
TS = [("DC", ["Thông tin định danh công dân", "Thông tin nơi thường trú, tạm trú", "Thông tin hộ gia đình, quan hệ với chủ hộ", "Thông tin biến động dân cư (sinh, tử, chuyển đi, chuyển đến)"]),
      ("HT", ["Đăng ký khai sinh", "Đăng ký kết hôn", "Đăng ký khai tử", "Thay đổi, cải chính hộ tịch"]),
      ("BH", ["Người tham gia BHXH, BHYT, BHTN", "Đơn vị sử dụng lao động", "Quá trình đóng bảo hiểm", "Hưởng chế độ bảo hiểm"]),
      ("DKDN", ["Thông tin đăng ký doanh nghiệp", "Người đại diện theo pháp luật", "Ngành, nghề kinh doanh", "Tình trạng hoạt động doanh nghiệp"]),
      ("DD", ["Thông tin thửa đất", "Người sử dụng đất", "Quyền sử dụng đất, tài sản gắn liền với đất", "Biến động đất đai"]),
      ("THUE", ["Người nộp thuế", "Tờ khai, nghĩa vụ thuế", "Nộp thuế, hoàn thuế", "Nợ thuế"]),
      ("YT", ["Đối tượng tiêm chủng", "Mũi tiêm, loại vắc xin", "Cơ sở tiêm chủng", "Phản ứng sau tiêm"]),
      ("TK", ["Chỉ tiêu thống kê quốc gia", "Số liệu điều tra thống kê", "Báo cáo thống kê định kỳ"]),
      ("XNC", ["Thông tin xuất cảnh, nhập cảnh", "Thông tin hộ chiếu, giấy tờ xuất nhập cảnh"])]
arr = ",".join("[`%s`,[%s]]" % (c, ",".join("`%s`" % t for t in ts)) for c, ts in TS)
rep(",tGt=[...$Wt.map(", ",ptTaiSan=[" + arr + "].flatMap(([e,t])=>t.map((t,n)=>({ma:`TSDL_${e}_${String(n+1).padStart(2,`0`)}`,ten:t,csdl:`CSDL_${e}`}))),tGt=[...$Wt.map(")
rep("tGt,nGt,", "tGt,nGt,ptTaiSan,")
rep("trangThai:iN,thuTu:eGt.length+1}],nGt=", "trangThai:iN,thuTu:eGt.length+1},...ptTaiSan.map((e,t)=>({id:`DM_TAI_SAN_DU_LIEU.${e.ma}`,danhMucMa:`DM_TAI_SAN_DU_LIEU`,ma:e.ma,ten:e.ten,capTren:null,donViChuQuan:null,csdl:e.csdl,trangThai:iN,thuTu:t+1}))],nGt=")
rep("ten:`CSDL quốc gia về văn bản pháp luật`,donViChuQuan:null}]}", "ten:`CSDL quốc gia về văn bản pháp luật`,donViChuQuan:null}],DM_TAI_SAN_DU_LIEU:[...ptTaiSan,{ma:`TSDL_DC_05`,ten:`Thông tin căn cước, giấy tờ tùy thân`,csdl:`CSDL_DC`}]}")
rep("pIi=`DM_CSDL`,mIi=[g7,pIi]", "pIi=`DM_CSDL`,mIi=[g7,pIi,`DM_TAI_SAN_DU_LIEU`]")
rep("donViChuQuan:s.donViChuQuan??null,trangThai:p7.SU_DUNG};", "donViChuQuan:s.donViChuQuan??null,trangThai:p7.SU_DUNG,...(s.csdl?{csdl:s.csdl}:{})};")
rep("r.donViChuQuan!==c.donViChuQuan||r.trangThai!==c.trangThai)", "r.donViChuQuan!==c.donViChuQuan||(c.csdl&&r.csdl!==c.csdl)||r.trangThai!==c.trangThai)")
rep("ds:await x7(n,j),donVi:await x7(n,g7)}", "ds:await x7(n,j),donVi:await x7(n,g7),csdl:await x7(n,pIi)}")
rep("dataSource:N.data?.ds??[],columns:j===`DM_CSDL`?", "dataSource:N.data?.ds??[],columns:j===`DM_TAI_SAN_DU_LIEU`?[{title:_7.ma,dataIndex:`ma`,width:180},{title:`Tên nghiệp vụ`,dataIndex:`ten`,render:(e,t)=>(0,Z.jsxs)(cx,{gap:6,align:`center`,wrap:!0,children:[e,de(t)]})},{title:`Cơ sở dữ liệu`,key:`csdl`,render:(e,t)=>N.data?.csdl?.find(e=>e.ma===t.csdl)?.ten??`—`}]:j===`DM_CSDL`?")

# 5. Trình duyệt đã có dữ liệu cũ: chỉ bổ sung bản ghi mới, không nạp lại dữ liệu mẫu (giữ dữ liệu người dùng đã nhập)
rep("return(s(`seedVersion`)!==e.seedVersion||h)&&m(),{get persistent()",
    "return(s(`seedVersion`)!==e.seedVersion||h)&&m(),ptBoSung(e.seed,s,l),{get persistent()")
rep("function igt(e){let t=e.storage===void 0?", """function ptBoSung(seed,doc,ghi){if(doc(`ptBoSung`)===1)return;let moi={users:e=>e.username===`c12.tonghop`,permissions:e=>e.name===`DataAnalysis.read`,"resource-actions":e=>e.resource===`DataAnalysis`,roles:e=>e.name===`OFFICER_C12_REPORTER`,"danh-muc-dung-chung":e=>e.ma===`DM_TAI_SAN_DU_LIEU`,"ban-ghi-dung-chung":e=>e.danhMucMa===`DM_TAI_SAN_DU_LIEU`};for(let[k,loc]of Object.entries(moi)){let ds=doc(`data:${k}`)??[],them=(seed[k]??[]).filter(e=>loc(e)&&!ds.some(t=>t.id===e.id));if(k===`roles`){let q=(seed.permissions??[]).find(e=>e.name===`DataAnalysis.read`)?.id;ds=ds.map(e=>q&&/^(OFFICER_C12_CREATOR|OFFICER_C12_REVIEWER|LEADER_C12)$/.test(e.name)&&!e.permissionIds.includes(q)?{...e,permissionIds:[...e.permissionIds,q]}:e)}ghi(`data:${k}`,[...ds,...them])}ghi(`ptBoSung`,1)}function igt(e){let t=e.storage===void 0?""")

# 6. CSS
rep("</style></head>\n  <body>", rd("pt.css") + "</style></head>\n  <body>")
open(P, "w", encoding="utf-8", newline="").write(s)
print("OK")
