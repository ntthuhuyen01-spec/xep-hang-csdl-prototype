# ĐÃ ÁP DỤNG 23/12/2026 (để tham khảo). Báo cáo là do C12 lập gửi cơ quan: điều kiện trình chỉ theo báo cáo C12 đã tạo xong, không theo phiếu tự chấm. Chạy lại sẽ lỗi assert.
import os
D = os.path.dirname(os.path.abspath(__file__))
P = os.path.abspath(os.path.join(D, "..", "..", "..", "index.html"))
s = open(P, encoding="utf-8", newline="").read()

def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:90])
    s = s.replace(old, new)

# 1. Dữ liệu: có báo cáo cho mọi cơ quan trong kỳ (co = đã có số liệu chấm điểm); màn khác vẫn chỉ lấy cơ quan có số liệu
rep("function xhmUseData(){", "function xhmUseData(ca){")
rep("if(!d.daNhap)continue;let tcs=[]", "let tcs=[]")
rep("gui:p.trangThai===zP.DA_GUI})}return out}", "co:d.daNhap>0,gui:p.trangThai===zP.DA_GUI})}return out}")
rep("return tat.filter(r=>ids.has(r.p.id))},[tat,o.phieu])", "return tat.filter(r=>ids.has(r.p.id)&&(ca||r.co))},[tat,o.phieu,ca])")
# 2. Kế hoạch nâng cấp sinh cho mọi cơ quan nhận báo cáo
rep("for(let r of rows.filter(e=>e.gui).sort((a,b)=>a.nam-b.nam||", "for(let r of [...rows].sort((a,b)=>a.nam-b.nam||")
rep("rows=tat.filter(r=>r.gui&&xhBcRec(bcSt,r)", "rows=tat.filter(r=>xhBcRec(bcSt,r)")
rep("let thieu=rows.filter(r=>r.gui&&!ps.some(", "let thieu=rows.filter(r=>!ps.some(")
rep("{loading,rows,tat,tenNhom,laBo}=xhmUseData(),{ps,save}", "{loading,rows,tat,tenNhom,laBo}=xhmUseData(!0),{ps,save}")
# 3. Màn báo cáo: kỳ hiện khi đã có kết quả gửi về, trong kỳ có đủ mọi cơ quan
rep("{loading,rows,tenNhom,laBo,o}=xhmUseData(),", "{loading,rows,tat,tenNhom,laBo}=xhmUseData(!0),")
rep("gui=rows.filter(r=>r.gui),xem=laBo?", "kyCo=new Set(tat.filter(r=>r.gui).map(r=>r.ky.id)),bcs=rows.filter(r=>kyCo.has(r.ky.id)),gui=bcs.filter(r=>r.co),xem=laBo?")
rep("gui.filter(r=>xhBcRec(st,r).trangThai===`DA_GUI`):gui,", "bcs.filter(r=>xhBcRec(st,r).trangThai===`DA_GUI`):bcs,")
a = s.index("return{ky,ds,thieu:laBo?[]"); b = s.index("s:xhBcKyRec(st,ky),tv:xhmMed(")
assert 0 < b - a < 500
s = s[:a] + "return{ky,ds," + s[b:]
rep("s:xhBcKyRec(st,ky),tv:xhmMed(ds.map(", "s:xhBcKyRec(st,ky),tv:xhmMed(ds.filter(r=>r.co).map(")
rep("chua=(K,s=st)=>[...K.ds.filter(r=>!xhBcRec(s,r).xong).map(r=>r.ten),...K.thieu.map(x=>x.ten)],", "chua=(K,s=st)=>K.ds.filter(r=>!xhBcRec(s,r).xong).map(r=>r.ten),")
rep("let n=t.K.ds.length+t.K.thieu.length,x=", "let n=t.K.ds.length,x=")
rep(",sn:xhBcSoan(st,r)})),...K.thieu.map(x=>({key:x.p.id,ten:x.ten,ma:x.p.doiTuong,sn:`THIEU`,p:x.p}))],", ",sn:xhBcSoan(st,r)}))],")
rep("co=f=>(e,t)=>t.r?f(t.r):`—`;", "co=f=>(e,t)=>t.r.co?f(t.r):`—`;")
rep("render:(e,t)=>XHM_H(`div`,null,xhBcTag(XH_BCS[t.sn]),t.p?XHM_H(`div`,{className:`text-xs text-gray-500`,style:{marginTop:2}},`Phiếu tự chấm: ${BP[t.p.trangThai]||`—`}`):null)", "render:(e,t)=>xhBcTag(XH_BCS[t.sn])")
rep("title:`Thao tác`,key:`a`,width:110,align:`center`,render:co(r=>XHM_H(cx,{gap:2,justify:`center`},(0,Z.jsx)(rR,{action:tR.VIEW,tooltip:`Xem báo cáo`,onClick:()=>setSp({ky:K.ky.id,p:r.p.id})}),ptThaoTac(actsBc(r),`icon`)))", "title:`Thao tác`,key:`a`,width:110,align:`center`,render:(e,{r})=>XHM_H(cx,{gap:2,justify:`center`},(0,Z.jsx)(rR,{action:tR.VIEW,tooltip:`Xem báo cáo`,onClick:()=>setSp({ky:K.ky.id,p:r.p.id})}),ptThaoTac(actsBc(r),`icon`))")
# cơ quan chưa có số liệu chấm điểm: C12 vẫn soạn được báo cáo, điểm để trống
rep("xhmTile(`Điểm tổng`,`${XHM_F(d.tong)} / 5`),xhmTile(`Mức trưởng thành`,xhmMa(d.tong),MP(r.hm,d.tong),xhmMau(d.tong)),xhmTile(`Trung vị trong kỳ`,XHM_F(mk),`Chênh ${d.tong-mk>=0?`+`:``}${XHM_F(d.tong-mk)} · ${peers.length} cơ quan`),xhmTile(`Trung vị toàn quốc năm ${r.nam}`,XHM_F(mn),`Chênh ${d.tong-mn>=0?`+`:``}${XHM_F(d.tong-mn)}`),xhmTile(`Thứ hạng trong kỳ`,`${hang} / ${peers.length}`)",
    "...r.co?[xhmTile(`Điểm tổng`,`${XHM_F(d.tong)} / 5`),xhmTile(`Mức trưởng thành`,xhmMa(d.tong),MP(r.hm,d.tong),xhmMau(d.tong))]:[xhmTile(`Điểm tổng`,`—`,`Chưa có số liệu chấm điểm`),xhmTile(`Mức trưởng thành`,`—`)],xhmTile(`Trung vị trong kỳ`,XHM_F(mk),r.co?`Chênh ${d.tong-mk>=0?`+`:``}${XHM_F(d.tong-mk)} · ${peers.length} cơ quan`:`${peers.length} cơ quan`),xhmTile(`Trung vị toàn quốc năm ${r.nam}`,XHM_F(mn),r.co?`Chênh ${d.tong-mn>=0?`+`:``}${XHM_F(d.tong-mn)}`:null),xhmTile(`Thứ hạng trong kỳ`,r.co?`${hang} / ${peers.length}`:`—`)")
rep("`Chưa có chỉ số nổi trội.`", "r.co?`Chưa có chỉ số nổi trội.`:``")
rep("`Không có chỉ số dưới mức 2.`", "r.co?`Không có chỉ số dưới mức 2.`:``")
rep("`Duy trì kết quả, hướng tới Mức 5 (điểm ≥ 4,0).`),v=>upd(", "r.co?`Duy trì kết quả, hướng tới Mức 5 (điểm ≥ 4,0).`:``),v=>upd(")
rep("{locale:{emptyText:`Không còn chỉ số dưới mục tiêu.`}}", "{locale:{emptyText:r.co?`Không còn chỉ số dưới mục tiêu.`:`Chưa có số liệu chấm điểm.`}}")
# 4. Câu chữ: báo cáo do C12 lập
rep(",THIEU:{t:`Chưa có kết quả`,c:`default`}};", "};")
rep("DANG:{t:`Đang soạn`,", "DANG:{t:`Đang tạo`,")
rep("đang soạn, đã tạo xong, cần chỉnh sửa); mọi cơ quan trong kỳ có báo cáo đã tạo xong thì mới trình được.", "đang tạo, đã tạo xong, cần chỉnh sửa); C12 tạo xong báo cáo cho mọi cơ quan trong kỳ thì mới trình được, không phụ thuộc phiếu tự chấm.")
rep("/* K = {ky, ds: báo cáo của kỳ, thieu: cơ quan chưa có kết quả}.", "/* K = {ky, ds: báo cáo của kỳ}.")
rep("`Còn ${c} cơ quan chưa tạo xong báo cáo`", "`Còn ${c} báo cáo C12 chưa tạo xong`")
rep("`Chưa trình lãnh đạo duyệt được: còn ${chua.length} cơ quan chưa tạo xong báo cáo.`,chua.join(`, `)", "`Chưa trình lãnh đạo duyệt được: C12 còn ${chua.length} báo cáo chưa tạo xong.`,`Báo cáo gửi: ${chua.join(`, `)}`")
rep("`Tất cả báo cáo trong kỳ đã tạo xong, có thể trình Lãnh đạo C12 duyệt cả kỳ.`", "`C12 đã tạo xong tất cả báo cáo trong kỳ, có thể trình Lãnh đạo C12 duyệt cả kỳ.`")
rep("`Chọn kỳ đánh giá để xem báo cáo 5 phần và Đề xuất ưu tiên của từng cơ quan (Mục V.3.2, V.3.3)`", "laBo?`Báo cáo kết quả và Đề xuất ưu tiên do C12 gửi cơ quan (Mục V.3.2, V.3.3)`:`Báo cáo 5 phần và Đề xuất ưu tiên do C12 lập để gửi từng cơ quan (Mục V.3.2, V.3.3)`")
rep("· Danh sách báo cáo kết quả theo cơ quan`", "· Báo cáo kết quả do C12 lập để gửi từng cơ quan`")
rep("{title:`Báo cáo đã tạo xong`,key:`td`", "{title:`Báo cáo C12 đã tạo xong`,key:`td`")
rep("XHM_H(`b`,null,`${x}/${n} cơ quan`)", "XHM_H(`b`,null,`${x}/${n} báo cáo`)")
rep("ptTile(`Tất cả cơ quan`,all.length", "ptTile(`Tất cả báo cáo`,all.length")
rep("{title:`Cơ quan`,key:`cq`,render:(e,t)=>XHM_H(`div`,null,XHM_H(`div`,{style:{fontWeight:500}},t.ten)", "{title:`Cơ quan nhận báo cáo`,key:`cq`,render:(e,t)=>XHM_H(`div`,null,XHM_H(`div`,{style:{fontWeight:500}},t.ten)")
rep("...laBo?[]:[{title:`Báo cáo`,key:`sn`", "...laBo?[]:[{title:`Báo cáo của C12`,key:`sn`")
rep("title:`Báo cáo kết quả – ${r.ten}`,subtitle:`${r.ky.ma} · ${r.ky.ten}`", "title:`Báo cáo kết quả – ${r.ten}`,subtitle:laBo?`${r.ky.ma} · ${r.ky.ten}`:`${r.ky.ma} · C12 lập để gửi ${r.ten}`")
# 5. Trả dữ liệu mẫu phiếu tự chấm Đà Nẵng về như trước
rep("\"DV-DP-DN\":{trangThai:zP.DA_GUI,han:`2026-11-20`,soPhienBan:1,ngayGui:`2026-11-20T10:00:00`}", "\"DV-DP-DN\":{trangThai:zP.TU_CHOI,han:`2026-11-20`,lyDoTuChoi:`Kế hoạch cải thiện chưa có mốc thời gian và đơn vị chủ trì; đề nghị hoàn thiện Phần C.`}")
rep("if(doc(`xhBoSungDn`)===1)return;let id=", "if(doc(`xhBoSungDn`)!==1)return;let id=")
rep("e.trangThai===`phieu-tu-cham-rejected`)&&ghi(`data:m05-phieu`", "e.trangThai===`phieu-tu-cham-submitted`)&&ghi(`data:m05-phieu`")
rep("ghi(`xhBoSungDn`,1)}", "ghi(`xhBoSungDn`,2)}")
open(P, "w", encoding="utf-8", newline="").write(s)
