# ĐÃ ÁP DỤNG 23/12/2026 (để tham khảo). Kế hoạch đã gửi TTDLQG thì khóa hẳn; hệ thống tự chuyển Hoàn thành khi mọi hành động đạt 100%. Chạy lại sẽ lỗi assert.
# Chạy từ gốc repo: python3 _handoff/scripts/mtt_kh_trang_thai/p3_khoa_han.py
import os
D = os.path.dirname(os.path.abspath(__file__))
P = os.path.abspath(os.path.join(D, "..", "..", "..", "index.html"))
s = open(P, encoding="utf-8", newline="").read()

def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)

def cat(a, b, new, dai):  # thay đoạn từ mốc a tới trước mốc b
    global s
    assert s.count(a) == 1, (s.count(a), a[:80])
    i = s.index(a); j = s.index(b, i)
    assert j - i < dai, (j - i, a[:80])
    s = s[:i] + new + s[j:]

rep("YEU_CAU_SUA:{t:`TTDLQG yêu cầu chỉnh sửa`,c:`red`},", "")
cat("/* ===== Kế hoạch nâng cấp: trạng thái và quyền thao tác (23/12/2026, bản 2)", "function xhKhQuyen(", """/* ===== Kế hoạch nâng cấp: trạng thái và quyền thao tác (23/12/2026, bản 3) =====
   Tự tạo (Nháp) khi C12 gửi báo cáo kết quả cho cơ quan → cán bộ cơ quan sửa, trình → lãnh đạo cơ quan duyệt (hoặc từ chối kèm lý do) → tự gửi TTDLQG, khóa hẳn, đang thực hiện → hệ thống tự chuyển Hoàn thành khi mọi hành động đạt 100%. */
var XH_KH_SUA=[`NHAP`,`TU_CHOI`];
function xhKhChay(k){return k.trangThai===`DANG_THUC_HIEN`}
/* Hệ thống cập nhật trạng thái: bản lưu cũ đã gửi rồi được mở ra sửa thì về Đã gửi; mọi hành động đạt 100% thì Hoàn thành */
function xhKhTuDong(k){let ht=nd=>({...k,lichSu:[...(k.lichSu||[]),{luc:ptNow(),nguoi:`Hệ thống`,nd}]});
if([`YEU_CAU_SUA`,`CHO_DUYET`,`TU_CHOI`].includes(k.trangThai)&&xhKhNgayNop(k))k={...ht(`Khóa kế hoạch đã gửi TTDLQG, dừng yêu cầu chỉnh sửa`),trangThai:`DANG_THUC_HIEN`};
if(xhKhChay(k)){let acts=(k.hanhDong||[]).flatMap(h=>xhmCt(k,h).acts);if(acts.length&&acts.every(a=>a.p>=100))k={...ht(`Tự động chuyển Hoàn thành: ${acts.length}/${acts.length} hành động đạt 100% theo PM bản đồ tiến độ`),trangThai:`HOAN_THANH`}}
return k}
""", 1200)
# trạng thái mới được lưu ngay khi đọc, trước mọi thao tác của người dùng
rep("ps=xhmLoad(`xhMttKeHoach_v6`,null);ps&&(ps=", "ps=xhmLoad(`xhMttKeHoach_v6`,null);if(ps){let moi=ps.map(xhKhTuDong);if(moi.some((k,i)=>k!==ps[i]))xhmSave(`xhMttKeHoach_v6`,moi);ps=moi}ps&&(ps=")
rep("i=tt===`TU_CHOI`?1:tt===`YEU_CAU_SUA`?2:ds.indexOf(tt),tc=tt===`TU_CHOI`||tt===`YEU_CAU_SUA`;", "i=tt===`TU_CHOI`?1:ds.indexOf(tt),tc=tt===`TU_CHOI`;")
# thông báo đầu trang
rep("yc=k.lyDoTra?`TTDLQG yêu cầu chỉnh sửa: ${k.lyDoTra}`:null,han=nop?null:`", "han=`")
rep("[`success`,`Kế hoạch đã hoàn thành và khóa toàn bộ nội dung.`]", "[`success`,`Mọi hành động đã đạt 100%, hệ thống tự động chuyển kế hoạch sang Hoàn thành.`]")
rep("me.canBo?`Nếu kế hoạch cần điều chỉnh, bấm Yêu cầu chỉnh sửa và nêu lý do. Cơ quan sửa xong phải trình lãnh đạo duyệt lại.`:me.coQuan?`Chỉ chỉnh sửa được khi TTDLQG gửi yêu cầu chỉnh sửa.`:null]", "`Tiến độ lấy tự động từ PM bản đồ tiến độ. Khi mọi hành động đạt 100%, hệ thống tự chuyển kế hoạch sang Hoàn thành.`]")
cat("tt===`YEU_CAU_SUA`?[`error`,", "ngoai?[`warning`,", "", 400)
rep("chưa gửi ${nop?`lại `:``}TTDLQG.`,yc||han]", "chưa gửi TTDLQG.`,han]")
rep("được duyệt thì tự chuyển tới cán bộ TTDLQG.`,yc||han]", "được duyệt thì tự chuyển tới cán bộ TTDLQG.`,han]")
# danh sách
rep("xhmTile(`Bị từ chối, cần chỉnh sửa`,cnt(`TU_CHOI`)+cnt(`YEU_CAU_SUA`),", "xhmTile(`Lãnh đạo cơ quan từ chối`,cnt(`TU_CHOI`),")
rep("được duyệt thì kế hoạch tự chuyển tới cán bộ TTDLQG và khóa nội dung.", "được duyệt thì kế hoạch tự gửi TTDLQG và không chỉnh sửa được nữa. Khi mọi hành động đạt 100%, hệ thống tự chuyển sang Hoàn thành.")
# thao tác
rep("let conLai=allA.length-xong,lai=", "let lai=")
cat("me.canBo&&k.trangThai===`DANG_THUC_HIEN`&&{l:`Yêu cầu chỉnh sửa`", "].filter(Boolean)));", "", 1200)
cat("yc:{t:`Yêu cầu chỉnh sửa kế hoạch`", "}[tra.k];", "", 1000)
rep("...(tra.k===`yc`?[[`Ngày gửi`,xhmDt(xhKhNgayNop(k))],[`Tiến độ chung`,`${td}%`]]:[[`Người trình`,`${k.tenTrinh} · ${xhmDt(k.ngayTrinh)}`],[`Chỉ số cải thiện`,`${cts.length} chỉ số, ${allA.length} hành động`]])", "[`Người trình`,`${k.tenTrinh} · ${xhmDt(k.ngayTrinh)}`],[`Chỉ số cải thiện`,`${cts.length} chỉ số, ${allA.length} hành động`]")
rep(",ngayTuChoi:null,lyDoTra:null,nguoiTra:null,ngayTra:null}", ",ngayTuChoi:null}")
rep("phu:`Sau khi phê duyệt, kế hoạch tự chuyển tới cán bộ TTDLQG và khóa nội dung.`", "phu:`Sau khi phê duyệt, kế hoạch tự gửi TTDLQG và không chỉnh sửa được nữa.`")
rep("phê duyệt thì kế hoạch tự chuyển tới cán bộ TTDLQG.${vp.length", "phê duyệt thì kế hoạch tự gửi TTDLQG và không chỉnh sửa được nữa.${vp.length")
open(P, "w", encoding="utf-8", newline="").write(s)
