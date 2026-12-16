LSX={}
def L1(e,f): return copy.deepcopy([x for x in L(e) if f(x)][0])
C12='Lê Minh Tuấn'; C12TL='Trần Thị Mai'; C12LD='Phạm Quốc Bảo'
def phieu1(k): return [r for r in OUT['m05-phieu'] if r['kyId']==k['id']][0]
SUB=[{'at':'2026-12-11T15:00:00','by':BN_LD,'action':'Phê duyệt & gửi TW','note':'Ký số — Phiên bản 1'},{'at':'2026-12-11T10:00:00','by':'Hoàng Thu Trang','action':'Trình lãnh đạo duyệt'}]
def submitted(k):
    ps=mk_phieu(k,'phieu-tu-cham-submitted',SUB)
    for p in ps:
        p['dsPhienBan']=[{'id':'PB-'+p['id']+'-1','so':1,'ten':'Phiên bản 1','tongDiem':None,'hang':None,'luc':'2026-12-11T15:00:00','nguoi':BN_LD,'ketQua':copy.deepcopy(p['ketQua'])}]
        if p['loaiDanhGia']=='XH_CSDL': p['dsPhienBan'][0].update(tongDiem=73.27,hang='Loại B – Đạt (mức Tốt)')
        else: p['dsPhienBan'][0].update(tongDiem=2.88,hang='M3 – Đang phát triển')
    return ps
def td_ky(k,tt,**kw):
    r={'id':k['id'],'trangThai':tt,'nguoiGui':None,'ngayGui':None,'nguoiDuyet':None,'ngayDuyet':None,'lyDoTuChoi':None,
       'lichSu':[{'at':'2026-12-12T09:00:00','by':C12,'action':'Bắt đầu thẩm định'}],'nguoiTao':C12,'ngayTao':'2026-12-12T09:00:00','nguoiCapNhat':C12,'ngayCapNhat':'2026-12-12T09:00:00'}
    r.update(kw); return add('m06-tham-dinh-ky',r)
def td_kq(k,tt,tw=None):
    for p in [r for r in OUT['m05-phieu'] if r['kyId']==k['id']]:
        if p['loaiDanhGia']=='XH_CSDL':
            base=L1('m06-ket-qua',lambda x:x['id']=='P-K-XH-2025-1-'+p['doiTuong'])['ketQua']
        else:
            base=copy.deepcopy(p['ketQua'])
            for x in base:
                if x['tieuChiId'] in ('T-CS03','T-CS07','T-CS14') and x['chon']>1: x['chon']-=1
        done=tt=='m06-tw-da-cham'
        add('m06-ket-qua',{'id':p['id'],'kyId':k['id'],'trangThai':tt,'ketQua':base,
            'lyDo':[{'tieuChiId':t,'lyDo':'Bằng chứng chưa đáp ứng đủ yêu cầu của mức tự đánh giá; hạ 1 mức theo kết quả thẩm định hồ sơ.'} for t in ('T-CS03','T-CS07','T-CS14')] if p['loaiDanhGia']=='MTT_QTDL' else [{'tieuChiId':'T-TC6a','lyDo':'Số liệu NDOP tại thời điểm chốt thấp hơn số liệu Bộ, ngành báo cáo; điều chỉnh theo biên bản đối soát ngày 12/12/2026.'}],
            'nguon':'tham-dinh','lichSu':([{'at':'2026-12-12T16:00:00','by':C12,'action':'Hoàn thành chấm'}] if done else [])+[{'at':'2026-12-12T10:00:00','by':C12,'action':'Lưu kết quả thẩm định','note':'Đã nhập đủ kết quả thẩm định, chưa hoàn thành chấm'}],
            'nguoiTao':C12,'ngayTao':'2026-12-12T10:00:00','nguoiCapNhat':C12,'ngayCapNhat':'2026-12-12T16:00:00' if done else '2026-12-12T10:00:00'})
def yeucau(k,ma):
    p=phieu1(k); xh=p['loaiDanhGia']=='XH_CSDL'
    tc=['T-TC4b'] if xh else ['T-CS03','T-CS05']
    nd=('Đề nghị bổ sung báo cáo kết quả làm sạch dữ liệu doanh nghiệp quý IV/2026 làm căn cứ cho tiêu chí TC4b.' if xh else
        'Mức tự đánh giá CS03, CS05 chưa khớp bằng chứng: đề nghị bổ sung Quyết định ban hành chính sách dữ liệu năm 2026 và báo cáo audit quyền truy cập 2 quý gần nhất.')
    yc={'id':ma,'noiDung':nd,'hanPhanHoi':'2026-12-24','tieuChi':tc,'luc':'2026-12-12T14:00:00','nguoiGui':C12}
    p.update(trangThai='phieu-tu-cham-supplement-requested',yeuCau=yc)
    p['lichSu'].insert(0,{'at':'2026-12-12T14:00:00','by':C12,'action':'Yêu cầu bổ sung','note':nd})
    # Bộ, ngành đã tải sẵn bằng chứng bổ sung (chưa phản hồi)
    for t in tc:
        p['bangChung'].append({'id':f"BC-DEMO-BS-{k['id'][-2:]}-{t}",'tieuChiId':t,'ten':f"BoSung_{t[2:]}_BTC_12-2026.pdf",'kieu':'tep','duongDan':None,
            'loai':[b for b in p['bangChung'] if b['tieuChiId']==t][0]['loai'] if [b for b in p['bangChung'] if b['tieuChiId']==t] else None,
            'ghiChu':'Bằng chứng bổ sung theo yêu cầu '+ma,'nguoiTai':'Hoàng Thu Trang','luc':'2026-12-14T09:00:00'})
    add('m06-yeu-cau',{'ma':ma,'kyId':k['id'],'phieuId':p['id'],'doiTuong':p['doiTuong'],'phamVi':tc,'loaiYeuCau':'BO_SUNG_BANG_CHUNG','noiDung':nd,
        'hanPhanHoi':'2026-12-24','trangThai':'yeu-cau-phoi-hop-in-progress-supplement','ngayGui':'2026-12-12T14:00:00',
        'lichSu':[{'at':'2026-12-14T09:00:00','by':'Hoàng Thu Trang','action':'Bộ, ngành cập nhật hồ sơ','note':'Đã tải bằng chứng bổ sung, chưa phản hồi'},{'at':'2026-12-12T14:00:00','by':C12,'action':'Gửi yêu cầu bổ sung'}],
        'id':ma,'loaiDanhGia':p['loaiDanhGia'],'boNganh':p['boNganh'],'nguoiGui':C12,'nguoiTao':C12,'ngayTao':'2026-12-12T14:00:00','nguoiCapNhat':'Hoàng Thu Trang','ngayCapNhat':'2026-12-14T09:00:00'})
DOAN_N=[90]
def doan(k,tt,pv_tt,lyDo):
    n=DOAN_N[0]; DOAN_N[0]+=1
    p=phieu1(k); xh=p['loaiDanhGia']=='XH_CSDL'
    did=f"DKT-DEMO-{'XH' if xh else 'MTT'}-{k['id'][-2:]}"
    tv=[{'id':f'TV-D{n}-1','hoTen':'Hoàng Minh Đức','chucVu':'Phó Giám đốc Trung tâm','donVi':'BCA_C12','vaiTro':'TRUONG_DOAN','tenDangNhap':f'doan.{n}.1'},
        {'id':f'TV-D{n}-2','hoTen':'Đặng Thị Hồng','chucVu':'Chuyên viên chính','donVi':'BCA_C12','vaiTro':'THANH_VIEN','tenDangNhap':f'doan.{n}.2'}]
    if tt!='doan-kiem-tra-draft':
        for t in tv: t.update(matKhauTam='Dm@'+str(n)+t['id'][-1]+'kQ7x',daDoiMatKhau=False)
    kq=[]
    if pv_tt!='m07-dt-chua-cham':
        kq=copy.deepcopy(p['ketQua'])
        for x in kq:
            if x['tieuChiId'] in (('T-TC4b',) if xh else ('T-CS12','T-CS15')) and x['chon']>0: x['chon']-=1
    pv={'phieuId':p['id'],'doiTuong':p['doiTuong'],'boNganh':p['boNganh'],'lyDo':lyDo,'thanhVienId':tv[1]['id'],'trangThai':pv_tt,'ketQua':kq,'lyDoHieuChinh':[],
        'ghiChu':[{'tieuChiId':'T-TC4b' if xh else 'T-CS12','noiDung':'Kiểm tra tại chỗ: quy trình làm sạch dữ liệu mới áp dụng cho 2/3 hệ thống nghiệp vụ; chưa có báo cáo định kỳ.'}] if kq else [],
        'bienBan':{'tep':'BB-KTTD-BTC-15122026.pdf','ngayLap':'2026-12-15'} if kq else None,'lyDoTuChoi':None,
        'nguoiCham':tv[1]['hoTen'] if kq else None,'ngayCham':'2026-12-15T10:00:00' if kq else None,'nguoiDuyet':None,'ngayDuyet':None,
        'lichSu':[{'at':'2026-12-15T10:00:00','by':tv[1]['hoTen'],'action':'Lưu kết quả kiểm tra','note':'Chưa gửi Trưởng đoàn duyệt'}] if kq else []}
    draft=tt=='doan-kiem-tra-draft'
    r={'id':did,'ma':did,'loaiDanhGia':p['loaiDanhGia'],'kyId':k['id'],'ten':f"[DEMO] Đoàn kiểm tra {'độc lập' if xh else 'thực địa'} Bộ Tài chính – {k['ma']}",
       'ngayKiemTra':'2026-12-22' if draft else '2026-12-15',
       'thongTinThanhLap':('Dự thảo quyết định thành lập đoàn kiểm tra' if draft else 'Quyết định số 245/QĐ-TTDLQG ngày 12/12/2026 thành lập đoàn kiểm tra')+f" kỳ {k['ma']}; kiểm tra trực tiếp hồ sơ của Bộ Tài chính.",
       'thanhVien':tv,'phamVi':[pv],'trangThai':tt,'lanChon':None,'lyDoTuChoi':None,
       'nguoiGui':None if draft else C12TL,'ngayGui':None if draft else '2026-12-12T09:00:00','nguoiDuyet':None if draft else C12LD,'ngayDuyet':None if draft else '2026-12-12T15:00:00',
       'lichSu':([] if draft else [{'at':'2026-12-15T08:00:00','by':tv[1]['hoTen'],'action':'Bắt đầu kiểm tra','note':'Đoàn chuyển Đang thực hiện'},{'at':'2026-12-12T15:00:00','by':C12LD,'action':'Phê duyệt thành lập'},{'at':'2026-12-12T09:00:00','by':C12TL,'action':'Gửi phê duyệt thành lập'}])+[{'at':'2026-12-11T14:00:00','by':C12TL,'action':'Tạo mới'}],
       'nguoiTao':C12TL,'ngayTao':'2026-12-11T14:00:00','nguoiCapNhat':C12TL,'ngayCapNhat':'2026-12-11T14:00:00'}
    return add('m07-doan',r)
def kqsb(k):
    ps=[r for r in OUT['m05-phieu'] if r['kyId']==k['id']]
    kq={r['id']:r for r in OUT['m06-ket-qua'] if r['kyId']==k['id']}
    xh=k['loaiDanhGia']=='XH_CSDL'
    add('m08-ket-qua-so-bo',{'id':k['id'],'loaiDanhGia':k['loaiDanhGia'],'trangThai':'ket-qua-khoa-draft',
      'canCu':{'moTa':f"Họp thông qua kết quả chấm điểm sơ bộ kỳ {k['ma']} (Bộ Tài chính).",'soQuyetDinh':'251/BB-TTDLQG','ngayHop':'2026-12-14','thoiHanNgay':10,
               'ketLuan':'Thống nhất kết quả sơ bộ theo kết quả thẩm định hồ sơ; giao Trung tâm gửi kết quả cho Bộ Tài chính để giải trình theo quy định.'},
      'dsKetQua':[{'phieuId':p['id'],'nguon':'tham-dinh','ketQua':copy.deepcopy(kq[p['id']]['ketQua']),'doanId':None} for p in ps],
      'nguoiGui':None,'ngayGui':None,'nguoiDuyet':None,'ngayDuyet':None,'yKienTuChoi':None,'hanPhanAnh':None,
      'lichSu':[{'at':'2026-12-14T15:00:00','by':'Nguyễn Thị Thu Huyền','action':'Lưu nháp','note':'Đã nhập căn cứ pháp lý, chưa gửi phê duyệt'}],
      'nguoiTao':'Nguyễn Thị Thu Huyền','ngayTao':'2026-12-14T15:00:00','nguoiCapNhat':'Nguyễn Thị Thu Huyền','ngayCapNhat':'2026-12-14T15:00:00'})

# ================= XẾP HẠNG CSDL =================
T='K-XH-2026-1'
k=mk_ky('XH_CSDL',2,'Tự đánh giá',2,T); mk_phieu(k,'phieu-tu-cham-in-progress')
k=mk_ky('XH_CSDL',3,'Lãnh đạo Bộ, ngành phê duyệt',3,T); mk_phieu(k,'phieu-tu-cham-pending-approval',[{'at':'2026-12-11T15:00:00','by':'Hoàng Thu Trang','action':'Trình lãnh đạo duyệt'}])
k=mk_ky('XH_CSDL',4,'Tính điểm tổng hợp',4,T); submitted(k); td_ky(k,'dot-tinh-diem-so-bo-in-progress',daCham=[],dangCham=k['doiTuong']); td_kq(k,'m06-tw-dang-cham')
k=mk_ky('XH_CSDL',5,'Bổ sung theo yêu cầu phối hợp',5,T); submitted(k); td_ky(k,'dot-tinh-diem-so-bo-in-progress',daCham=[],dangCham=k['doiTuong']); td_kq(k,'m06-tw-dang-cham'); yeucau(k,'YCBS-DEMO-X05')
k=mk_ky('XH_CSDL',6,'Thành lập đoàn kiểm tra',6,T); submitted(k); td_ky(k,'dot-tinh-diem-so-bo-in-progress',daCham=[],dangCham=k['doiTuong']); td_kq(k,'m06-tw-dang-cham'); doan(k,'doan-kiem-tra-draft','m07-dt-chua-cham','THEO_PHAN_ANH')
k=mk_ky('XH_CSDL',7,'Kiểm tra trực tiếp, chấm điểm',7,T); submitted(k); td_ky(k,'dot-tinh-diem-so-bo-in-progress',daCham=[],dangCham=k['doiTuong']); td_kq(k,'m06-tw-dang-cham'); doan(k,'doan-kiem-tra-in-progress','m07-dt-dang-cham','THEO_PHAN_ANH')
k=mk_ky('XH_CSDL',8,'Lãnh đạo phê duyệt KQ sơ bộ',8,T); submitted(k); td_ky(k,'dot-tinh-diem-so-bo-pending-approval',daCham=k['doiTuong'],dangCham=[],nguoiGui=C12,ngayGui='2026-12-13T15:00:00',lichSu=[{'at':'2026-12-13T15:00:00','by':C12,'action':'Gửi phê duyệt'},{'at':'2026-12-12T09:00:00','by':C12,'action':'Bắt đầu thẩm định'}]); td_kq(k,'m06-tw-da-cham')
k=mk_ky('XH_CSDL',9,'Khóa và gửi KQ sơ bộ',8,T); submitted(k); td_ky(k,'dot-tinh-diem-so-bo-approved',daCham=k['doiTuong'],dangCham=[],nguoiGui=C12,ngayGui='2026-12-13T15:00:00',nguoiDuyet=C12LD,ngayDuyet='2026-12-13T17:00:00'); td_kq(k,'m06-tw-da-cham'); kqsb(k)

# ================= MỨC ĐỘ TRƯỞNG THÀNH =================
T='K-MTT-2026-1'
k=mk_ky('MTT_QTDL',2,'Tự đánh giá 16 chỉ số',2,T); mk_phieu(k,'phieu-tu-cham-in-progress')
k=mk_ky('MTT_QTDL',3,'Lãnh đạo Bộ, ngành ký số',3,T); mk_phieu(k,'phieu-tu-cham-pending-approval',[{'at':'2026-12-11T15:00:00','by':'Hoàng Thu Trang','action':'Trình lãnh đạo duyệt'}])
k=mk_ky('MTT_QTDL',5,'Thẩm định hồ sơ, chấm điểm',4,T); submitted(k); td_ky(k,'dot-tinh-diem-so-bo-in-progress',daCham=[],dangCham=k['doiTuong']); td_kq(k,'m06-tw-dang-cham')
k=mk_ky('MTT_QTDL',6,'Bổ sung bằng chứng',5,T); submitted(k); td_ky(k,'dot-tinh-diem-so-bo-in-progress',daCham=[],dangCham=k['doiTuong']); td_kq(k,'m06-tw-dang-cham'); yeucau(k,'YCBS-DEMO-M06')
k=mk_ky('MTT_QTDL',7,'Thành lập đoàn kiểm tra',6,T); submitted(k); td_ky(k,'dot-tinh-diem-so-bo-in-progress',daCham=[],dangCham=k['doiTuong']); td_kq(k,'m06-tw-dang-cham'); doan(k,'doan-kiem-tra-draft','m07-dt-chua-cham','BAT_BUOC')
k=mk_ky('MTT_QTDL',8,'Kiểm tra thực địa',7,T); submitted(k); td_ky(k,'dot-tinh-diem-so-bo-in-progress',daCham=[],dangCham=k['doiTuong']); td_kq(k,'m06-tw-dang-cham'); doan(k,'doan-kiem-tra-in-progress','m07-dt-dang-cham','BAT_BUOC')
k=mk_ky('MTT_QTDL',9,'Tổng hợp, hiệu chỉnh điểm',8,T); submitted(k); td_ky(k,'dot-tinh-diem-so-bo-in-progress',daCham=k['doiTuong'],dangCham=[]); td_kq(k,'m06-tw-da-cham')
k=mk_ky('MTT_QTDL',10,'Lãnh đạo phê duyệt KQ sơ bộ',9,T); submitted(k); td_ky(k,'dot-tinh-diem-so-bo-pending-approval',daCham=k['doiTuong'],dangCham=[],nguoiGui=C12,ngayGui='2026-12-13T15:00:00',lichSu=[{'at':'2026-12-13T15:00:00','by':C12,'action':'Gửi phê duyệt'},{'at':'2026-12-12T09:00:00','by':C12,'action':'Bắt đầu thẩm định'}]); td_kq(k,'m06-tw-da-cham')
k=mk_ky('MTT_QTDL',11,'Khóa và gửi KQ sơ bộ',9,T); submitted(k); td_ky(k,'dot-tinh-diem-so-bo-approved',daCham=k['doiTuong'],dangCham=[],nguoiGui=C12,ngayGui='2026-12-13T15:00:00',nguoiDuyet=C12LD,ngayDuyet='2026-12-13T17:00:00'); td_kq(k,'m06-tw-da-cham'); kqsb(k)
def avg(l): return round(sum(l)/len(l),2)
NHOM={**{i:'Nhóm 1 — Chính sách và tổ chức' for i in range(1,7)},**{i:'Nhóm 2 — Chất lượng và vận hành' for i in range(7,12)},**{i:'Nhóm 3 — Khai thác và bảo vệ' for i in range(12,17)}}
def m09(k,tt,pd='Chưa hoàn thành',hoiDong=None,ketLuan=False):
    p=phieu1(k); kq={x['tieuChiId']:x['chon'] for x in [r for r in OUT['m06-ket-qua'] if r['id']==p['id']][0]['ketQua']}
    kid='m09-ky-demo-'+k['id'][-2:]
    add('m09-ky',{'id':kid,'kyXepHangId':k['id'],'ten':k['ten'],'loai':'Đánh giá mức độ trưởng thành QTDL','trangThai':'Đang giải trình' if pd!='Đã duyệt' else 'Đang giải trình',
        'hanKhieuNai':'2026-12-24','hanPhanHoi':'2027-01-08','pheDuyet':pd,'hoiDong':hoiDong})
    cs=[]
    for x in p['ketQua']:
        n=int(x['tieuChiId'][-2:]); tw=kq.get(x['tieuChiId'],x['chon'])
        c={'ma':f'MTT-{n:02d}','ten':f'Chỉ số {n:02d}','nhom':NHOM[n],'tuCham':x['chon'],'tw':tw,'deXuat':None,'noiDung':'','bangChung':[]}
        if tw<x['chon']:
            c.update(deXuat=x['chon'],noiDung={3:'Bộ đã ban hành Quyết định cập nhật chính sách dữ liệu ngày 20/11/2026; đề nghị giữ mức tự đánh giá.',7:'Hệ thống giám sát chất lượng dữ liệu đã vận hành đủ 6 tháng (báo cáo kèm theo).',14:'Đã triển khai mã hoá và phân quyền theo vai trò cho 100% CSDL trọng yếu.'}.get(n,'Đề nghị xem xét lại mức theo bằng chứng bổ sung.'),
                     bangChung=[f'GiaiTrinh_CS{n:02d}_BTC.pdf (640 KB)'])
            if ketLuan: c.update(ketLuan='chap-nhan',phanHoi='Bằng chứng bổ sung đủ căn cứ giữ mức tự đánh giá.')
        cs.append(c)
    tc=avg([c['tuCham'] for c in cs]); tw=avg([c['tw'] for c in cs]); dx=avg([c['deXuat'] if c['deXuat'] is not None else c['tw'] for c in cs])
    ls=[{'thoiGian':'2026-12-14T08:30:00','nguoi':'Lê Thị Hạnh','thaoTac':'Gửi kết quả sơ bộ cho Bộ, ngành'},{'thoiGian':'2026-12-15T09:00:00','nguoi':'Hoàng Thu Trang','thaoTac':'Lưu nháp khiếu nại'}]
    if tt!='kn-dang': ls.append({'thoiGian':'2026-12-15T10:00:00','nguoi':BN_LD,'thaoTac':'Gửi khiếu nại kèm văn bản đã ký số'})
    if tt=='kn-chap-nhan': ls.append({'thoiGian':'2026-12-15T15:00:00','nguoi':C12,'thaoTac':'Gửi phản hồi'})
    add('m09-doi-tuong',{'id':'m09-dt-demo-'+k['id'][-2:],'kyId':kid,'boNganh':'Bộ Tài chính','doiTuong':'Bộ Tài chính','diemTuCham':tc,'diemTW':tw,'diemDeXuat':dx,
        'diemSau':dx if tt=='kn-chap-nhan' else None,'trangThai':tt,'han':'2026-12-24','soLan':0 if tt=='kn-dang' else 1,
        'vanBanKy':None if tt=='kn-dang' else 'van-ban-khieu-nai-BTC-ky-so.pdf (410 KB)','chiSo':cs,'lichSu':ls})
    return kid,tc,tw,dx
def hoidong(k,kid,tc,dx,dong):
    n=k['id'][-2:]
    tv=[('CHU_TICH','Thiếu tướng Nguyễn Văn Hải','Phó Giám đốc Trung tâm','Trung tâm Dữ liệu quốc gia (C12)','chutich'),
        ('THANH_VIEN','Lê Thị Phương','Trưởng phòng','Trung tâm Dữ liệu quốc gia (C12)','tv2'),
        ('THANH_VIEN','Trần Minh Quang','Chuyên gia','Viện Khoa học và Công nghệ','tv3')]
    add('m10-phien',{'id':'m10-phien-demo-'+n,'maPhien':'HD-DEMO-'+n,'kyId':kid,'kyXepHangId':k['id'],'kyMa':k['ma'],'kyTen':k['ten'],'loai':'Đánh giá mức độ trưởng thành QTDL',
        'ten':'[DEMO] Hội đồng thẩm định kết quả MTT – Bộ Tài chính','quyetDinh':f'Quyết định số 260/QĐ-TTDLQG ngày 10/12/2026 thành lập Hội đồng thẩm định kết quả kỳ {k["ma"]}.',
        'thanhVien':[{'id':f'hdd{n}-{i+1}','hoTen':h,'vaiTro':v,'chucVu':c,'donVi':dv,'tenDangNhap':f'hddemo{n}.{u}','matKhauTam':f'Hd#{n}{i}kQ8x','daDoiMatKhau':False} for i,(v,h,c,dv,u) in enumerate(tv)],
        'chuTich':'Thiếu tướng Nguyễn Văn Hải','thoiGianHop':'2026-12-18T09:00:00','ghiChu':'Họp thẩm định kết quả sau giải trình – dữ liệu demo','trangThai':'Chưa họp','lyDo':None,'lyDoTuChoi':None,
        'nguoiDuyet':C12LD,'ngayDuyet':'2026-12-11T09:00:00','hieuLucTu':'2026-12-11','hieuLucDen':'2027-01-31',
        'dong':[{'doiTuongId':'m09-dt-demo-'+n,'donVi':'Bộ Tài chính','diemTuCham':tc,'diemSauKhieuNai':dx,'khieuNai':'kn-chap-nhan','diemHD':dx,'yKien':''}] if dong else [],
        'nhatKy':[{'thoiGian':'2026-12-10T08:00:00','nguoi':C12TL,'thaoTac':'Tạo mới'},{'thoiGian':'2026-12-10T08:05:00','nguoi':C12TL,'thaoTac':'Gửi phê duyệt thành lập'},
                  {'thoiGian':'2026-12-11T09:00:00','nguoi':C12LD,'thaoTac':'Phê duyệt thành lập'},{'thoiGian':'2026-12-11T09:00:00','nguoi':C12LD,'thaoTac':'Cấp tài khoản thành viên','noiDung':f'hddemo{n}.chutich, hddemo{n}.tv2, hddemo{n}.tv3 · hiệu lực 11/12/2026 – 31/01/2027'}]
                 +([{'thoiGian':'2026-12-15T16:00:00','nguoi':C12,'thaoTac':'Trình Hội đồng thẩm định','noiDung':'Kết quả sau giải trình của Bộ Tài chính'}] if dong else [])})
def m11(k,xh,tc,tw,cuoi,bang):
    mid='m11-ky-demo-'+('xh-' if xh else 'mtt-')+k['id'][-2:]
    add('m11-ky',{'buoc':0,'tenBaoCao':f"Báo cáo kết quả {'xếp hạng CSDL' if xh else 'đánh giá mức độ trưởng thành QTDL'} – Bộ Tài chính (demo)",'kenhCongBo':'CONG_DLQG','ngayCongBo':'2026-12-28',
        'moTa':'Kết quả chính thức của Bộ Tài chính sau giải trình'+('' if xh else ' và Hội đồng thẩm định thông qua')+'.','noiDungCongBo':'Công bố kết quả trên Cổng Dữ liệu quốc gia và gửi Bộ Tài chính.',
        'vanBan':{'so':'270/QĐ-TTDLQG','ngayBanHanh':'2026-12-16','coQuanBanHanh':'Trung tâm Dữ liệu quốc gia','ngayHieuLuc':'2026-12-16','tep':'quyet-dinh-270-cong-bo.pdf (320 KB)'},
        'lyDoTuChoi':'','daGui':[],'lichSu':[{'thoiGian':'2026-12-15T09:00:00','nguoi':'Hội đồng thẩm định' if not xh else C12LD,'thaoTac':'Hội đồng thông qua kết quả' if not xh else 'Phê duyệt tổng hợp giải trình'},
                                           {'thoiGian':'2026-12-16T10:00:00','nguoi':C12TL,'thaoTac':'Lập báo cáo tổng hợp kết quả','noiDung':'Đã điền thông tin công bố, chưa gửi phê duyệt'}],
        'id':mid,'ten':k['ten'],'loai':k['loaiDanhGia'],'trangThai':'chua-lap','giaiTrinhDaDuyet':True,'hoiDongThongQua':None if xh else True})
    add('m11-doi-tuong',{'id':mid+'-dt-01','kyId':mid,'boNganh':'Bộ Tài chính','doiTuong':'CSDL quốc gia về đăng ký doanh nghiệp' if xh else 'Bộ Tài chính',
        'diemTuCham':tc,'diemTW':tw,'diemCuoi':cuoi,'diemKyTruoc':None,'hangKyTruoc':None,'tc7b':0,'viPhamDieuKienCung':False,'bangDiem':bang,
        'lichSu':[{'thoiGian':'2026-12-16T08:30:00','nguoi':C12TL,'thaoTac':'Tổng hợp điểm cuối cùng của đối tượng'}],
        'phienBan':[{'so':1,'ngay':'2026-12-16T08:30:00','nguoi':C12TL,'ghiChu':'Tổng hợp điểm sau giải trình','diemCuoi':cuoi}]})
def mtt_after(k):
    submitted(k); td_ky(k,'dot-tinh-diem-so-bo-approved',daCham=k['doiTuong'],dangCham=[],nguoiGui=C12,ngayGui='2026-12-13T15:00:00',nguoiDuyet=C12LD,ngayDuyet='2026-12-13T17:00:00'); td_kq(k,'m06-tw-da-cham')
T='K-MTT-2026-1'
def m09_them(k):
    kid='m09-ky-demo-'+k['id'][-2:]
    base=[r for r in OUT['m09-doi-tuong'] if r['kyId']==kid][0]['chiSo']
    ND={2:'Bộ đã ban hành quy chế quản trị dữ liệu, đề nghị giữ mức tự đánh giá.',5:'Đã kiện toàn bộ phận đầu mối quản trị dữ liệu (Quyết định kèm theo).',8:'Đã chuẩn hoá danh mục dùng chung theo hướng dẫn của Trung tâm.',11:'Quy trình sao lưu, phục hồi dữ liệu đã được diễn tập tháng 11/2026.',13:'Đã kết nối, chia sẻ dữ liệu qua Nền tảng NDXP với 5 đơn vị.'}
    DS=[('DV-BO-BCA','Bộ Công an','kn-dang',[5,13],'Nguyễn Văn Bình'),('DV-BO-BYT','Bộ Y tế','kn-dang',[2],'Ngô Thị Lan'),
        ('DV-BO-BTP','Bộ Tư pháp','kn-yc',[],None),('DV-DP-HN','UBND Thành phố Hà Nội','kn-dang',[8,11],'Trần Quang Huy'),('DV-DP-HCM','UBND Thành phố Hồ Chí Minh','kn-yc',[],None)]
    for j,(ma,ten,tt,dx,ng) in enumerate(DS,1):
        cs=[]
        for c in base:
            n=int(c['ma'][-2:]); t=max(1,min(5,c['tuCham']+((n+j)%3==0)-((n*j)%5==0))); w=t-1 if (n+2*j)%4==0 and t>1 else t
            if n in dx and w==t: w=t-1
            x={'ma':c['ma'],'ten':c['ten'],'nhom':c['nhom'],'tuCham':t,'tw':w,'deXuat':None,'noiDung':'','bangChung':[]}
            if n in dx: x.update(deXuat=t,noiDung=ND[n],bangChung=[f'GiaiTrinh_CS{n:02d}_{ma[-3:]}.pdf (520 KB)'])
            cs.append(x)
        tc=avg([c['tuCham'] for c in cs]); tw=avg([c['tw'] for c in cs]); dxv=avg([c['deXuat'] if c['deXuat'] is not None else c['tw'] for c in cs])
        ls=[{'thoiGian':'2026-12-14T08:30:00','nguoi':'Lê Thị Hạnh','thaoTac':'Gửi kết quả sơ bộ cho Bộ, ngành'}]
        if tt=='kn-dang': ls.append({'thoiGian':'2026-12-15T09:30:00','nguoi':ng,'thaoTac':'Lưu nháp khiếu nại'})
        add('m09-doi-tuong',{'id':f'm09-dt-demo-{k["id"][-2:]}-{j}','kyId':kid,'boNganh':ten,'doiTuong':ten,'diemTuCham':tc,'diemTW':tw,'diemDeXuat':dxv if dx else tw,
            'diemSau':None,'trangThai':tt,'han':'2026-12-24','soLan':0,'vanBanKy':None,'chiSo':cs,'lichSu':ls})
k=mk_ky('MTT_QTDL',12,'Chấp thuận / khiếu nại',10,T); mtt_after(k); m09(k,'kn-dang'); m09_them(k)
k=mk_ky('MTT_QTDL',13,'Xem xét khiếu nại',11,T); mtt_after(k); m09(k,'kn-gui',ketLuan=True)
k=mk_ky('MTT_QTDL',14,'Trình Hội đồng',12,T); mtt_after(k); kid,tc,tw,dx=m09(k,'kn-chap-nhan','Đã duyệt',ketLuan=True); hoidong(k,kid,tc,dx,False)
k=mk_ky('MTT_QTDL',15,'Hội đồng phê duyệt KQ chính thức',13,T); mtt_after(k); kid,tc,tw,dx=m09(k,'kn-chap-nhan','Đã duyệt',{'thoiGianHop':'2026-12-18T09:00:00','ghiChu':'Họp thẩm định kết quả sau giải trình – dữ liệu demo','maPhien':'HD-DEMO-15'},ketLuan=True); hoidong(k,kid,tc,dx,True)
k=mk_ky('MTT_QTDL',16,'Công bố kết quả',14,T); mtt_after(k); kid,tc,tw,dx=m09(k,'kn-chap-nhan','Đã duyệt',{'thoiGianHop':'2026-12-15T09:00:00','ghiChu':'Đã thông qua','maPhien':'HD-DEMO-16'},ketLuan=True)
m=[r for r in OUT['m09-doi-tuong'] if r['kyId']==kid][0]
m11(k,False,tc,tw,dx,[{'ma':c['ma'],'ten':c['ten'],'nhom':c['nhom'],'tuCham':c['tuCham'],'tw':c['tw'],'cuoi':c['deXuat'] if c['deXuat'] is not None else c['tw']} for c in m['chiSo']])
# ================= XH: giải trình / tổng hợp (mô hình cũ ranking-periods) =================
import re as _re
PER='b2000000-0000-4000-8000-000000000016'; PS='e1000000-0000-4000-8000-000000000009'; LR='e6000000-0000-4000-8000-000000000005'
DB='b1000000-0000-4000-8000-000000000005'  # CSDL ngân sách nhà nước – Bộ Tài chính
UU=_re.compile(r'\b([0-9a-f]{8}-0000-4000-8000-)([0-9a-f]{12})\b')
def legacy(n, ten, item_status, agg_status):
    keep_ids=set()
    def remap(o):
        s=json.dumps(o,ensure_ascii=False)
        s=UU.sub(lambda m: m.group(1)+(m.group(2)[:6]+f'de{n:02d}'+m.group(2)[-2:]) if m.group(0) in keep_ids else m.group(0), s)
        return json.loads(s)
    grab={}
    grab['ranking-periods']=[x for x in L('ranking-periods') if x['id']==PER]
    grab['ranking-period-phases']=[x for x in L('ranking-period-phases') if x.get('periodId')==PER]
    grab['ranking-period-databases']=[x for x in L('ranking-period-databases') if x.get('rankingPeriodId')==PER and x.get('nationalDatabaseId')==DB]
    grab['preliminary-scores']=[x for x in L('preliminary-scores') if x['id']==PS]
    grab['preliminary-score-databases']=[x for x in L('preliminary-score-databases') if x.get('preliminaryScoreId')==PS and x.get('nationalDatabaseId')==DB]
    grab['lock-results']=[x for x in L('lock-results') if x['id']==LR]
    grab['appeal-batches']=[x for x in L('appeal-batches') if x.get('periodId')==PER]
    grab['appeal-items']=[x for x in L('appeal-items') if x.get('periodId')==PER and x.get('databaseId')==DB]
    grab['evidence-manifests']=[x for x in L('evidence-manifests') if x.get('rankingPeriodId')==PER and x.get('rankingPeriodDatabaseId') in [r['id'] for r in grab['ranking-period-databases']]]
    if agg_status: grab['appeal-aggregations']=[copy.deepcopy([x for x in L('appeal-aggregations') if x['status']=='PENDING_APPROVAL'][0])]
    # id cần đổi: id của mọi bản ghi + id lồng (appeals, files, histories, phases...) – trừ id danh mục dùng chung (CSDL, đơn vị, tiêu chí, người dùng)
    shared=('b1000000','a1000001','91000001','c6000000','c1000000','e0000000','c3000000','c4000000','c2000000')
    for ent,arr in grab.items():
        for m in UU.finditer(json.dumps(arr)):
            if not m.group(0).startswith(shared): keep_ids.add(m.group(0))
    keep_ids.discard('b2000000-0000-4000-8000-000000000012')
    out={e:remap(v) for e,v in grab.items()}
    per=out['ranking-periods'][0]; pid=per['id']
    per.update(code=f'KXH-DEMO-{n:02d}',name=ten,description='Dữ liệu demo (cập nhật '+STAMP.replace('T',' ')+'): kỳ chỉ gồm CSDL ngân sách nhà nước của Bộ Tài chính.',startDate='2026-11-01T00:00:00.000Z',endDate='2027-02-28T00:00:00.000Z')
    if agg_status:
        a=out['appeal-aggregations'][0]; a.update(id=f'56000000-0000-4000-8000-0000de{n:02d}0001',periodId=pid,status=agg_status,
            submittedAt='2026-12-15T09:00:00.000Z' if agg_status=='PENDING_APPROVAL' else None, submittedBy=a['submittedBy'] if agg_status=='PENDING_APPROVAL' else None,
            createdAt='2026-12-14T09:00:00.000Z',updatedAt='2026-12-15T09:00:00.000Z')
        a['history']=a['history'][:1] if agg_status=='DRAFT' else a['history']
        for h in a['history']: h['id']=h['id'][:-6]+f'de{n:02d}'+h['id'][-2:]; h['createdAt']='2026-12-15T09:00:00.000Z'
        if 'details' in a['history'][-1] and a['history'][-1]['details'] and 'submittedCsdlCount' in a['history'][-1]['details']: a['history'][-1]['details'].update(submittedCsdlCount=1,totalCsdlCount=1)
    it=out['appeal-items'][0]
    it['responseDeadline']='2026-12-28T23:59:59.999Z'; b=out['appeal-batches'][0]; b['deadline']='2026-12-28T23:59:59.999Z'
    ap=it['appeals'][0]; ap['content']='Bộ Tài chính đề nghị xem xét lại điểm tiêu chí "% luồng dữ liệu bắt buộc kết nối đúng hạn": số liệu tháng 11/2026 đạt 96% (biên bản đối soát NDOP kèm theo).'
    ap['files'][0]['fileName']='Minh-chung-giai-trinh-NSNN-BTC.pdf'
    H=it['histories']
    if item_status in ('RESPONDED','PROCESSED'):
        it['submittedAt']='2026-12-14T10:00:00.000Z'; ap.update(status='SUBMITTED',submittedAt='2026-12-14T10:00:00.000Z')
        H.append({'id':H[-1]['id'][:-2]+'03','action':'SUBMITTED','actorId':H[-1]['actorId'],'fromStatus':'RESPONDING','toStatus':'RESPONDED','reason':None,'details':None,'createdAt':'2026-12-14T10:00:00.000Z'})
        if item_status=='RESPONDED': ap.update(reviewComment='Minh chứng phù hợp số liệu NDOP; đề xuất chấp nhận.')
    if item_status=='PROCESSED':
        ap.update(status='ACCEPTED',finalScore=ap['proposedScore'],reviewComment='Chấp nhận giải trình theo minh chứng đính kèm.',reviewedBy='e0000000-0000-4000-8000-000000000002',reviewedAt='2026-12-14T15:00:00.000Z')
        H.append({'id':H[-1]['id'][:-2]+'04','action':'CENTRAL_ACCEPTED','actorId':'e0000000-0000-4000-8000-000000000002','fromStatus':'RESPONDED','toStatus':'PROCESSED','reason':None,'details':None,'createdAt':'2026-12-14T15:00:00.000Z'})
    it['status']=item_status
    for e,arr in out.items():
        for r in arr: add(e,r)
    return pid
for n,tb,stt,ist,ags in [(10,'Chấp thuận / giải trình',9,'RESPONDING',None),(11,'Tổng hợp giải trình',10,'RESPONDED','DRAFT'),(12,'Lãnh đạo phê duyệt KQ chính thức',11,'PROCESSED','PENDING_APPROVAL')]:
    k=mk_ky('XH_CSDL',n,tb,stt,'K-XH-2026-1'); submitted(k); td_ky(k,'dot-tinh-diem-so-bo-approved',daCham=k['doiTuong'],dangCham=[],nguoiGui=C12,ngayGui='2026-12-13T15:00:00',nguoiDuyet=C12LD,ngayDuyet='2026-12-13T17:00:00'); td_kq(k,'m06-tw-da-cham')
    legacy(n,k['ten'],ist,ags)
k=mk_ky('XH_CSDL',13,'Công bố kỳ xếp hạng',12,'K-XH-2026-1'); submitted(k); td_ky(k,'dot-tinh-diem-so-bo-approved',daCham=k['doiTuong'],dangCham=[],nguoiGui=C12,ngayGui='2026-12-13T15:00:00',nguoiDuyet=C12LD,ngayDuyet='2026-12-13T17:00:00'); td_kq(k,'m06-tw-da-cham')
m11(k,True,73.27,70.15,72.4,[{'ma':f'TC{i}','ten':f'Tiêu chí {i}','nhom':['Tiêu chí về dữ liệu']*3+['Tiêu chí về vận hành']*3+['Tiêu chí về an toàn và khai thác']*2 and (['Tiêu chí về dữ liệu']*3+['Tiêu chí về vận hành']*3+['Tiêu chí về an toàn và khai thác']*2)[i-1],'tuCham':t,'tw':w,'cuoi':c} for i,(t,w,c) in enumerate([(10,9,10),(9,9,9),(8,7,7),(9,9,9),(8,8,8),(10,9,9),(9,8,9),(7,7,7)],1)])
