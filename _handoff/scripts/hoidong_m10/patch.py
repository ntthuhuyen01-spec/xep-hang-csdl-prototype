import sys
P='/tmp/xep-hang-csdl-prototype/index.html'
s=open(P,encoding='utf-8').read()
def rep(old,new,cnt=1):
    global s
    c=s.count(old); assert c==cnt,(c,old[:120]); s=s.replace(old,new)
helpers=open('/tmp/xep-hang-csdl-prototype/_handoff/scripts/hoidong_m10/hd_helpers.js').read().strip()
form=open('/tmp/xep-hang-csdl-prototype/_handoff/scripts/hoidong_m10/hd_form.js').read().strip()
lst=open('/tmp/xep-hang-csdl-prototype/_handoff/scripts/hoidong_m10/hd_list.js').read().strip()

# 0. migration: reseed m10-phien if old shape
rep('<script type="module" crossorigin>try{','<script type="module" crossorigin>try{let v=localStorage.getItem(`poc:xhcsdl:data:m10-phien`);v&&!/"thanhVien"/.test(v)&&localStorage.removeItem(`poc:xhcsdl:data:m10-phien`)}catch(e){}\ntry{')
# 1. seed
rep('"m10-phien":U$t','"m10-phien":xhHdSeed(U$t)')
# 2. permissions
rep('...[`hoi-dong`,`leader-c12`,`quan-tri`].map(e=>({role:e,action:`HoiDong.read`,statuses:`*`})),',
    '...[`hoi-dong`,`leader-c12`,`quan-tri`,`officer-c12-creator`].map(e=>({role:e,action:`HoiDong.read`,statuses:`*`})),...[`officer-c12-creator`,`quan-tri`].map(e=>({role:e,action:`HoiDong.create`,statuses:`*`})),...[`leader-c12`,`quan-tri`].map(e=>({role:e,action:`HoiDong.establish`,statuses:`*`})),')
rep('[`CouncilReview`,`read`,`Xem phiên Hội đồng thẩm định`,`Hội đồng thẩm định`,[`HOI_DONG`,`LEADER_C12`]]',
    '[`CouncilReview`,`read`,`Xem Hội đồng thẩm định`,`Hội đồng thẩm định`,[`HOI_DONG`,`LEADER_C12`,`OFFICER_C12_CREATOR`]]')
rep('roles:[`quan-tri`,`leader-c12`,`hoi-dong`],group:`hoi-dong-tham-dinh`','roles:[`quan-tri`,`leader-c12`,`officer-c12-creator`,`hoi-dong`],group:`hoi-dong-tham-dinh`')
# 3. manifest routes
B='/kiem-soat-va-danh-gia/xep-hang-csdl/hoi-dong-tham-dinh'
anchor='{scr:`SCR-133`,route:`'+B+'/:phienId/khong-thong-qua`,'
rep(anchor,'{scr:`SCR-131`,route:`'+B+'/them-moi`,title:`Thêm mới Hội đồng thẩm định`,srsRef:`BRD M10`,from:`SCR-131`},{scr:`SCR-132`,route:`'+B+'/:phienId/chinh-sua`,title:`Chỉnh sửa Hội đồng thẩm định`,srsRef:`BRD M10`,from:`SCR-132`,shot:`'+B+'/m10-phien-06/chinh-sua`},{scr:`SCR-132`,route:`'+B+'/:phienId/tu-choi`,title:`Từ chối thành lập Hội đồng`,srsRef:`BRD M10`,from:`SCR-132`,shot:`'+B+'/m10-phien-02/tu-choi`},'+anchor)
# 4. statuses
rep('xhHdK=[`Chờ thông qua`,`Đã thông qua`,`Không thông qua`]','xhHdK=[`Nháp`,`Chờ duyệt thành lập`,`Từ chối thành lập`,`Chờ thông qua`,`Đã thông qua`,`Không thông qua`]')
# 5. KVi: deactivate accounts on approve
rep('thaoTac:`Thông qua kết quả`}]}),await GVi(e,t.kyId,{giaiDoan:`Công bố`})}',
    'thaoTac:`Thông qua kết quả`},{thoiGian:q3(),nguoi:`Hệ thống`,thaoTac:`Vô hiệu hóa tài khoản thành viên`,noiDung:`Kết thúc bước thẩm định của kỳ`}]}),await GVi(e,t.kyId,{giaiDoan:`Công bố`})}')
# 6. list
a=s.index('function qVi(){');b=s.index('function JVi(')
s=s[:a]+lst+s[b:]
# 7. detail JVi
rep('function JVi({phienId:e,che:t}){let n=Oe(),{can:r,store:i,actor:a,dataVersion:o}=YC(),{message:s,modal:c}=qh.useApp(),l=I3(),u=F3(`${O9}/:phienId/khong-thong-qua`,`${O9}/:phienId`),',
    'function JVi({phienId:e,che:t}){let n=Oe(),{can:r,store:i,actor:a,dataVersion:o,session:xss}=YC(),{message:s,modal:c}=qh.useApp(),xKy=Y3(IN.ky).data??[],l=I3(),u=F3(`${O9}/:phienId/khong-thong-qua`,`${O9}/:phienId`),xTc=F3(`${O9}/:phienId/tu-choi`,`${O9}/:phienId`),')
ins=('xme=xss?.role,xhd=xhHdIsHD(xme),xct=xhHdCT(v),xCT=!xhd||xct?.tenDangNhap===xme,xMem=!xhd||(v.thanhVien||[]).some(e=>e.tenDangNhap===xme),xPre=xhHdPre.includes(v.trangThai),xKyR=xKy.find(k=>k.id===v.kyXepHangId),xW=xhHdHL(v,xKyR),xAcc=xhHdAcc(v,xW),xTen=v.ten||`Hội đồng thẩm định — ${v.kyTen}`,xMgr=r(`HoiDong.create`)||r(`HoiDong.establish`),'
     'xNk=(e,t)=>({thoiGian:q3(),nguoi:a,thaoTac:e,...t?{noiDung:t}:{}}),'
     'xGui=()=>{let d=xhHdChk(v,[],v.id);if(d.length)return void s.error(d[0]);c.confirm({title:`Gửi phê duyệt thành lập`,content:`Gửi Lãnh đạo C12 phê duyệt thành lập «${xTen}»?`,okText:`Gửi phê duyệt`,cancelText:`Hủy`,onOk:async()=>{await i.update(uL,v.id,{trangThai:`Chờ duyệt thành lập`,lyDoTuChoi:null,nhatKy:[...v.nhatKy,xNk(`Gửi phê duyệt thành lập`)]}),s.success(`Đã gửi Lãnh đạo C12 phê duyệt thành lập Hội đồng.`),f(e=>e+1)}})},'
     'xDuyet=()=>c.confirm({title:`Phê duyệt thành lập Hội đồng`,content:`Phê duyệt thành lập «${xTen}»? Hệ thống cấp tài khoản cho ${(v.thanhVien||[]).length} thành viên, chỉ có hiệu lực trong bước thẩm định của kỳ${xW.tu?` (${xhHdD(xW.tu)} – ${xhHdD(xW.den)})`:``}.`,okText:`Phê duyệt thành lập`,cancelText:`Hủy`,onOk:async()=>{let tv=xhHdGen(v),ct=xhHdCT({thanhVien:tv});await i.update(uL,v.id,{trangThai:`Chưa họp`,thanhVien:tv,chuTich:ct?.hoTen??v.chuTich,hieuLucTu:xW.tu,hieuLucDen:xW.den,nguoiDuyet:a,ngayDuyet:q3(),lyDoTuChoi:null,nhatKy:[...v.nhatKy,xNk(`Phê duyệt thành lập`),xNk(`Cấp tài khoản thành viên`,tv.map(e=>`${e.hoTen} (${e.tenDangNhap})`).join(`, `)+(xW.tu?` · hiệu lực ${xhHdD(xW.tu)} – ${xhHdD(xW.den)}`:``))]}),s.success(`Đã phê duyệt thành lập và cấp tài khoản cho thành viên Hội đồng`),f(e=>e+1)}}),'
     'xTuChoi=async e=>{let t=e.lyDo.trim();await i.update(uL,v.id,{trangThai:`Từ chối thành lập`,lyDoTuChoi:t,nguoiDuyet:a,ngayDuyet:q3(),nhatKy:[...v.nhatKy,xNk(`Từ chối thành lập`,t)]}),s.success(`Đã từ chối thành lập Hội đồng`),xTc.close(),f(e=>e+1)},')
rep('let y=v.trangThai===`Đang họp`||v.trangThai===`Chưa họp`,b=t===`hieu-chinh`&&y&&r(`HoiDong.adjust`),',
    'let y=v.trangThai===`Đang họp`||v.trangThai===`Chưa họp`,'+ins+'b=t===`hieu-chinh`&&y&&r(`HoiDong.adjust`)&&xMem,')
rep('nhatKy:[...v.nhatKy,E(`Không thông qua kết quả`,e.lyDo.trim())]}),',
    'nhatKy:[...v.nhatKy,E(`Không thông qua kết quả`,e.lyDo.trim()),{thoiGian:q3(),nguoi:`Hệ thống`,thaoTac:`Vô hiệu hóa tài khoản thành viên`,noiDung:`Kết thúc bước thẩm định của kỳ`}]}),')
rep('M=t===`hieu-chinh`?{type:`info`,text:`Hiệu chỉnh Điểm Hội đồng',
    'M=v.trangThai===`Từ chối thành lập`?{type:`error`,text:`Lãnh đạo C12 từ chối thành lập${v.nguoiDuyet?` (${v.nguoiDuyet})`:``}. Lý do: ${v.lyDoTuChoi??`—`}`}:v.trangThai===`Chờ duyệt thành lập`?{type:`info`,text:`Hội đồng đang chờ Lãnh đạo C12 phê duyệt thành lập. Tài khoản thành viên được cấp sau khi phê duyệt.`}:t===`hieu-chinh`?{type:`info`,text:`Hiệu chỉnh Điểm Hội đồng')
rep('title:t===`hieu-chinh`?`Hiệu chỉnh điểm — ${v.kyTen}`:`Hội đồng thẩm định — ${v.kyTen}`,subtitle:`Phiên Hội đồng: ${v.maPhien} · Họp ${VVi(v.thoiGianHop)} · ${xhHdN(v.trangThai)}`,',
    'title:t===`hieu-chinh`?`Hiệu chỉnh điểm — ${xTen}`:xTen,subtitle:[v.maPhien,v.kyTen,v.thoiGianHop?`Họp ${VVi(v.thoiGianHop)}`:null].filter(Boolean).join(` · `),')
newbtn=('[`Nháp`,`Từ chối thành lập`].includes(v.trangThai)&&t===`xem`&&r(`HoiDong.create`)&&(0,Z.jsx)(vT,{icon:(0,Z.jsx)(Yw,{size:14}),onClick:()=>n(`${O9}/${v.id}/chinh-sua`),children:`Chỉnh sửa`}),'
        '[`Nháp`,`Từ chối thành lập`].includes(v.trangThai)&&t===`xem`&&r(`HoiDong.create`)&&(0,Z.jsx)(yT,{icon:(0,Z.jsx)(rT,{size:14}),onClick:xGui,children:`Gửi phê duyệt`}),'
        'v.trangThai===`Chờ duyệt thành lập`&&t===`xem`&&r(`HoiDong.establish`)&&(0,Z.jsx)(vT,{icon:(0,Z.jsx)(mT,{size:14}),onClick:()=>l(`${O9}/${v.id}/tu-choi`),children:`Từ chối`}),'
        'v.trangThai===`Chờ duyệt thành lập`&&t===`xem`&&r(`HoiDong.establish`)&&(0,Z.jsx)(yT,{icon:(0,Z.jsx)(dw,{size:14}),onClick:xDuyet,children:`Phê duyệt thành lập`}),')
rep('actions:(0,Z.jsxs)(Z.Fragment,{children:[!1&&(0,Z.jsx)(yT,{icon:(0,Z.jsx)(Xw,{size:14}),onClick:()=>void k(),children:`Bắt đầu họp`}),',
    'actions:(0,Z.jsxs)(Z.Fragment,{children:['+newbtn+'!1&&(0,Z.jsx)(yT,{icon:(0,Z.jsx)(Xw,{size:14}),onClick:()=>void k(),children:`Bắt đầu họp`}),')
rep('y&&t===`xem`&&r(`HoiDong.adjust`)&&(0,Z.jsx)(vT,','y&&t===`xem`&&r(`HoiDong.adjust`)&&xMem&&(0,Z.jsx)(vT,')
rep('y&&t===`xem`&&r(`HoiDong.reject`)&&(0,Z.jsx)(vT,','y&&t===`xem`&&r(`HoiDong.reject`)&&xCT&&(0,Z.jsx)(vT,')
rep('y&&t===`xem`&&r(`HoiDong.approve`)&&(0,Z.jsx)(yT,','y&&t===`xem`&&r(`HoiDong.approve`)&&xCT&&(0,Z.jsx)(yT,')
oldDesc=('items:[{key:`ma`,label:`Mã phiên`,children:v.maPhien},{key:`tt`,label:`Trạng thái`,children:(0,Z.jsx)(UVi,{v:v.trangThai})},{key:`ky`,label:`Kỳ đánh giá`,children:v.kyTen},{key:`loai`,label:`Loại đánh giá`,children:v.loai},{key:`hop`,label:`Thời gian họp`,children:VVi(v.thoiGianHop)},{key:`ct`,label:`Chủ tịch Hội đồng`,children:v.chuTich},{key:`gc`,label:`Ghi chú`,children:v.ghiChu||`—`,span:2},...v.lyDo?[{key:`ld`,label:`Lý do không thông qua`,children:v.lyDo,span:2}]:[]]}),(0,Z.jsxs)(`div`,{className:`xh-xl-wrap xh-xl-4`,')
tvCard=('xhE(LT,{icon:xhE(pT,{size:16}),title:`Thành viên Hội đồng (${(v.thanhVien||[]).length})`,color:`emerald`,extra:xhE(cx,{gap:8,align:`center`},xhE(`span`,{className:`text-xs text-gray-500`},xW.tu?`Tài khoản hiệu lực ${xhHdD(xW.tu)} – ${xhHdD(xW.den)}`:`Tài khoản hiệu lực trong bước thẩm định`),xhE(oU,{label:xAcc.label,color:xAcc.color}))},'
        'xhE(fC,{size:`small`,rowKey:`id`,pagination:!1,dataSource:v.thanhVien||[],locale:{emptyText:`Chưa có thành viên.`},style:{marginBottom:16},columns:[{title:`STT`,key:`stt`,width:56,align:`center`,render:(e,t,n)=>n+1},{title:`Họ và tên`,dataIndex:`hoTen`,key:`hoTen`},{title:`Chức vụ`,dataIndex:`chucVu`,key:`chucVu`,render:e=>e||`—`},{title:`Đơn vị công tác`,dataIndex:`donVi`,key:`donVi`,render:e=>e||`—`},{title:`Vai trò`,dataIndex:`vaiTro`,key:`vaiTro`,width:160,render:e=>xhE(vC,{color:e===`CHU_TICH`?`red`:`default`},xhHdVT[e]??e)},{title:`Tên đăng nhập`,dataIndex:`tenDangNhap`,key:`tk`,width:180,render:e=>e?xhE(`code`,{},e):xhE(LC.Text,{type:`secondary`},`Cấp sau khi phê duyệt`)},{title:`Mật khẩu`,key:`mk`,width:180,render:(e,t)=>xPre||!t.tenDangNhap?xhE(LC.Text,{type:`secondary`},`—`):xAcc.label===`Đã vô hiệu hóa`?xhE(LC.Text,{type:`secondary`},`Đã vô hiệu hóa`):xhE(VBi,{tv:t,xemDuoc:xMgr||t.tenDangNhap===xme,onGhi:()=>{}})}]})),')
rep(oldDesc,
    'items:[{key:`ma`,label:`Mã hội đồng`,children:v.maPhien},{key:`tt`,label:`Trạng thái`,children:(0,Z.jsx)(UVi,{v:v.trangThai})},{key:`ky`,label:`Kỳ đánh giá`,children:v.kyTen},{key:`mk`,label:`Mã kỳ`,children:v.kyMa||xKyR?.ma||`—`},{key:`ct`,label:`Chủ tịch Hội đồng`,children:xct?.hoTen??v.chuTich},{key:`hl`,label:`Thời gian thẩm định`,children:xW.tu?`${xhHdD(xW.tu)} – ${xhHdD(xW.den)}`:`—`},...v.thoiGianHop?[{key:`hop`,label:`Thời gian họp`,children:VVi(v.thoiGianHop)}]:[],...v.nguoiDuyet?[{key:`nd`,label:v.trangThai===`Từ chối thành lập`?`Người từ chối`:`Người phê duyệt thành lập`,children:`${v.nguoiDuyet}${v.ngayDuyet?` · ${xhHdD(v.ngayDuyet)}`:``}`}]:[],{key:`qd`,label:`Thông tin thành lập`,children:v.quyetDinh||`—`,span:2},...v.ghiChu?[{key:`gc`,label:`Ghi chú`,children:v.ghiChu,span:2}]:[],...v.lyDo?[{key:`ld`,label:`Lý do không thông qua`,children:v.lyDo,span:2}]:[]]}),'+tvCard+'!xPre&&(0,Z.jsxs)(`div`,{className:`xh-xl-wrap xh-xl-4`,')
rep('(0,Z.jsx)(G3,{tabs:[{key:`don-vi`,label:`Danh sách đơn vị`,count:m.length,children:P},',
    '(0,Z.jsx)(G3,{tabs:[...xPre?[]:[{key:`don-vi`,label:`Danh sách đơn vị`,count:m.length,children:P}],')
rep('children:(0,Z.jsx)(Cx.TextArea,{rows:4,maxLength:500,showCount:!0})})})]})}var QP_j9=',
    'children:(0,Z.jsx)(Cx.TextArea,{rows:4,maxLength:500,showCount:!0})})}),(0,Z.jsx)(P7,{overlay:xTc,open:xTc.open&&v.trangThai===`Chờ duyệt thành lập`&&r(`HoiDong.establish`),scr:`SCR-132`,title:`Từ chối thành lập Hội đồng`,width:480,submitText:`Từ chối`,initialValues:{lyDo:``},onSubmit:xTuChoi,children:(0,Z.jsx)(J.Item,{name:`lyDo`,label:`Lý do`,rules:[{required:!0,whitespace:!0,message:`Vui lòng nhập lý do từ chối.`}],children:(0,Z.jsx)(Cx.TextArea,{rows:4,maxLength:1e3,showCount:!0,placeholder:`Nhập lý do từ chối...`})})})]})}var QP_j9=')
# 8. YVi
rep('\nfunction YVi(){let{can:e}=YC(),{phienId:t}=je(),{pathname:n}=Te();if(!e(BVi))return(0,Z.jsx)(X3,{scr:`SCR-131`,title:zVi});let r=n.includes(`/hieu-chinh-diem`)?`hieu-chinh`:`xem`;return t?(0,Z.jsx)(JVi,{phienId:t,che:r}):(0,Z.jsx)(qVi,{})}',
    '\n'+helpers+'\n'+form+'\nfunction YVi(){let{can:e}=YC(),{phienId:t}=je(),{pathname:n}=Te();if(!e(BVi))return(0,Z.jsx)(X3,{scr:`SCR-131`,title:zVi});if(t===`them-moi`||/\\/them-moi\\/?$/.test(n))return(0,Z.jsx)(xhHdForm,{},`moi`);if(t&&/\\/chinh-sua\\/?$/.test(n))return(0,Z.jsx)(xhHdForm,{phienId:t},t);let r=n.includes(`/hieu-chinh-diem`)?`hieu-chinh`:`xem`;return t?(0,Z.jsx)(JVi,{phienId:t,che:r}):(0,Z.jsx)(qVi,{})}')
# 9. Trình Hội đồng (Tổng hợp giải trình): gửi kết quả vào Hội đồng đã được phê duyệt thành lập
rep('S=async t=>{let n=`HD-${new Date().getFullYear()}-${String(Math.floor(Math.random()*900)+100)}`;await r.update(JI,e,',
    'S=async t=>{let hd=(await r.list(uL)).items.find(x=>x.kyId===e&&[`Chưa họp`,`Đang họp`].includes(x.trangThai));if(!hd)return void o.error(`Kỳ chưa có Hội đồng thẩm định được Lãnh đạo C12 phê duyệt thành lập. Vào menu Hội đồng thẩm định để thêm mới.`);let n=hd.maPhien;await r.update(JI,e,')
rep('await r.create(uL,s),o.success(`Đã trình Hội đồng thẩm định (phiên ${n})`)',
    'await r.update(uL,hd.id,{thoiGianHop:s.thoiGianHop,ghiChu:s.ghiChu,dong:s.dong,nhatKy:[...hd.nhatKy,...s.nhatKy]}),o.success(`Đã trình ${hd.ten||`Hội đồng thẩm định`} (${n})`)')
open(P,'w',encoding='utf-8').write(s)
print('ok')
