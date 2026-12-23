"""23/12/2026: lãnh đạo bộ, ngành chia sẻ kết quả: Đơn vị nhận bắt buộc (cơ quan mình hoặc đơn vị con),
Tài khoản nhận không bắt buộc, chỉ gồm tài khoản thuộc đơn vị đã chọn.
Sửa cả index.html và pt.js. ĐÃ ÁP DỤNG, chạy lại sẽ lỗi assert."""
import os
D = os.path.dirname(os.path.abspath(__file__))
SUA = [
    ("nhom=qu.c12?ptNhomDv(dm,PT_DV_C12):conDv.map(d=>({value:d.code,label:d.name})),",
     "dvChon=qu.c12?[]:[qu.dv,...conDv],nhom=qu.c12?ptNhomDv(dm,PT_DV_C12):dvChon.map(d=>({value:d.code,label:d.name})),"),
    # tài khoản lãnh đạo đã xem được theo đơn vị nên không liệt kê lại
    ("nhomTk=qu.c12?[]:[qu.dv,...conDv].map(d=>({label:d.name,options:dm.tk.filter(u=>u.organizationUnitId===d.id&&u.username!==me.role)",
     "nhomCua=ds=>dvChon.filter(d=>ds.includes(d.code)).map(d=>({label:d.name,options:dm.tk.filter(u=>u.organizationUnitId===d.id&&u.username!==me.role&&!(u.roleIds??[]).includes(PT_VT_LD_BN))"),
    ("label:`${dm.tenTk(u)} (${u.username})`}))})).filter(g=>g.options.length),\nloi={donVi:f.donVi.length||f.taiKhoan.length?null:qu.c12?`Chọn đơn vị nhận.`:`Chọn đơn vị nhận hoặc tài khoản nhận.`,",
     "label:`${dm.tenTk(u)} (${u.username})`}))})).filter(g=>g.options.length),nhomTk=nhomCua(f.donVi),chiMinh=!qu.c12&&f.donVi.length===1&&f.donVi[0]===qu.dv.code,\n"
     "loi={donVi:f.donVi.length?null:`Chọn đơn vị nhận.`,taiKhoan:chiMinh&&!f.taiKhoan.length?nhomTk.length?`Lãnh đạo cơ quan đã xem được kết quả, chọn tài khoản nhận.`:`Cơ quan không có tài khoản khác, chọn thêm đơn vị nhận.`:null,"),
    ("onLuu({...f,canCu:cc})}},DL_H(`div`,{className:`dl-form`},\nptO(`Đơn vị nhận`,!f.taiKhoan.length,e(`donVi`),ptChonNhieu(`Đơn vị nhận`,f.donVi,v=>setF({...f,donVi:v}),nhom,nhom.length?`Chọn đơn vị nhận`:`Cơ quan không có đơn vị con`,!nhom.length,!0),",
     "onLuu({...f,donVi:f.donVi.filter(m=>m!==qu.dv?.code),canCu:cc})}},DL_H(`div`,{className:`dl-form`},\nptO(`Đơn vị nhận`,1,e(`donVi`),ptChonNhieu(`Đơn vị nhận`,f.donVi,v=>{let con=nhomCua(v).flatMap(g=>g.options.map(o=>o.value));setF({...f,donVi:v,taiKhoan:f.taiKhoan.filter(t=>con.includes(t))})},nhom,`Chọn đơn vị nhận`,!1,!0),"),
    ("ptO(`Tài khoản nhận`,0,null,", "ptO(`Tài khoản nhận`,0,e(`taiKhoan`),"),
    ("nhomTk,`Chọn tài khoản cụ thể`,!nhomTk.length),0,`Tài khoản thuộc cơ quan mình hoặc đơn vị con. Người nhận chỉ xem, không chia sẻ tiếp.`)",
     "nhomTk,f.donVi.length?nhomTk.length?`Chọn tài khoản cụ thể`:`Đơn vị không có tài khoản khác`:`Chọn đơn vị nhận trước`,!nhomTk.length),0,`Tài khoản khác thuộc đơn vị đã chọn. Người nhận chỉ xem, không chia sẻ tiếp.`)"),
]
for p in (os.path.join(D, "pt.js"), os.path.join(D, "../../../index.html")):
    s = open(p, encoding="utf-8", newline="").read()
    for a, b in SUA:
        assert s.count(a) == 1, (p, s.count(a), a[:120])
        s = s.replace(a, b)
    open(p, "w", encoding="utf-8", newline="").write(s)
print("OK")
