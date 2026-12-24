# Gộp SM-10.4 «Tổng hợp, báo cáo định kỳ» và menu «Cấu hình kỳ báo cáo» (24/12/2026). Chạy lại sẽ lỗi assert.
# Chạy từ gốc repo: python3 _handoff/scripts/sm104_tong_hop_bao_cao/patch.py
import os
D = os.path.dirname(os.path.abspath(__file__))
P = os.path.abspath(os.path.join(D, "..", "..", "..", "index.html"))
s = open(P, encoding="utf-8", newline="").read()
rd = lambda n: open(os.path.join(D, n), encoding="utf-8").read()

def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)

# 1. Các màn SCR-138, 140, 141, 142, 146
rep('var bGi={"SCR-02":', rd("sm104.js") + 'var bGi={...BC_SCR,"SCR-02":')
# 2. Trạng thái, chuyển trạng thái, phân quyền thao tác, đường dẫn, dữ liệu mẫu
rep("D1t={projectId:`xhcsdl`,", "D1t=BC_manifest({projectId:`xhcsdl`,")
rep("chặn, gợi ý chuyển Ngừng`,scr:`SCR-123`},{text:`Đồng bộ CSDL thiếu đơn vị chủ quản — ghi lỗi, không nhận`,scr:`SCR-123`}]}]}}));",
    "chặn, gợi ý chuyển Ngừng`,scr:`SCR-123`},{text:`Đồng bộ CSDL thiếu đơn vị chủ quản — ghi lỗi, không nhận`,scr:`SCR-123`}]}]})}));")
# 3. Menu
rep("resource:cE.RANKING_PERIOD_ADJUSTMENT}])},{key:`grp:xh`",
    "resource:cE.RANKING_PERIOD_ADJUSTMENT}])},{key:`${P1}/ky-bao-cao`,icon:(0,Z.jsx)(cvt,{size:18}),label:`Cấu hình kỳ báo cáo`,resource:`PeriodicReport`},{key:`grp:xh`")
rep("{key:`grp:pt`,", "{key:`grp:th`,icon:(0,Z.jsx)(kw,{size:18}),label:`Tổng hợp, báo cáo định kỳ`,children:xhPfx(P1,`th`,[{key:`bao-cao-don-vi`,icon:(0,Z.jsx)(QCt,{size:14}),label:`Báo cáo đơn vị`,resource:`PeriodicReportUnit`},{key:`van-de-ton-tai`,icon:(0,Z.jsx)(lT,{size:14}),label:`Vấn đề tồn tại`,resource:`PeriodicReportUnit`},{key:`bao-cao-dinh-ky`,icon:(0,Z.jsx)(kw,{size:14}),label:`Báo cáo định kỳ`,resource:`PeriodicReportUnit`}])},{key:`grp:pt`,")
rep("label:`Xếp loại và công bố kết quả`,resource:cE.RESULT_PUBLICATION}]}],u=[{key:eB.DANH_GIA_TRUONG_THANH", "label:`Xếp loại và công bố kết quả`,resource:cE.RESULT_PUBLICATION}]},{key:`ky-bao-cao`,label:`Cấu hình kỳ báo cáo`,resource:`PeriodicReport`},...[[`bao-cao-don-vi`,`Báo cáo đơn vị`],[`van-de-ton-tai`,`Vấn đề tồn tại`],[`bao-cao-dinh-ky`,`Báo cáo định kỳ`]].map(([e,t])=>({key:e,label:t,resource:`PeriodicReportUnit`}))],u=[{key:eB.DANH_GIA_TRUONG_THANH")
s = s.replace("/^grp:(xh|tt|bc|pt)$/", "/^grp:(xh|tt|bc|th|pt)$/")
# 4. Quyền xem theo vai trò, tài khoản cán bộ Bộ Công an
BC = "`OFFICER_C12_REPORTER`,`OFFICER_C12_CREATOR`,`OFFICER_C12_REVIEWER`,`LEADER_C12`"
rep("]]],UE=new Map", "]],[`PeriodicReport`,`read`,`Xem tổng hợp kết quả, báo cáo định kỳ`,`Tổng hợp, báo cáo định kỳ`,[" + BC + "]],[`PeriodicReportUnit`,`read`,`Xem báo cáo đơn vị, vấn đề tồn tại, báo cáo định kỳ đã ban hành`,`Báo cáo đơn vị, vấn đề tồn tại, báo cáo định kỳ`,[`OFFICER_BN`,`LEADER_BN`," + BC + "]]],UE=new Map")
rep("role:`OFFICER_C12_REPORTER`,unit:null,teams:[]}],fAt=", "role:`OFFICER_C12_REPORTER`,unit:null,teams:[]},{username:`bn.canbo.bca`,label:`Cán bộ BN — Bộ Công an`,firstName:`Bùi Thị`,lastName:`Hạnh`,role:`OFFICER_BN`,unit:PE.BO_CONG_AN,teams:[]}],fAt=")
rep("CL=[`bn.canbo.btc`,`bn.canbo.cahn`,`bn.canbo.c06`]", "CL=[`bn.canbo.btc`,`bn.canbo.cahn`,`bn.canbo.c06`,`bn.canbo.bca`]")
rep("CB_BN:[`bn.canbo.btc`,`bn.canbo.cahn`,`bn.canbo.c06`]", "CB_BN:[`bn.canbo.btc`,`bn.canbo.cahn`,`bn.canbo.c06`,`bn.canbo.bca`]")
rep('"bn.lanhdao.bca":{donVi:`BCA`,dv:`DV-BO-BCA`}', '"bn.canbo.bca":{donVi:`BCA`,dv:`DV-BO-BCA`},"bn.lanhdao.bca":{donVi:`BCA`,dv:`DV-BO-BCA`}')
rep('"bn.lanhdao.bca":`Bộ Công an`},s$t=', '"bn.canbo.bca":`Bộ Công an`,"bn.lanhdao.bca":`Bộ Công an`},s$t=')
# 5. Trình duyệt đã có dữ liệu cũ: chỉ bổ sung, không nạp lại dữ liệu mẫu
rep("let h=Object.keys(e.seed).some(e=>s(`data:${e}`)===null);", "bcBoSungKho(e.seed,s,l);let h=Object.keys(e.seed).some(e=>s(`data:${e}`)===null);")
rep("xhBoSungDn(e.seed,s,l),{get persistent()", "xhBoSungDn(e.seed,s,l),bcBoSungQuyen(e.seed,s,l),{get persistent()")
# 6. Nhắc hạn báo cáo, vấn đề tồn tại trong chuông thông báo
rep("tFt=async e=>(await WPt(e.user),Ek(e.user.id))", "tFt=async e=>{await WPt(e.user);let t=bkt();if(t&&e.user){BC_napDuLieu();await BC_Zzt(t,e.user.id)}return Ek(e.user.id)}")
# 7. Kiểu trình bày theo giao diện hiện có
rep("</style></head>\n  <body>", "\n/* SM-10.4 */\n" + rd("kieu.css") + "</style></head>\n  <body>")
open(P, "w", encoding="utf-8", newline="").write(s)
print("ok", len(s))
