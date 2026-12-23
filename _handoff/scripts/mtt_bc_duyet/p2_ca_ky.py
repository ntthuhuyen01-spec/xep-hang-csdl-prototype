# ĐÃ ÁP DỤNG 23/12/2026 (để tham khảo). Báo cáo kết quả: trình, duyệt, từ chối, gửi theo cả kỳ. Chạy lại sẽ lỗi assert.
import os
D = os.path.dirname(os.path.abspath(__file__))
P = os.path.abspath(os.path.join(D, "..", "..", "..", "index.html"))
s = open(P, encoding="utf-8", newline="").read()

def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)

a = s.index("/* ===== Báo cáo kết quả theo cơ quan: luồng duyệt của Lãnh đạo C12 (23/12/2026) =====")
b = s.index("let r=sel,d=r.d,mk=medKy(r)")
assert 0 < b - a < 25000
s = s[:a] + open(os.path.join(D, "bc2.js"), encoding="utf-8").read() + s[b:]
# màn một báo cáo: nội dung lưu riêng từng báo cáo, chỉ sửa khi chưa hoàn thành và kỳ còn soạn
rep("val=>setSt({...st,[r.p.id]:{...s0,nhanXet:val}})],ed=me.canBo&&(tt===`NHAP`||tt===`TU_CHOI`),upd=(k,v)=>setSt({...st,[r.p.id]:{...s0,[k]:v}});",
    "val=>upd(`nhanXet`,val)],ed=me.canBo&&!s0.xong&&(tt===`NHAP`||tt===`TU_CHOI`),upd=(k,v)=>setSt({...st,[r.p.id]:{...(st[r.p.id]||{}),[k]:v}});")
rep("xhSt:laBo?void 0:xhBcTt(tt),onBack:()=>setSp({ky:r.ky.id}),actions:", "xhSt:laBo?void 0:xhBcTag(XH_BCS[xhBcSoan(st,r)]),onBack:()=>setSp({ky:r.ky.id}),actions:")
rep("...ptThaoTac(acts(r)))},\nxhBcDuyetBox(s0,me,r.ten),", "...ptThaoTac(actsBc(r)))},\nxhBcTinBc(s0,K.s,laBo),")
rep(",laBo?null:xhmBox(null,xhmTitle(`Lịch sử trình duyệt`),ptLichSu(s0)),popup)}", ")}")
# kế hoạch nâng cấp: chỉ kỳ cũ có dữ liệu mẫu, kỳ mới sinh kế hoạch Nháp khi cả kỳ được gửi; bỏ kế hoạch của kỳ chưa gửi
rep("ps=xhmLoad(`xhMttKeHoach_v6`,null);(0,Y.useEffect)", "ps=xhmLoad(`xhMttKeHoach_v6`,null);ps&&(ps=ps.filter(k=>{let r=tat.find(x=>x.p.id===k.phieuId);return!r||xhBcRec(bcSt,r).trangThai===`DA_GUI`}));(0,Y.useEffect)")
rep("xhmSave(`xhMttKeHoach_v6`,xhmKhSeed(rows));setV", "xhmSave(`xhMttKeHoach_v6`,xhmKhSeed(rows.filter(r=>r.nam<=2025)));setV")
# dữ liệu mẫu: Đà Nẵng đã gửi phiếu tự chấm kỳ KMT-2026-002 (kỳ đã đóng nhận phiếu, để Từ chối duyệt thì cả kỳ không bao giờ trình được)
rep("\"DV-DP-DN\":{trangThai:zP.TU_CHOI,han:`2026-11-20`,lyDoTuChoi:`Kế hoạch cải thiện chưa có mốc thời gian và đơn vị chủ trì; đề nghị hoàn thiện Phần C.`}", "\"DV-DP-DN\":{trangThai:zP.DA_GUI,han:`2026-11-20`,soPhienBan:1,ngayGui:`2026-11-20T10:00:00`}")
rep("function ptBoSung2(seed,doc,ghi){", "function xhBoSungDn(seed,doc,ghi){if(doc(`xhBoSungDn`)===1)return;let id=`P-K-MTT-2026-2-DV-DP-DN`,m=(seed[`m05-phieu`]??[]).find(e=>e.id===id),ds=doc(`data:m05-phieu`)??[];m&&ds.some(e=>e.id===id&&e.trangThai===`phieu-tu-cham-rejected`)&&ghi(`data:m05-phieu`,ds.map(e=>e.id===id?m:e));ghi(`xhBoSungDn`,1)}function ptBoSung2(seed,doc,ghi){")
rep("ptBoSung2(e.seed,s,l),{get", "ptBoSung2(e.seed,s,l),xhBoSungDn(e.seed,s,l),{get")
open(P, "w", encoding="utf-8", newline="").write(s)
