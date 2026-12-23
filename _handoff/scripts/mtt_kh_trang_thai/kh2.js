/* ===== Kế hoạch nâng cấp: trạng thái và quyền thao tác (23/12/2026, bản 2) =====
   Tự tạo (Nháp) khi C12 gửi báo cáo kết quả cho cơ quan → cán bộ cơ quan sửa, trình → lãnh đạo cơ quan duyệt → tự chuyển cán bộ C12, đang thực hiện → Hoàn thành.
   Lãnh đạo từ chối (kèm lý do) hoặc C12 yêu cầu chỉnh sửa (kèm lý do): cán bộ sửa rồi trình duyệt lại. C12 không duyệt. */
var XH_KH_SUA=[`NHAP`,`TU_CHOI`,`YEU_CAU_SUA`];
/* kế hoạch đã từng gửi C12 thì vẫn theo dõi tiến độ trong lúc sửa và chờ duyệt lại */
function xhKhChay(k){return k.trangThai===`DANG_THUC_HIEN`||[`YEU_CAU_SUA`,`CHO_DUYET`,`TU_CHOI`].includes(k.trangThai)&&!!xhKhNgayNop(k)}
function xhKhQuyen(laBo){let s=ptSess(),c12=/^c12\./.test(s.role);return{...s,coQuan:s.sa||laBo,cbBn:s.sa||laBo&&/^bn\.canbo\./.test(s.role),ldBn:s.sa||laBo&&/^bn\.lanhdao\./.test(s.role),c12:s.sa||c12,canBo:s.sa||s.role===`c12.taolap`||s.role===`c12.thamdinh`}}
function xhKhNgayNop(k){return k.ngayNop||[...(k.lichSu||[])].reverse().find(l=>/^(Nộp|Gửi) kế hoạch/.test(l.nd))?.luc}
function xhKhBuoc(k){let tt=k.trangThai,ds=[`NHAP`,`CHO_DUYET`,`DANG_THUC_HIEN`,`HOAN_THANH`],i=tt===`TU_CHOI`?1:tt===`YEU_CAU_SUA`?2:ds.indexOf(tt),tc=tt===`TU_CHOI`||tt===`YEU_CAU_SUA`;if(tc)ds[i]=tt;return XHM_H(`div`,{className:`pt-steps`,"aria-label":`Tiến trình kế hoạch`},ds.map((x,j)=>{let s=j<i||j===i&&i===3?`xong`:j===i?tc?`tc`:`dang`:`cho`;return XHM_H(`div`,{key:x,className:`pt-step is-${s}`},XHM_H(`span`,{className:`pt-step-n`},s===`xong`?XHM_H(dw,{size:14}):s===`tc`?XHM_H(_w,{size:14}):j+1),XHM_H(`span`,null,XHM_TT[x].t))}))}
function xhKhBao(k,me){let tt=k.trangThai,nop=xhKhNgayNop(k),luc=nop?` lúc ${xhmDt(nop)}`:``,yc=k.lyDoTra?`TTDLQG yêu cầu chỉnh sửa: ${k.lyDoTra}`:null,han=nop?null:`Hạn gửi TTDLQG: trước ngày 31/01/${k.nam} (QĐ 5645, Mục VI.5).`,ngoai=!me.coQuan,
[ty,ti,de]=tt===`HOAN_THANH`?[`success`,`Kế hoạch đã hoàn thành và khóa toàn bộ nội dung.`]:
tt===`DANG_THUC_HIEN`?[`info`,`Kế hoạch của ${k.tenDonVi} đã gửi TTDLQG${luc}. Nội dung đã khóa, không chỉnh sửa được.`,me.canBo?`Nếu kế hoạch cần điều chỉnh, bấm Yêu cầu chỉnh sửa và nêu lý do. Cơ quan sửa xong phải trình lãnh đạo duyệt lại.`:me.coQuan?`Chỉ chỉnh sửa được khi TTDLQG gửi yêu cầu chỉnh sửa.`:null]:
tt===`YEU_CAU_SUA`?[`error`,`${k.nguoiTra} (TTDLQG) đã yêu cầu chỉnh sửa lúc ${xhmDt(k.ngayTra)}. ${ngoai?`Đang chờ ${k.tenDonVi} chỉnh sửa và gửi lại.`:`Cán bộ chỉnh sửa kế hoạch rồi trình lãnh đạo duyệt lại.`}`,`Lý do: ${k.lyDoTra}`]:
ngoai?[`warning`,`${k.tenDonVi} đang hoàn thiện kế hoạch, chưa gửi ${nop?`lại `:``}TTDLQG.`,yc||han]:
tt===`CHO_DUYET`?[`warning`,`${k.tenTrinh} đã trình lúc ${xhmDt(k.ngayTrinh)}, đang chờ lãnh đạo cơ quan phê duyệt. Nội dung tạm khóa chỉnh sửa; được duyệt thì tự chuyển tới cán bộ TTDLQG.`,yc||han]:
tt===`TU_CHOI`?[`error`,`${k.nguoiTuChoi} đã từ chối lúc ${xhmDt(k.ngayTuChoi)}. Cán bộ chỉnh sửa rồi trình duyệt lại.`,`Lý do từ chối: ${k.lyDoTuChoi}`]:
[`warning`,`Kế hoạch được tạo tự động từ bảng đề xuất hành động trong báo cáo kết quả của TTDLQG. Cán bộ chỉnh sửa nếu cần rồi trình lãnh đạo duyệt.`,han];
return XHM_H(Y.Fragment,null,xhmBox(null,xhKhBuoc(k)),XHM_H(zf,{type:ty,showIcon:!0,style:{marginBottom:12},title:ti,description:de||void 0}))}
