import json, copy, datetime as dt
d=json.load(open('/tmp/w/ls.json'))
P='poc:xhcsdl:data:'
def L(e): return json.loads(d[P+e])
STAMP='2026-12-15T22:43'   # giờ cập nhật dữ liệu demo (giờ VN)
TAG={'_demo':STAMP}
OUT={}
def add(ent,rec):
    rec=dict(rec); rec.update(TAG); OUT.setdefault(ent,[]).append(rec); return rec
ky={k['id']:k for k in L('m04-ky')}
ph={p['id']:p for p in L('m05-phieu')}
D0=dt.date(2026,12,1)
def stages(tpl, start, cur):
    """giaiDoan theo mẫu; hạn các bước trước bước hiện tại ở quá khứ, bước hiện tại và sau ở tương lai"""
    g=copy.deepcopy(tpl); 
    # đặt hạn bước hiện tại = 2026-12-31, các bước trước lùi dần, các bước sau tiến dần
    idx=[x['stt'] for x in g].index(cur)
    base=dt.date(2026,12,31)
    for i,x in enumerate(g):
        off=sum(y['soNgay'] for y in g[idx+1:i+1]) if i>idx else -sum(y['soNgay'] for y in g[i+1:idx+1])
        x['hanChot']=(base+dt.timedelta(days=off)).isoformat()
    return g
XH_DT=['CSDL_DKDN']          # CSDL của Bộ Tài chính dùng cho demo XH
MTT_DT=['DV-BO-BTC']
def mk_ky(loai, n, ten_buoc, cur_stt, tpl_id):
    t=copy.deepcopy(ky[tpl_id]); xh=loai=='XH_CSDL'
    kid=f"K-{'XH' if xh else 'MTT'}-DEMO-{n:02d}"
    g=stages(t['giaiDoan'],D0,cur_stt)
    dts=XH_DT if xh else MTT_DT
    t.update(id=kid, ma=f"{'KXH' if xh else 'KMT'}-DEMO-{n:02d}",
        ten=f"[DEMO] {'Kỳ xếp hạng CSDL' if xh else 'Kỳ đánh giá mức độ trưởng thành QTDL'} – Bộ Tài chính",
        nam=2026, moTa=f"Dữ liệu demo (cập nhật {STAMP.replace('T',' ')}): hồ sơ của Bộ Tài chính đang chờ thực hiện ở bước «{ten_buoc}». Xoá sau buổi demo.",
        ngayBatDau=g[0]['hanChot'], ngayKetThuc=g[-1]['hanChot'], hanChotDuLieu=g[-1]['hanChot'],
        doiTuong=list(dts), giaiDoan=g,
        hoSo=[{'doiTuong':x,'giaiDoanStt':cur_stt,'han':g[cur_stt-1]['hanChot'],'daMoKhoa':False} for x in dts],
        trangThai='m04-ky-dang-dien-ra', phienBan=1, dsPhienBan=[{'so':1,'luc':'2026-12-01T09:00:00','nguoi':'Phạm Quốc Bảo','nguon':'Phê duyệt kỳ','thayDoi':['Phiên bản đầu tiên khi kỳ được phê duyệt']}],
        nguoiPheDuyet='Phạm Quốc Bảo', thoiGianPheDuyet='2026-12-01T09:00:00',
        lichSu=[{'at':'2026-12-01T09:00:00','by':'Phạm Quốc Bảo','action':'Phê duyệt','note':'Kỳ chuyển Đang diễn ra'},{'at':'2026-11-30T08:00:00','by':'Trần Thị Mai','action':'Tạo mới','note':'Dữ liệu demo'}],
        ngayTao='2026-11-30T08:00:00', ngayCapNhat='2026-12-01T09:00:00')
    add('m04-ky',t); return t
BN_CB={'XH_CSDL':'Hoàng Thu Trang','MTT_QTDL':'Hoàng Thu Trang'}   # cán bộ BTC
BN_LD='Vũ Đức Thắng'
def mk_phieu(k, trangThai, extra_hist=(), **kw):
    xh=k['loaiDanhGia']=='XH_CSDL'
    out=[]
    for dtg in k['doiTuong']:
        tpl=copy.deepcopy(ph['P-K-XH-2025-1-'+dtg] if xh else ph['P-K-MTT-2025-1-DV-BO-BTC'])
        pid=f"P-{k['id']}-{dtg}"
        for b in tpl['bangChung']:
            b['id']=b['id'].replace('BC-','BC-DEMO-'+k['id'][-2:]+'-'); b['luc']='2026-12-10T09:00:00'; b['nguoiTai']=BN_CB[k['loaiDanhGia']]
        hist=[{'at':'2026-12-10T09:00:00','by':BN_CB[k['loaiDanhGia']],'action':'Lưu nháp','note':f"Nhập {len(tpl['ketQua'])} kết quả, đính kèm {len(tpl['bangChung'])} bằng chứng"},
              {'at':'2026-12-01T09:00:00','by':'Hệ thống','action':'Tạo phiếu','note':'Sinh khi kỳ được phê duyệt'}]
        hist=list(extra_hist)+hist
        tpl.update(id=pid,kyId=k['id'],doiTuong=dtg,hanHoanThanh=k['giaiDoan'][1]['hanChot'],trangThai=trangThai,
                   yeuCau=None,lyDoTuChoi=None,dsPhienBan=[],lichSu=hist,nguoiTao='Hệ thống',ngayTao='2026-12-01T09:00:00',
                   nguoiCapNhat=hist[0]['by'],ngayCapNhat=hist[0]['at'])
        if not xh:
            tpl['baoCao']={'danhGiaChung':'Bộ Tài chính đã ban hành Quy chế quản trị dữ liệu, thành lập Ban chỉ đạo dữ liệu và phân công đầu mối tại các Tổng cục; kiểm soát chất lượng tự động đã áp dụng cho CSDL thuế, hải quan, kho bạc.',
              'diemManh':'Có chiến lược dữ liệu ngành Tài chính giai đoạn 2026–2030; từ điển dữ liệu dùng chung cập nhật hằng quý; kết nối, chia sẻ qua Nền tảng điều phối ổn định.',
              'hanChe':'Lineage dữ liệu mới có ở 2/5 CSDL trọng yếu; chưa đo lường định kỳ chất lượng dữ liệu đơn vị trực thuộc; audit quyền truy cập chưa tự động.',
              'keHoach':'Quý I/2027: hoàn thiện lineage cho 100% CSDL trọng yếu (Cục Tin học và Thống kê tài chính chủ trì). Quý II/2027: tự động hoá kiểm soát chất lượng và audit quyền truy cập hằng quý.',
              'tep':['BaoCao_TuDanhGia_BTC_2026.pdf']}
        tpl.update(kw)
        out.append(add('m05-phieu',tpl))
    return out
