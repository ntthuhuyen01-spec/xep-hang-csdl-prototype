P='/home/user/xep-hang-csdl-prototype/index.html'
s=open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    k=s.count(o); assert k==c,(k,o[:90]); s=s.replace(o,n)
rep("ed?dlKqForm(ed,setEd,ky,v=>{let n=Math.max(",
    "ed?dlKqForm(ed,setEd,ky,v=>{let dup=kq.find(x=>x.nguon===`DV`&&x.loaiBC!==`SKKN`&&x.coQuan===me.cq&&x.kyId===v.kyId);if(dup){Ux.error(`${me.cq} đã có báo cáo ${dup.id} trong kỳ này. Mỗi đơn vị chỉ lập một báo cáo cho mỗi kỳ — mở báo cáo đó để sửa.`);return}let n=Math.max(")
rep("let xs=kq.filter(x=>x.kyId===kyId&&x.coQuan===c&&x.trangThai===`DA_TIEP_NHAN`),tcs=",
    "let dv=x=>x.nguon===`DV`&&x.loaiBC!==`SKKN`,xs=kq.filter(x=>dv(x)&&x.kyId===kyId&&x.coQuan===c&&x.trangThai===`DA_TIEP_NHAN`),tcs=")
rep("soKQ:kq.filter(x=>x.kyId===kyId&&x.coQuan===c&&x.trangThai!==`NHAP`&&x.trangThai!==`CHO_DUYET`).length",
    "soKQ:kq.filter(x=>dv(x)&&x.kyId===kyId&&x.coQuan===c&&x.trangThai!==`NHAP`&&x.trangThai!==`CHO_DUYET`).length")
# rename columns in tong hop
rep("{title:`Số kết quả`,key:`s`,align:`center`,render:(e,t)=>t.soKQ},{title:`Đã tiếp nhận`,key:`n`,align:`center`,render:(e,t)=>t.soTN},",
    "{title:`Báo cáo`,key:`s`,align:`center`,render:(e,t)=>t.soKQ?(t.soTN?DL_H(vC,{color:`green`},`Đã tiếp nhận`):DL_H(vC,{color:`blue`},`Chờ tiếp nhận`)):DL_H(vC,null,`Chưa gửi`)},")
open(P,'w',encoding='utf-8').write(s); print('ok')
