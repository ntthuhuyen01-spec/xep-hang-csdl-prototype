# ĐÃ ÁP DỤNG 23/12/2026 (để tham khảo). Kế hoạch nâng cấp: tự tạo khi báo cáo đã gửi cơ quan; lãnh đạo cơ quan duyệt; hạn gửi trước 31/01. Chạy lại sẽ lỗi assert.
# Chạy từ gốc repo: python3 _handoff/scripts/mtt_kh_trang_thai/p2_duyet.py
import os
D = os.path.dirname(os.path.abspath(__file__))
P = os.path.abspath(os.path.join(D, "..", "..", "..", "index.html"))
s = open(P, encoding="utf-8", newline="").read()

def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:90])
    s = s.replace(old, new)

def cat(a, b, new, dai):  # thay đoạn từ mốc a tới trước mốc b
    global s
    assert s.count(a) == 1, (s.count(a), a[:80])
    i = s.index(a); j = s.index(b, i)
    assert j - i < dai, (j - i, a[:80])
    s = s[:i] + new + s[j:]

cat("/* ===== Kế hoạch nâng cấp: trạng thái và quyền thao tác (23/12/2026) =====", "/* Đăng xuất xoá phiên", open(os.path.join(D, "kh2.js"), encoding="utf-8").read(), 6000)
rep("var XHM_TT={NHAP:{t:`Nháp`,c:`default`},", "var XHM_TT={NHAP:{t:`Nháp`,c:`default`},CHO_DUYET:{t:`Chờ lãnh đạo cơ quan duyệt`,c:`gold`},TU_CHOI:{t:`Lãnh đạo cơ quan từ chối`,c:`red`},")
rep("DANG_THUC_HIEN:{t:`Đã nộp – đang thực hiện`", "DANG_THUC_HIEN:{t:`Đã gửi TTDLQG – đang thực hiện`")
rep("xhKhChay(k.trangThai)", "xhKhChay(k)", 4)
# hạn gửi theo QĐ 5645 Mục VI.5
rep("Cơ quan dùng báo cáo này để lập Kế hoạch nâng cấp (Quý I năm sau).", "Kế hoạch nâng cấp của cơ quan được tạo tự động từ Phần 4; hạn gửi TTDLQG trước ngày 31/01 năm sau.")
rep("lập theo mẫu TTDLQG trong Quý I năm tiếp theo (Mục VI.5)", "gửi TTDLQG trước ngày 31/01 năm tiếp theo (QĐ 5645, Mục VI.5)")
# chỉ tạo kế hoạch khi báo cáo kết quả đã gửi cơ quan
rep("function xhmUseKh(rows,loading){let[v,setV]=(0,Y.useState)(0),", "function xhmUseKh(tat,loading){let bcSt=xhmLoad(`xhMttBaoCao_v1`,{}),rows=tat.filter(r=>r.gui&&xhBcRec(bcSt,r).trangThai===`DA_GUI`),[v,setV]=(0,Y.useState)(0),")
rep("lichSu:[{luc:xhmNow(),nguoi:`Hệ thống`,nd:`Tự tạo kế hoạch từ Phần IV – Đề xuất hành động của báo cáo kết quả kỳ ${r.ky.ma}`}]", "lichSu:[{luc:xhBcRec(bcSt,r).ngayGui||ptNow(),nguoi:`Hệ thống`,nd:`Tự tạo kế hoạch từ Phần 4 – Đề xuất hành động khi TTDLQG gửi báo cáo kết quả kỳ ${r.ky.ma}`}]")
s = s.replace("xhMttKeHoach_v5", "xhMttKeHoach_v6")
rep("Ux.success(`Đã gửi báo cáo kết quả và Đề xuất ưu tiên tới ${ten}.`)", "Ux.success(`Đã gửi báo cáo kết quả tới ${ten}. Kế hoạch nâng cấp của cơ quan đã được tạo tự động từ Phần 4.`)")
rep("body:`TTDLQG đã gửi báo cáo kết quả của ${ten} (${r.ky.ma}).`", "body:`TTDLQG đã gửi báo cáo kết quả của ${ten} (${r.ky.ma}). Kế hoạch nâng cấp đã được tạo tự động, cán bộ rà soát và trình lãnh đạo duyệt.`")
rep("sẽ gửi tới ${ten}.`,`Gửi cơ quan`", "sẽ gửi tới ${ten}. Hệ thống tự tạo Kế hoạch nâng cấp cho cơ quan từ bảng ở Phần 4.`,`Gửi cơ quan`")
cat("XHM_H(vT,{onClick:()=>nav(`/kiem-soat-va-danh-gia/xep-hang-muc-do-truong-thanh/ke-hoach-nang-cap`)},`Mở Kế hoạch nâng cấp`)", "))", "tt===`DA_GUI`?XHM_H(vT,{onClick:()=>nav(`/kiem-soat-va-danh-gia/xep-hang-muc-do-truong-thanh/ke-hoach-nang-cap`)},`Mở Kế hoạch nâng cấp`):XHM_H(`span`,{className:`text-xs text-gray-500`},`Kế hoạch nâng cấp của cơ quan được tạo tự động từ bảng này khi báo cáo được gửi cơ quan.`", 300)
# bỏ hộp thoại lập kế hoạch thủ công
cat("tao?XHM_H(Wx,{open:!0,title:`Lập kế hoạch nâng cấp`", "}\nlet canSua=", "null)", 3000)
rep(",[tao,setTao]=(0,Y.useState)(null)", "")
rep(",chua=rows.filter(r=>r.gui&&!ps.some(x=>x.phieuId===r.p.id));", ";")
# danh sách
cat("Mỗi cơ quan có kết quả đánh giá được hệ thống tự tạo", " Kết quả thực hiện được đối chiếu", "Kế hoạch được tạo tự động khi TTDLQG gửi báo cáo kết quả cho cơ quan, nội dung lấy từ Phần 4 – Đề xuất hành động của báo cáo. Cán bộ cơ quan chỉnh sửa nếu cần rồi trình lãnh đạo cơ quan duyệt; được duyệt thì kế hoạch tự chuyển tới cán bộ TTDLQG và khóa nội dung.", 700)
rep("xhmTile(`Đã nộp – đang thực hiện`,", "xhmTile(`Chờ lãnh đạo cơ quan duyệt`,cnt(`CHO_DUYET`),null,`#b45309`),xhmTile(`Đã gửi TTDLQG – đang thực hiện`,")
rep("xhmTile(`TTDLQG yêu cầu chỉnh sửa`,cnt(`YEU_CAU_SUA`),", "xhmTile(`Bị từ chối, cần chỉnh sửa`,cnt(`TU_CHOI`)+cnt(`YEU_CAU_SUA`),")
# chi tiết
rep("let canSua=me.coQuan&&XH_KH_SUA", "let canSua=me.cbBn&&XH_KH_SUA")
rep("laNhap=k.trangThai===`NHAP`,", "")
rep("pmNote=laNhap?`Kế hoạch chưa nộp nên chưa theo dõi tiến độ. Sau khi nộp,", "pmNote=!canTd?`Kế hoạch chưa gửi TTDLQG nên chưa theo dõi tiến độ. Sau khi gửi,")
rep("type:laNhap?`warning`:`info`", "type:!canTd?`warning`:`info`")
rep("baoC12=(k,subject,body)=>", "baoBn=(k,vt,subject,body)=>{for(let[u,x]of Object.entries(TKt))x.dv===k.donVi&&u.startsWith(vt)&&bao(k,{username:u,subject,body})},baoC12=(k,subject,body)=>")
cat("let conLai=allA.length-xong,nopLai=", "me.canBo&&k.trangThai===`DANG_THUC_HIEN`&&{l:`Yêu cầu chỉnh sửa`", r"""let conLai=allA.length-xong,lai=k.trangThai!==`NHAP`;act.push(...ptThaoTac([
canSua&&{l:lai?`Trình duyệt lại`:`Trình lãnh đạo duyệt`,k:`go`,ic:z=>XHM_H(rT,{size:z}),f:()=>{if(!k.hanhDong.length){Ux.error(`Kế hoạch chưa chọn mức cải thiện cho chỉ số nào.`);return}if(thieu.length){Ux.error(`Theo Mục VI.5, cần có hành động cho 3 chỉ số thấp nhất: ${thieu.map(t=>t.tc.ma).join(`, `)}.`);return}ptHoi(`Trình lãnh đạo duyệt kế hoạch?`,`Kế hoạch tạm khóa chỉnh sửa trong lúc chờ duyệt. Lãnh đạo ${k.tenDonVi} phê duyệt thì kế hoạch tự chuyển tới cán bộ TTDLQG.${vp.length?` Lưu ý ràng buộc liên chỉ số: ${vp.join(`; `)}.`:``}`,`Trình duyệt`,()=>{ghi(k.id,XH_KH_SUA,x=>({...x,truoc:x.trangThai,trangThai:`CHO_DUYET`,nguoiTrinh:me.role,tenTrinh:me.ten,ngayTrinh:ptNow()}),lai?`Trình lãnh đạo duyệt lại`:`Trình lãnh đạo duyệt`)&&(Ux.success(`Đã trình kế hoạch tới lãnh đạo ${k.tenDonVi}.`),baoBn(k,`bn.lanhdao.`,`Kế hoạch nâng cấp cần phê duyệt`,`${me.ten} đã trình kế hoạch ${k.id}.`))})}},
me.cbBn&&k.trangThai===`CHO_DUYET`&&(me.sa||k.nguoiTrinh===me.role)&&{l:`Rút lại`,ic:z=>XHM_H(uT,{size:z}),f:()=>ptHoi(`Rút lại kế hoạch?`,`Kế hoạch được mở khóa để chỉnh sửa và phải trình duyệt lại.`,`Rút lại`,()=>{ghi(k.id,[`CHO_DUYET`],x=>({...x,trangThai:x.truoc||`NHAP`}),`Rút lại kế hoạch đã trình`)&&Ux.success(`Đã rút lại kế hoạch.`)})},
me.ldBn&&k.trangThai===`CHO_DUYET`&&{l:`Từ chối`,k:`xoa`,ic:z=>XHM_H(_w,{size:z}),f:()=>setTra({k:`tc`,v:``})},
me.ldBn&&k.trangThai===`CHO_DUYET`&&{l:`Phê duyệt`,k:`ok`,ic:z=>XHM_H(hw,{size:z}),f:()=>setTra({k:`ok`,v:``})},
""", 3000)
cat("let traDlg=tra&&dlModal(", "let csCell=(ma,ten,sub)=>", r"""let TRA=tra&&{
tc:{t:`Từ chối kế hoạch`,ok:`Từ chối`,l:`Lý do từ chối`,rq:`Nhập lý do từ chối.`,phu:`Kế hoạch trả về cán bộ để sửa và trình duyệt lại.`,f:v=>{ghi(k.id,[`CHO_DUYET`],x=>({...x,trangThai:`TU_CHOI`,lyDoTuChoi:v,nguoiTuChoi:me.ten,ngayTuChoi:ptNow()}),`Lãnh đạo từ chối kế hoạch`,v)&&(Ux.success(`Đã từ chối và trả kế hoạch về cán bộ.`),baoBn(k,`bn.canbo.`,`Kế hoạch nâng cấp bị từ chối`,`${me.ten} đã từ chối kế hoạch ${k.id}. Lý do: ${ptGon(v)}`))}},
ok:{t:`Phê duyệt kế hoạch`,ok:`Phê duyệt`,l:`Ý kiến chỉ đạo`,phu:`Sau khi phê duyệt, kế hoạch tự chuyển tới cán bộ TTDLQG và khóa nội dung.`,f:v=>{ghi(k.id,[`CHO_DUYET`],x=>({...ptLog(x,me.ten,`Phê duyệt kế hoạch`,v||void 0),trangThai:`DANG_THUC_HIEN`,ngayNop:ptNow(),truoc:null,lyDoTuChoi:null,nguoiTuChoi:null,ngayTuChoi:null,lyDoTra:null,nguoiTra:null,ngayTra:null}),`Gửi kế hoạch tới TTDLQG (tự động sau khi lãnh đạo duyệt)`)&&(Ux.success(`Đã phê duyệt. Kế hoạch đã tự chuyển tới cán bộ TTDLQG.`),baoC12(k,`Đã nhận kế hoạch nâng cấp`,`Lãnh đạo ${k.tenDonVi} đã duyệt, kế hoạch ${k.id} đã gửi TTDLQG.`),baoBn(k,`bn.canbo.`,`Kế hoạch nâng cấp đã được phê duyệt`,`${me.ten} đã phê duyệt kế hoạch ${k.id}, hệ thống đã gửi TTDLQG.`))}},
yc:{t:`Yêu cầu chỉnh sửa kế hoạch`,ok:`Gửi yêu cầu`,l:`Lý do yêu cầu chỉnh sửa`,rq:`Nhập lý do yêu cầu chỉnh sửa.`,phu:`Cơ quan được mở khóa để sửa kế hoạch, sau đó phải trình lãnh đạo duyệt lại.`,f:v=>{ghi(k.id,[`DANG_THUC_HIEN`],x=>({...x,trangThai:`YEU_CAU_SUA`,lyDoTra:v,nguoiTra:me.ten,ngayTra:ptNow()}),`TTDLQG yêu cầu chỉnh sửa kế hoạch`,v)&&(Ux.success(`Đã gửi yêu cầu chỉnh sửa tới ${k.tenDonVi}.`),baoBn(k,`bn.`,`TTDLQG yêu cầu chỉnh sửa kế hoạch nâng cấp`,`Kế hoạch ${k.id} cần chỉnh sửa và trình duyệt lại. Lý do: ${ptGon(v)}`))}}}[tra.k];
let traDlg=tra&&dlModal(TRA.t,TRA.ok,()=>{let v=tra.v.trim();if(TRA.rq&&!v){setTra({...tra,loi:TRA.rq});return}setTra(null);TRA.f(v)},()=>setTra(null),XHM_H(`div`,{key:`i`,className:`pt-full`,style:{gridColumn:`1/-1`}},ptInfo([[`Kế hoạch`,k.id],[`Cơ quan`,k.tenDonVi],...(tra.k===`yc`?[[`Ngày gửi`,xhmDt(xhKhNgayNop(k))],[`Tiến độ chung`,`${td}%`]]:[[`Người trình`,`${k.tenTrinh} · ${xhmDt(k.ngayTrinh)}`],[`Chỉ số cải thiện`,`${cts.length} chỉ số, ${allA.length} hành động`]])])),ptO(TRA.l,!!TRA.rq,tra.loi,ptTa(tra,v=>setTra({...v,loi:null}),`v`,TRA.l),1,TRA.phu));
""", 3000)
rep("f:()=>setTra({v:``})", "f:()=>setTra({k:`yc`,v:``})")
open(P, "w", encoding="utf-8", newline="").write(s)
