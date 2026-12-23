"""23/12/2026: bộ, ngành chia sẻ kết quả chỉ có hình thức "Trong hệ thống"; C12 giữ đủ lựa chọn.
Sửa cả index.html và pt.js. ĐÃ ÁP DỤNG, chạy lại sẽ lỗi assert."""
import os
D = os.path.dirname(os.path.abspath(__file__))
A = "ptO(`Hình thức`,1,e(`hinhThuc`),(0,Z.jsx)(Kg,{"
B = "ptO(`Hình thức`,qu.c12,e(`hinhThuc`),!qu.c12?(0,Z.jsx)(Cx,{\"aria-label\":`Hình thức`,value:PT_HINHTHUC[0],disabled:!0,style:{color:`#374151`}}):(0,Z.jsx)(Kg,{"
for p in (os.path.join(D, "pt.js"), os.path.join(D, "../../../index.html")):
    s = open(p, encoding="utf-8", newline="").read()
    assert s.count(A) == 1, (p, s.count(A))
    open(p, "w", encoding="utf-8", newline="").write(s.replace(A, B))
print("OK")
