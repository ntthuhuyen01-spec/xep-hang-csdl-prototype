"""23/12/2026: thêm trường "Đơn vị của người yêu cầu" (donViYC) vào Yêu cầu phân tích.
Sửa cả index.html và pt.js. ĐÃ ÁP DỤNG, chạy lại sẽ lỗi assert."""
import os
D = os.path.dirname(os.path.abspath(__file__))
SUA = [
    ("function ptYcForm({x,dm,onLuu,onHuy}){",
     "/* Yêu cầu lưu trước khi có trường đơn vị: yêu cầu mẫu của Lãnh đạo C12 lấy đơn vị C12 */\n"
     "function ptDvYc(x){return x.donViYC||(x.lanhDao===`Phạm Quốc Bảo`?`BCA_C12`:``)}\n"
     "/* Đơn vị trong danh mục dùng chung, nhóm theo đơn vị cấp trên */\n"
     "function ptNhomDv(dm){return dm.donViDung.filter(d=>!d.capTren).map(g=>({label:g.ten,options:[g,...dm.donViDung.filter(d=>d.capTren===g.ma)].map(d=>({value:d.ma,label:d.ten}))}))}\n"
     "function ptYcForm({x,dm,onLuu,onHuy}){"),
    ("lanhDao:x.lanhDao,ngayYC:x.ngayYC,tep:x.tep||[]", "lanhDao:x.lanhDao,donViYC:ptDvYc(x),ngayYC:x.ngayYC,tep:x.tep||[]"),
    ("lanhDao:gon(`lanhDao`)?null:`Nhập lãnh đạo yêu cầu.`,",
     "lanhDao:gon(`lanhDao`)?null:`Nhập lãnh đạo yêu cầu.`,donViYC:f.donViYC?null:`Chọn đơn vị của người yêu cầu.`,"),
    ("lanhDao:gon(`lanhDao`),ngayYC:f.ngayYC", "lanhDao:gon(`lanhDao`),donViYC:f.donViYC,ngayYC:f.ngayYC"),
    ("ptO(`Ngày yêu cầu`,1,",
     "ptO(`Đơn vị của người yêu cầu`,1,e(`donViYC`),(0,Z.jsx)(Kg,{\"aria-label\":`Đơn vị của người yêu cầu`,showSearch:!0,optionFilterProp:`label`,value:dm.donVi.length&&f.donViYC||void 0,placeholder:`Chọn đơn vị`,style:{width:`100%`},options:ptNhomDv(dm),labelRender:o=>o.label??dm.tenDv(o.value),onChange:v=>setF({...f,donViYC:v})})),\n"
     "ptO(`Ngày yêu cầu`,1,"),
    ("[`Lãnh đạo yêu cầu`,r.lanhDao],", "[`Lãnh đạo yêu cầu`,r.lanhDao],[`Đơn vị của người yêu cầu`,ptDvYc(r)?dm.tenDv(ptDvYc(r)):`—`],"),
]
for p in (os.path.join(D, "pt.js"), os.path.join(D, "../../../index.html")):
    s = open(p, encoding="utf-8", newline="").read()
    for a, b in SUA:
        assert s.count(a) == 1, (p, a, s.count(a))
        s = s.replace(a, b)
    open(p, "w", encoding="utf-8", newline="").write(s)
print("OK")
