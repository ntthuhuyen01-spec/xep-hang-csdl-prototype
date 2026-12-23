"""23/12/2026: bảng Yêu cầu phân tích thêm cột "Người yêu cầu", "Đơn vị của người yêu cầu".
Sửa cả index.html và pt.js. ĐÃ ÁP DỤNG, chạy lại sẽ lỗi assert."""
import os
D = os.path.dirname(os.path.abspath(__file__))
COT = ("{title:`Người yêu cầu`,key:`ld`,width:160,sorter:(a,b)=>a.lanhDao.localeCompare(b.lanhDao,`vi`),"
       "render:(e,t)=>DL_H(`div`,{className:`pt-wrap`},t.lanhDao)},"
       "{title:`Đơn vị của người yêu cầu`,key:`dv`,width:220,sorter:(a,b)=>dm.tenDv(ptDvYc(a)).localeCompare(dm.tenDv(ptDvYc(b)),`vi`),"
       "render:(e,t)=>DL_H(`div`,{className:`pt-wrap`},ptDvYc(t)?dm.tenDv(ptDvYc(t)):`—`)},")
SUA = [
    ("`${t.lanhDao} · ${dlDt(t.ngayYC)}`))},{title:`Trạng thái`", "`Ngày yêu cầu: ${dlDt(t.ngayYC)}`))}," + COT + "{title:`Trạng thái`"),
    ("ptKhongDau(`${x.id} ${x.noiDung}`)", "ptKhongDau(`${x.id} ${x.noiDung} ${x.lanhDao} ${ptDvYc(x)?dm.tenDv(ptDvYc(x)):``}`)"),
    ("ptTim(q,setQ,`Tìm theo mã, nội dung`", "ptTim(q,setQ,`Tìm theo mã, nội dung, người yêu cầu, đơn vị`"),
]
for p in (os.path.join(D, "pt.js"), os.path.join(D, "../../../index.html")):
    s = open(p, encoding="utf-8", newline="").read()
    for a, b in SUA:
        assert s.count(a) == 1, (p, a, s.count(a))
        s = s.replace(a, b)
    open(p, "w", encoding="utf-8", newline="").write(s)
print("OK")
