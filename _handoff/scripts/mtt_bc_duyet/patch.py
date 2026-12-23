# ĐÃ ÁP DỤNG 23/12/2026 (để tham khảo). Báo cáo kết quả theo cơ quan: Lãnh đạo C12 duyệt trước khi gửi cơ quan. Chạy lại sẽ lỗi assert.
# Chạy từ gốc repo: python3 _handoff/scripts/mtt_bc_duyet/patch.py
import os
D = os.path.dirname(os.path.abspath(__file__))
P = os.path.abspath(os.path.join(D, "..", "..", "..", "index.html"))
s = open(P, encoding="utf-8", newline="").read()

def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)

rep("function xhBcPage(){", "\n" + open(os.path.join(D, "bc.js"), encoding="utf-8").read() + "function xhBcPage(){")
# loại sự kiện thông báo riêng cho báo cáo
rep("{denLanhDao,username,subject,body,link}", "{denLanhDao,username,subject,body,link,eventType=`sm10.yeu-cau-phan-tich`}")
rep("userId:u.id,eventType:`sm10.yeu-cau-phan-tich`,", "userId:u.id,eventType,")
# trạng thái; cơ quan chỉ thấy báo cáo đã gửi (trung vị vẫn tính trên toàn kỳ)
rep("gui=rows.filter(r=>r.gui),kys=[...new Map(gui.map(", "{me,acts,popup}=xhBcUseDuyet(st,setSt),gui=rows.filter(r=>r.gui),xem=laBo?gui.filter(r=>xhBcRec(st,r).trangThai===`DA_GUI`):gui,kys=[...new Map(xem.map(")
rep("trangThaiBc=r=>st[r.p.id]?.trangThai??(r.nam<=2025?`DA_GUI`:`NHAP`);if(loading)", "trangThaiBc=r=>xhBcRec(st,r).trangThai;if(loading)")
rep("let BCT={NHAP:{t:`Bản nháp`,c:`gold`},DA_GUI:{t:`Đã gửi cơ quan`,c:`green`}};let sel=pid&&gui.find(", "let dem=(ds,k)=>ds.filter(r=>trangThaiBc(r)===k).length,oDem=(ds,k)=>xhmTile(XH_BCT[k].t,dem(ds,k),null,XH_BCT[k].m);let sel=pid&&xem.find(")
# màn danh sách kỳ
rep("let ds=gui.filter(r=>r.ky.id===k.id);return{key:k.id,k,ds,nhap:ds.filter(r=>trangThaiBc(r)===`NHAP`).length,gui:ds.filter(r=>trangThaiBc(r)===`DA_GUI`).length,", "let ds=xem.filter(r=>r.ky.id===k.id);return{key:k.id,k,ds,gui:dem(ds,`DA_GUI`),")
rep("xhmTile(`Báo cáo cơ quan`,gui.length),xhmTile(`Bản nháp`,gui.filter(r=>trangThaiBc(r)===`NHAP`).length,null,`#b45309`),xhmTile(`Đã gửi cơ quan`,gui.filter(r=>trangThaiBc(r)===`DA_GUI`).length,null,`#15803d`)]", "...laBo?[xhmTile(`Báo cáo đã nhận`,xem.length)]:Object.keys(XH_BCT).map(k=>oDem(xem,k))]")
rep("{title:`Trạng thái`,key:`tt`,width:150,align:`center`,render:(e,t)=>xhTagTxt(t.nhap?`Còn ${t.nhap} bản nháp`:`Đã gửi đủ`)}", "{title:`Trạng thái`,key:`tt`,width:190,align:`center`,render:(e,t)=>t.gui===t.ds.length?xhTagTxt(`Đã gửi đủ`):XHM_H(cx,{vertical:!0,gap:4,align:`center`},[`CHO_DUYET`,`TU_CHOI`,`DA_DUYET`,`NHAP`].filter(k=>dem(t.ds,k)).map(k=>xhBcTt(k,dem(t.ds,k))))}")
# màn danh sách cơ quan trong kỳ
rep("list=gui.filter(r=>r.ky.id===kyF).sort((a,b)=>b.nam-a.nam||b.d.tong-a.d.tong);", "all=xem.filter(r=>r.ky.id===kyF).sort((a,b)=>b.nam-a.nam||b.d.tong-a.d.tong),fTt=XH_BCT[sp.get(`tt`)]?sp.get(`tt`):`all`,list=fTt===`all`?all:all.filter(r=>trangThaiBc(r)===fTt),chon=k=>()=>setSp(k===`all`?{ky:kyF}:{ky:kyF,tt:k});")
rep("XHM_H(zf,{type:`info`,showIcon:!0,style:{marginBottom:12},title:`Hệ thống tự lập bản nháp báo cáo từ kết quả chấm điểm và Phần C của cơ quan. Tổ đánh giá TTDLQG rà soát, bổ sung nhận xét rồi gửi cơ quan.`}),xhmTiles([xhmTile(`Cơ quan đã có kết quả`,list.length),xhmTile(`Bản nháp`,list.filter(r=>trangThaiBc(r)===`NHAP`).length,null,`#b45309`),xhmTile(`Đã gửi cơ quan`,list.filter(r=>trangThaiBc(r)===`DA_GUI`).length,null,`#15803d`)])", "laBo?null:XHM_H(zf,{type:`info`,showIcon:!0,style:{marginBottom:12},title:`Hệ thống tự lập bản nháp báo cáo từ kết quả chấm điểm và Phần C của cơ quan. Cán bộ C12 rà soát, bổ sung nhận xét và trình Lãnh đạo C12 duyệt; báo cáo được duyệt mới gửi cho cơ quan.`}),laBo?null:xhmTiles([ptTile(`Tất cả`,all.length,`all`,fTt,chon(`all`)),...Object.entries(XH_BCT).map(([k,x])=>ptTile(x.t,dem(all,k),k,fTt,chon(k),x.m))])")
rep("{title:`Trạng thái báo cáo`,key:`tt`,align:`center`,render:(e,t)=>xhTagTxt(BCT[trangThaiBc(t.r)].t)},{title:`Thao tác`,key:`a`,width:80,align:`center`,render:(e,t)=>(0,Z.jsx)(rR,{action:tR.VIEW,tooltip:`Xem báo cáo`,onClick:()=>setSp({ky:kyF,p:t.r.p.id})})}],list.map(r=>({key:r.p.id,r})))))}", "{title:`Trạng thái báo cáo`,key:`tt`,align:`center`,render:(e,t)=>xhBcTt(trangThaiBc(t.r))},{title:`Thao tác`,key:`a`,width:140,align:`center`,render:(e,t)=>XHM_H(cx,{gap:2,justify:`center`},(0,Z.jsx)(rR,{action:tR.VIEW,tooltip:`Xem báo cáo`,onClick:()=>setSp({ky:kyF,p:t.r.p.id})}),ptThaoTac(acts(t.r),`icon`))}],list.map(r=>({key:r.p.id,r})),{locale:{emptyText:`Không có báo cáo ở trạng thái này.`}})),popup)}")
# màn chi tiết
rep("bc=r.p.baoCao||{},s0=st[r.p.id]||{},tt=trangThaiBc(r),", "bc=r.p.baoCao||{},s0=xhBcRec(st,r),tt=s0.trangThai,")
rep("ed=!laBo&&tt===`NHAP`,upd=", "ed=me.canBo&&(tt===`NHAP`||tt===`TU_CHOI`),upd=")
rep("kieu:`xem`,onBack:()=>setSp({ky:r.ky.id}),actions:", "kieu:`xem`,xhSt:laBo?void 0:xhBcTt(tt),onBack:()=>setSp({ky:r.ky.id}),actions:")
a = s.index("!laBo&&tt===`NHAP`?XHM_H(hv,{type:`primary`,className:`xhm-btn-go`")
b = s.index("xhmBox(null,xhmTitle(`Phần 1 — Kết quả tổng hợp`")
assert 0 < b - a < 1500
s = s[:a] + "...ptThaoTac(acts(r)))},\nxhBcDuyetBox(s0,me,r.ten),\n" + s[b:]
rep("`Nhận xét bổ sung của Tổ đánh giá`),!laBo&&tt===`NHAP`?", "`Nhận xét bổ sung của Tổ đánh giá`),ed?")
rep("style:{whiteSpace:`pre-wrap`}},nx||`—`)))}", "style:{whiteSpace:`pre-wrap`}},nx||`—`)),laBo?null:xhmBox(null,xhmTitle(`Lịch sử trình duyệt`),ptLichSu(s0)),popup)}")
open(P, "w", encoding="utf-8", newline="").write(s)
