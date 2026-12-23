# ĐÃ ÁP DỤNG 23/12/2026 (để tham khảo). Kế hoạch nâng cấp: khóa nội dung và thao tác theo trạng thái, vai trò. Chạy lại sẽ lỗi assert.
# Chạy từ gốc repo: python3 _handoff/scripts/mtt_kh_trang_thai/patch.py
import os
D = os.path.dirname(os.path.abspath(__file__))
P = os.path.abspath(os.path.join(D, "..", "..", "..", "index.html"))
s = open(P, encoding="utf-8", newline="").read()

def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)

# đăng xuất giữ kế hoạch và báo cáo (thay trước khi chèn kh.js)
assert s.count("localStorage.clear()") == 4
s = s.replace("localStorage.clear()", "xhXoaPhien()")
rep("\nfunction xhKhnPage(){", "\n" + open(os.path.join(D, "kh.js"), encoding="utf-8").read() + "function xhKhnPage(){")
rep("c:`blue`},HOAN_THANH:{t:`Hoàn thành`,c:`green`}};\nvar XHM_HD=", "c:`blue`},YEU_CAU_SUA:{t:`TTDLQG yêu cầu chỉnh sửa`,c:`red`},HOAN_THANH:{t:`Hoàn thành`,c:`green`}};\nvar XHM_HD=")
# kế hoạch bị yêu cầu chỉnh sửa vẫn theo dõi tiến độ như trước
rep("if(k.trangThai!==`DANG_THUC_HIEN`)return{st:L[0][0]", "if(!xhKhChay(k.trangThai))return{st:L[0][0]")
rep("du=k.trangThai===`DANG_THUC_HIEN`?", "du=xhKhChay(k.trangThai)?")
rep("tre=k.trangThai===`DANG_THUC_HIEN`&&", "tre=xhKhChay(k.trangThai)&&")
# ghi: đọc lại bản lưu, kiểm tra trạng thái trước khi ghi
a = s.index("upd=(id,f,ghi)=>save(ps.map(k=>k.id===id?")
b = s.index("let k=kid&&mine.find(", a)
assert b - a < 300
s = s[:a] + ("ghi=(id,tu,f,nd,ghiChu)=>{let all=xhmLoad(`xhMttKeHoach_v4`,[]),x=all.find(y=>y.id===id);if(!x||!tu.includes(x.trangThai)){Ux.error(`Trạng thái kế hoạch đã thay đổi, thao tác không được thực hiện.`);save(all);return!1}let n=f(x);save(all.map(y=>y.id===id?nd?ptLog(n,me.ten,nd,ghiChu):n:y));return!0},"
  "bao=(k,o)=>ptBao(store,me,{eventType:`mtt.ke-hoach-nang-cap`,link:`/kiem-soat-va-danh-gia/xep-hang-muc-do-truong-thanh/ke-hoach-nang-cap?kh=${k.id}`,...o}),"
  "baoC12=(k,subject,body)=>[`c12.taolap`,`c12.thamdinh`].forEach(username=>bao(k,{username,subject,body}));") + s[b:]
# hook phải chạy trước lệnh return sớm
rep("[ctTd,setCtTd]=(0,Y.useState)(null),kid=sp.get(`kh`);", "[ctTd,setCtTd]=(0,Y.useState)(null),me=xhKhQuyen(laBo),{store}=YC(),[tra,setTra]=(0,Y.useState)(null),kid=sp.get(`kh`);")
# danh sách
rep("cơ quan chỉnh sửa tại đây rồi nộp TTDLQG (không qua bước duyệt); TTDLQG theo dõi tiến độ.", "cơ quan chỉnh sửa tại đây rồi nộp TTDLQG (không qua bước duyệt). Kế hoạch đã nộp bị khóa, chỉ sửa được khi TTDLQG yêu cầu chỉnh sửa.")
rep("xhmTile(`Đã nộp – đang thực hiện`,cnt(`DANG_THUC_HIEN`),null,`#1d4ed8`),", "xhmTile(`Đã nộp – đang thực hiện`,cnt(`DANG_THUC_HIEN`),null,`#1d4ed8`),xhmTile(`TTDLQG yêu cầu chỉnh sửa`,cnt(`YEU_CAU_SUA`),null,`#dc2626`),")
# chi tiết: quyền sửa
rep("let canSua=k.trangThai!==`HOAN_THANH`,laNhap=k.trangThai===`NHAP`,canTd=k.trangThai===`DANG_THUC_HIEN`,", "let canSua=me.coQuan&&XH_KH_SUA.includes(k.trangThai),laNhap=k.trangThai===`NHAP`,canTd=xhKhChay(k.trangThai),")
rep("if((h?h.mucMucTieu:cur)===m)return;upd(k.id,x=>", "if(!canSua||(h?h.mucMucTieu:cur)===m)return;ghi(k.id,XH_KH_SUA,x=>")
rep("[`Người dùng hiện tại`,m>cur?`Chọn mức mục tiêu ${t.tc.ma}: ${cur} → ${m}`:`Bỏ cải thiện ${t.tc.ma}`])};", "m>cur?`Chọn mức mục tiêu ${t.tc.ma}: ${cur} → ${m}`:`Bỏ cải thiện ${t.tc.ma}`)};")
rep("setOv=(h,ma,f,v)=>upd(k.id,x=>", "setOv=(h,ma,f,v)=>canSua&&ghi(k.id,XH_KH_SUA,x=>")
rep("[f]:v}}})}),null),val=", "[f]:v}}})})),val=")
# nút thao tác
a = s.index("if(laNhap){act.push(XHM_H(hv,{key:`g`,type:`primary`,className:`xhm-btn-go`")
b = s.index("let csCell=(ma,ten,sub)=>", a)
assert b - a < 1700
s = s[:a] + r"""let conLai=allA.length-xong,nopLai=k.trangThai===`YEU_CAU_SUA`;act.push(...ptThaoTac([
canSua&&{l:nopLai?`Nộp lại TTDLQG`:`Nộp TTDLQG`,k:`go`,ic:z=>XHM_H(rT,{size:z}),f:()=>{if(!k.hanhDong.length){Ux.error(`Kế hoạch chưa chọn mức cải thiện cho chỉ số nào.`);return}if(thieu.length){Ux.error(`Theo Mục VI.5, cần có hành động cho 3 chỉ số thấp nhất: ${thieu.map(t=>t.tc.ma).join(`, `)}.`);return}ptHoi(nopLai?`Nộp lại kế hoạch tới TTDLQG?`:`Nộp kế hoạch tới TTDLQG?`,`Sau khi nộp, nội dung kế hoạch bị khóa. Chỉ sửa được khi TTDLQG yêu cầu chỉnh sửa.${vp.length?` Lưu ý ràng buộc liên chỉ số: ${vp.join(`; `)}.`:``}`,nopLai?`Nộp lại`:`Nộp kế hoạch`,()=>{ghi(k.id,XH_KH_SUA,x=>({...x,trangThai:`DANG_THUC_HIEN`,ngayNop:ptNow(),lyDoTra:null,nguoiTra:null,ngayTra:null}),nopLai?`Nộp kế hoạch đã chỉnh sửa tới TTDLQG`:`Nộp kế hoạch tới TTDLQG, bắt đầu thực hiện`)&&(Ux.success(`Đã nộp kế hoạch tới TTDLQG.`),baoC12(k,nopLai?`Kế hoạch nâng cấp đã nộp lại`:`Kế hoạch nâng cấp đã nộp`,`${k.tenDonVi} đã nộp ${nopLai?`lại `:``}kế hoạch ${k.id}.`))})}},
me.canBo&&k.trangThai===`DANG_THUC_HIEN`&&{l:`Yêu cầu chỉnh sửa`,ic:z=>XHM_H(uT,{size:z}),f:()=>setTra({v:``})},
me.coQuan&&k.trangThai===`DANG_THUC_HIEN`&&{l:`Báo cáo hoàn thành`,k:`ok`,ic:z=>XHM_H(dw,{size:z}),khoa:!allA.length?`Kế hoạch chưa có hành động`:conLai?`Còn ${conLai} hành động chưa hoàn thành`:null,f:()=>ptHoi(`Báo cáo hoàn thành kế hoạch?`,`Kế hoạch chuyển sang Hoàn thành và khóa vĩnh viễn, không chỉnh sửa hoặc mở lại được.`,`Báo cáo hoàn thành`,()=>{ghi(k.id,[`DANG_THUC_HIEN`],x=>({...x,trangThai:`HOAN_THANH`}),`Báo cáo hoàn thành kế hoạch`)&&(Ux.success(`Đã báo cáo hoàn thành.`),baoC12(k,`Kế hoạch nâng cấp đã hoàn thành`,`${k.tenDonVi} đã báo cáo hoàn thành kế hoạch ${k.id}.`))})}].filter(Boolean)));
let traDlg=tra&&dlModal(`Yêu cầu chỉnh sửa kế hoạch`,`Gửi yêu cầu`,()=>{let v=tra.v.trim();if(!v){setTra({...tra,loi:`Nhập lý do yêu cầu chỉnh sửa.`});return}setTra(null);if(!ghi(k.id,[`DANG_THUC_HIEN`],x=>({...x,trangThai:`YEU_CAU_SUA`,lyDoTra:v,nguoiTra:me.ten,ngayTra:ptNow()}),`Yêu cầu chỉnh sửa kế hoạch`,v))return;Ux.success(`Đã gửi yêu cầu chỉnh sửa tới ${k.tenDonVi}.`);for(let[u,x]of Object.entries(TKt))x.dv===k.donVi&&bao(k,{username:u,subject:`TTDLQG yêu cầu chỉnh sửa kế hoạch nâng cấp`,body:`Kế hoạch ${k.id} cần chỉnh sửa và nộp lại. Lý do: ${ptGon(v)}`})},()=>setTra(null),XHM_H(`div`,{key:`i`,className:`pt-full`,style:{gridColumn:`1/-1`}},ptInfo([[`Kế hoạch`,k.id],[`Cơ quan`,k.tenDonVi],[`Ngày nộp`,xhmDt(xhKhNgayNop(k))],[`Tiến độ chung`,`${td}%`]])),ptO(`Lý do yêu cầu chỉnh sửa`,1,tra.loi,ptTa(tra,v=>setTra({...v,loi:null}),`v`,`Lý do yêu cầu chỉnh sửa`),1,`Cơ quan được mở khóa để sửa kế hoạch và phải nộp lại.`));
""" + s[b:]
rep("kieu:`xem`,onBack:()=>setSp({}),actions:XHM_H(cx,{gap:8},act)},\nXHM_H(cx,{gap:8,align:`center`,style:{marginBottom:12}},xhmTag(XHM_TT,k.trangThai),XHM_H(`span`,{className:`text-sm text-gray-500`},`Mẫu kế hoạch theo hướng dẫn của TTDLQG (Mục VI.5) · hành động lấy từ Danh mục hành động cải thiện`)),", "kieu:`xem`,xhSt:xhmTag(XHM_TT,k.trangThai),onBack:()=>setSp({}),actions:XHM_H(cx,{gap:8,wrap:!0},act)},\nxhKhBao(k,me),")
# cảnh báo chỉ hiện cho người sửa được hoặc C12
rep("}):null,thieu.length?XHM_H(zf,", "}):null,(canSua||me.c12&&k.trangThai!==`HOAN_THANH`)&&thieu.length?XHM_H(zf,")
rep("}):null,vp.length?XHM_H(zf,", "}):null,(canSua||me.c12&&k.trangThai!==`HOAN_THANH`)&&vp.length?XHM_H(zf,")
rep("let dong=xhmDt(xhmNow()),pmNote=", "let dong=xhmDt(ptNow()),pmNote=")
a = s.index("children:xhmTable([{title:`Thời gian`,key:`l`,width:150,render:(e,t)=>xhmDt(t.l.luc)}")
b = s.index("}]})),(()=>{let x=ctTd&&", a)
assert b - a < 500
s = s[:a] + "children:ptLichSu(k)" + s[b:]
rep("}]})),(()=>{let x=ctTd&&", "}]})),traDlg,(()=>{let x=ctTd&&")
# sinh kế hoạch từ toàn bộ kết quả, không phụ thuộc tài khoản nào đăng nhập trước
rep("&&pKt(r.role,t,o)),bo:(await", "&&pKt(r.role,t,o)),phieuTat:c.filter(t=>e.some(e=>e.id===t.kyId&&e.doiTuong.includes(t.doiTuong))),bo:(await")
rep("phieu:a?.phieu??tLi,nhomTieuChi:", "phieu:a?.phieu??tLi,phieuTat:a?.phieuTat??tLi,nhomTieuChi:")
rep("let rows=(0,Y.useMemo)(()=>{if(o.loading)return[];let out=[];for(let p of o.phieu){if(p.loaiDanhGia!==RP.MTT)", "let tat=(0,Y.useMemo)(()=>{if(o.loading)return[];let out=[];for(let p of o.phieuTat){if(p.loaiDanhGia!==RP.MTT)")
rep("gui:p.trangThai===zP.DA_GUI})}return out},[o.loading,o.phieu]);", "gui:p.trangThai===zP.DA_GUI})}return out},[o.loading,o.phieuTat]),rows=(0,Y.useMemo)(()=>{let ids=new Set(o.phieu.map(p=>p.id));return tat.filter(r=>ids.has(r.p.id))},[tat,o.phieu]);")
rep("return{loading:o.loading,rows,tenNhom,laBo,o}}", "return{loading:o.loading,rows,tat,tenNhom,laBo,o}}")
rep("{loading,rows,tenNhom,laBo}=xhmUseData(),{ps,save}=xhmUseKh(rows,loading)", "{loading,rows,tat,tenNhom,laBo}=xhmUseData(),{ps,save}=xhmUseKh(tat,loading)")
rep("{loading,rows,tenNhom}=xhmUseData(),{ps}=xhmUseKh(rows,loading)", "{loading,rows,tat,tenNhom}=xhmUseData(),{ps}=xhmUseKh(tat,loading)")
# khóa lưu mới: dữ liệu mẫu sinh lại
s = s.replace("xhMttKeHoach_v4", "xhMttKeHoach_v5")
open(P, "w", encoding="utf-8", newline="").write(s)
