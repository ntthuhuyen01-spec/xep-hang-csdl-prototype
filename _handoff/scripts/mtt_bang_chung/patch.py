"""Đã áp dụng 23/12/2026, chỉ để tham khảo. Hiện tệp bằng chứng của đơn vị ở mọi bảng điểm MTT sau bước nộp phiếu."""
import os
D=os.path.dirname(os.path.abspath(__file__)); F=os.path.join(D,'..','..','..','index.html')
s=open(F,encoding='utf8',newline='').read()
def r(old,new,n=1):
    global s
    assert s.count(old)==n,(s.count(old),old[:120]); s=s.replace(old,new)
J='(0,Z.jsx)'
r('function xhThTep({ds,r,g}){',open(os.path.join(D,'bc.js'),encoding='utf8').read()+'function xhThTep({ds,r,g}){')
# xhBcList: cho truyền thông tin đơn vị; xem trước không kèm tên phiên bản
r('function xhBcList({ds,tc,mtt,none}){','function xhBcList({ds,tc,mtt,none,meta}){')
r('window.xhBcPv&&window.xhBcPv(b,xhBcMeta(tc,b,mtt))','window.xhBcPv&&window.xhBcPv(b,{...xhBcMeta(tc,b,mtt),...meta})')
r('.map(x=>x.textContent).join(``).trim():``,dv=','.map(x=>x.textContent).join(``).replace(/ — Phiên bản \\d+.*$/,``).trim():``,dv=')
r('tieuChi:`${r.cs} — ${r.tenCs}`,doiTuong:g.doiTuong,donVi:g.boNganh,loai:`Bằng chứng giải trình`}','tieuChi:[r.cs,r.tenCs].filter(Boolean).join(` — `),doiTuong:g.doiTuong,donVi:g.boNganh,loai:r.loai&&!r.dx&&r.ma===`VB`?r.loai:`Bằng chứng giải trình`}')
# 1. Tự chấm, lãnh đạo duyệt, các màn phiên bản phiếu
r('req?` Thiếu bằng chứng`:` Chưa có bằng chứng`]})]})]})}\nfunction xhXd','req?` Thiếu bằng chứng`:` Chưa có bằng chứng`]})]}),bn>0&&J(xhBcList,{ds:e.phieu.bangChung.filter(x=>x.tieuChiId===tc.id),tc,mtt:!0})]})}\nfunction xhXd')
# 2. Giải trình kết quả theo yêu cầu
r('function AVi({kyId:e,itemId:t}){let xhOwn=xhOwnMtt(),','function AVi({kyId:e,itemId:t}){let xhOwn=xhOwnMtt(),nop=xhBcNop(),')
r('return(0,Z.jsx)(Z3,{scr:`SCR-126`,title:n6,message:`Không tìm thấy đối tượng giải trình`,backTo:`${e6}/${e}`});let b=','return(0,Z.jsx)(Z3,{scr:`SCR-126`,title:n6,message:`Không tìm thấy đối tượng giải trình`,backTo:`${e6}/${e}`});let ng=nop.cua({kyXH:kq.data?.kyXepHangId,tenKy:kq.data?.ten,ten:y.doiTuong}),b=')
r('width:300,render:(v,t)=>(0,Z.jsx)(xhCsCell,{ma:t.ma,ten:v})}','width:340,render:(v,t)=>(0,Z.jsxs)(Z.Fragment,{children:[(0,Z.jsx)(xhCsCell,{ma:t.ma,ten:v}),(0,Z.jsx)(xhBcDong,{nop,ng,ma:t.ma,muc:t.tuCham})]})}')
r('{title:`Bằng chứng`,dataIndex:`bangChung`,width:180,render:(e,t)=>QI(t)&&t.bangChung.length?(0,Z.jsx)(cx,{vertical:!0,gap:2,children:t.bangChung.map(e=>(0,Z.jsx)(LC.Text,{style:{fontSize:12},children:e},e))}):`—`}','{title:`Bằng chứng giải trình`,dataIndex:`bangChung`,width:200,render:(e,t)=>QI(t)&&t.bangChung.length?(0,Z.jsx)(xhThTep,{ds:t.bangChung,r:{...t,cs:nop.tc(t.ma)?.ma??t.ma,tenCs:nop.tc(t.ma)?.ten??t.ten},g:y}):`—`}')
r('!x&&y.vanBanKy&&(0,Z.jsxs)(LC.Text,{children:[`Văn bản khiếu nại đã ký số: `,y.vanBanKy]})','!x&&y.vanBanKy&&(0,Z.jsx)(xhVbKn,{g:y})')
r('children:(0,Z.jsx)(xhCsCell,{ma:rw.ma,ten:rw.ten})}),','children:[(0,Z.jsx)(xhCsCell,{ma:rw.ma,ten:rw.ten}),(0,Z.jsx)(xhBcDong,{nop,ng,ma:rw.ma,muc:rw.tuCham})]}),')
r('(0,Z.jsx)(`div`,{className:`xh-gt-hd`','(0,Z.jsxs)(`div`,{className:`xh-gt-hd`')
# 3. Tổng hợp kết quả giải trình: 2 bảng điểm và hộp chi tiết chỉ số
r('function LVi({kyId:e,itemId:t}){let{can:n,','function LVi({kyId:e,itemId:t}){let nop=xhBcNop(),{can:n,')
r('let cau=kys.find(x=>x.id===u.data?.kyXepHangId),','let ng=nop.cua({kyXH:u.data?.kyXepHangId,tenKy:u.data?.ten,ten:g.doiTuong}),cau=kys.find(x=>x.id===u.data?.kyXepHangId),')
r('function xhThBang({ds,tomTat,g,sua,dat,xem}){','function xhThBang({ds,tomTat,g,sua,dat,xem,nop,ng}){')
r('title:t.moTa,children:t.moTa})]})]})},','title:t.moTa,children:t.moTa}),(0,Z.jsx)(xhBcDong,{nop,ng,ma:t.ma,muc:t.tuCham})]})]})},')
r('(0,Z.jsx)(xhThBang,{ds,tomTat:!0,g,','(0,Z.jsx)(xhThBang,{nop,ng,ds,tomTat:!0,g,')
r('(0,Z.jsx)(xhThBang,{ds,g,xem','(0,Z.jsx)(xhThBang,{nop,ng,ds,g,xem')
r('function xhThCt({r,g,dong}){','function xhThCt({r,g,dong,nop,ng}){')
r('F(`Mức tự chấm`,M(r.tuCham))]}','F(`Mức tự chấm`,M(r.tuCham)),F(`Bằng chứng đính kèm`,(0,Z.jsx)(xhBcDong,{nop,ng,ma:r.ma,muc:r.tuCham}))]}')
r('(0,Z.jsx)(xhThCt,{r:','(0,Z.jsx)(xhThCt,{nop,ng,r:')
r('g.vanBanKy&&(0,Z.jsxs)(LC.Text,{children:[`Văn bản khiếu nại đã ký số: `,g.vanBanKy]})','g.vanBanKy&&(0,Z.jsx)(xhVbKn,{g})')
# 4. Hội đồng thẩm định: danh sách đơn vị và hiệu chỉnh điểm
r('function JVi({phienId:e,che:t}){let n=Oe(),','function JVi({phienId:e,che:t}){let nop=xhBcNop(),[bcD,setBcD]=(0,Y.useState)(null),n=Oe(),')
r('{title:`Khiếu nại`,dataIndex:`khieuNai`,render:e=>xQt[e]},{title:`Điểm Hội đồng`','{title:`Khiếu nại`,dataIndex:`khieuNai`,render:e=>xQt[e]},{title:`Bằng chứng`,key:`bc`,width:150,align:`center`,render:(e,t)=>(0,Z.jsx)(hv,{size:`small`,icon:(0,Z.jsx)(qw,{size:13}),"aria-label":`Xem bằng chứng ${t.donVi}`,onClick:()=>setBcD(t),children:`Xem bằng chứng`})},{title:`Điểm Hội đồng`')
r('(0,Z.jsx)(P7,{overlay:u,scr:`SCR-133`,title:`Không thông qua`','bcD&&(0,Z.jsx)(xhHdBc,{d:bcD,v,nop,dong:()=>setBcD(null)}),(0,Z.jsx)(P7,{overlay:u,scr:`SCR-133`,title:`Không thông qua`')
# 5. Xếp loại và công bố
r('function SVi({kyId:e,dtId:t}){let n=Oe(),','function SVi({kyId:e,dtId:t}){let nop=xhBcNop(),n=Oe(),')
r('let d=l.loai===`XH_CSDL`,f=iL(l.loai,u),p=','let d=l.loai===`XH_CSDL`,ng=d?null:nop.cua({tenKy:l.ten,ten:u.doiTuong}),f=iL(l.loai,u),p=')
r('render:(e,t)=>d?e:(0,Z.jsx)(xhCsCell,{ma:t.ma,ten:e})}','render:(e,t)=>d?e:(0,Z.jsxs)(Z.Fragment,{children:[(0,Z.jsx)(xhCsCell,{ma:t.ma,ten:e}),(0,Z.jsx)(xhBcDong,{nop,ng,ma:t.ma,muc:t.tuCham})]})}')
# 6. Báo cáo kết quả theo cơ quan, bảng 16 chỉ số
r('{title:`Chỉ số`,key:`ten`,render:(e,t)=>t.t.tc.ten},{title:`Nhóm`','{title:`Chỉ số`,key:`ten`,render:(e,t)=>XHM_H(`div`,null,t.t.tc.ten,pF(r.p)&&XHM_H(xhBcList,{ds:(pF(r.p).bangChung??[]).filter(b=>b.tieuChiId===t.t.tc.id),tc:t.t.tc,mtt:!0,none:!0,meta:{doiTuong:r.ten,donVi:r.ten}}))},{title:`Nhóm`')
r('.xh-bcl.is-empty{','.xh-bcl.is-m0{font-size:12px;color:#64748b}.xh-bcl.is-empty{')
open(F,'w',encoding='utf8',newline='').write(s); print('ok')
