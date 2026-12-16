# Dữ liệu demo theo từng bước (Bộ Tài chính)

Cập nhật lúc **2026-12-15 22:43 (giờ Việt Nam)**. Mỗi bước là 1 kỳ riêng, phạm vi chỉ Bộ Tài chính (XH: CSDL quốc gia về đăng ký doanh nghiệp; bước giải trình XH dùng CSDL ngân sách nhà nước vì màn này chạy trên dữ liệu mẫu cũ). Hồ sơ nằm ở trạng thái chờ thực hiện, đã điền sẵn, **chưa nộp**.

Nhận biết: tên kỳ `[DEMO] Kỳ xếp hạng CSDL – Bộ Tài chính` / `[DEMO] Kỳ đánh giá mức độ trưởng thành QTDL – Bộ Tài chính` (giống nhau giữa các bước), phân biệt bằng mã kỳ `KXH-DEMO-nn` / `KMT-DEMO-nn` với nn = số bước ở bảng dưới, mọi bản ghi có trường `_demo` (= giờ cập nhật) hoặc mã chứa `DEMO`.

Link gốc: https://ntthuhuyen01-spec.github.io/xep-hang-csdl-prototype/ (ghép phần `#/...` ở cột Link). Nếu không thấy kỳ [DEMO]: Cmd+Shift+R; dữ liệu demo tự nạp thêm vào dữ liệu đã lưu trong trình duyệt, không cần xoá dữ liệu trang.

## Xếp hạng CSDL

| Bước | Màn hình | Đăng nhập | Hồ sơ đang chờ | Link |
|---|---|---|---|---|
| B02 Tự đánh giá | Tự chấm điểm | `bn.canbo.btc` | Phiếu đã chấm đủ 27 tiêu chí + 13 bằng chứng, chưa trình | `#/kiem-soat-va-danh-gia/xep-hang-csdl/tu-cham-diem/ky/K-XH-DEMO-02/P-K-XH-DEMO-02-CSDL_DKDN/cham-diem` |
| B03 Lãnh đạo Bộ, ngành phê duyệt | Tự chấm điểm | `bn.lanhdao.btc` | Phiếu chờ lãnh đạo ký duyệt & gửi TW | `#/kiem-soat-va-danh-gia/xep-hang-csdl/tu-cham-diem/ky/K-XH-DEMO-03/P-K-XH-DEMO-03-CSDL_DKDN` |
| B04 Tính điểm tổng hợp | Tính điểm và tổng hợp | `c12.thamdinh` | Phiếu thẩm định đã nhập kết quả + lý do, chưa Hoàn thành chấm | `#/kiem-soat-va-danh-gia/xep-hang-csdl/tinh-diem-va-tong-hop/ky/K-XH-DEMO-04/P-K-XH-DEMO-04-CSDL_DKDN` |
| B05 Bổ sung theo yêu cầu phối hợp | Danh sách yêu cầu bổ sung | `bn.canbo.btc` | YCBS-DEMO-X05 đang bổ sung; BTC đã tải tệp bổ sung, chưa phản hồi | `#/kiem-soat-va-danh-gia/xep-hang-csdl/gui-yeu-cau-phoi-hop/YCBS-DEMO-X05` |
| B06 Thành lập đoàn kiểm tra | Đoàn kiểm tra độc lập | `c12.taolap` | Đoàn DKT-DEMO-XH-06 Nháp (đủ thành viên, phạm vi), chưa gửi duyệt | `#/kiem-soat-va-danh-gia/xep-hang-csdl/quan-ly-doan-kiem-tra/DKT-DEMO-XH-06` |
| B07 Kiểm tra trực tiếp, chấm điểm | Đoàn kiểm tra độc lập | `doan.91.2 (mật khẩu tạm Dm@912kQ7x)` | Đoàn đang thực hiện; kết quả kiểm tra + biên bản đã nhập, chưa gửi Trưởng đoàn | `#/kiem-soat-va-danh-gia/xep-hang-csdl/quan-ly-doan-kiem-tra/DKT-DEMO-XH-07` |
| B08 Lãnh đạo phê duyệt KQ sơ bộ | Tính điểm và tổng hợp | `c12.lanhdao` | Đợt tính điểm chờ phê duyệt | `#/kiem-soat-va-danh-gia/xep-hang-csdl/tinh-diem-va-tong-hop/ky/K-XH-DEMO-08` |
| B09 Khóa và gửi KQ sơ bộ | Kết quả chấm điểm sơ bộ | `c12.thamdinh` | Căn cứ pháp lý đã điền, chưa gửi phê duyệt | `#/kiem-soat-va-danh-gia/xep-hang-csdl/khoa-ket-qua-cham-diem/K-XH-DEMO-09` |
| B10 Chấp thuận / giải trình | Giải trình kết quả theo yêu cầu | `bn.canbo.btc` | CSDL ngân sách nhà nước: giải trình đã soạn + minh chứng, chưa gửi | `#/kiem-soat-va-danh-gia/xep-hang-csdl/giai-trinh-ket-qua/ky/51000000-0000-4000-8000-000000de1005` |
| B11 Tổng hợp giải trình | Tổng hợp kết quả giải trình | `c12.thamdinh` | Bộ đã gửi giải trình; ý kiến xem xét đã ghi, chưa kết luận | `#/kiem-soat-va-danh-gia/xep-hang-csdl/tong-hop-giai-trinh/b2000000-0000-4000-8000-000000de1116` |
| B12 Lãnh đạo phê duyệt KQ chính thức | Tổng hợp kết quả giải trình | `c12.lanhdao` | Tổng hợp giải trình chờ phê duyệt | `#/kiem-soat-va-danh-gia/xep-hang-csdl/tong-hop-giai-trinh/b2000000-0000-4000-8000-000000de1216` |
| B13 Công bố kỳ xếp hạng | Xếp loại và công bố | `c12.taolap` | Thông tin công bố + văn bản pháp lý đã điền, chưa gửi duyệt | `#/kiem-soat-va-danh-gia/xep-hang-csdl/xep-loai-va-cong-bo/m11-ky-demo-xh-13` |

## Đánh giá mức độ trưởng thành

| Bước | Màn hình | Đăng nhập | Hồ sơ đang chờ | Link |
|---|---|---|---|---|
| B02 Tự đánh giá 16 chỉ số | Tự chấm điểm | `bn.canbo.btc` | Đủ 16 chỉ số + 16 bằng chứng + Báo cáo tóm tắt và tệp đính kèm, chưa trình | `#/kiem-soat-va-danh-gia/xep-hang-csdl/tu-cham-diem/ky/K-MTT-DEMO-02/P-K-MTT-DEMO-02-DV-BO-BTC/cham-diem` |
| B03 Lãnh đạo Bộ, ngành ký số | Tự chấm điểm | `bn.lanhdao.btc` | Phiếu chờ lãnh đạo ký số | `#/kiem-soat-va-danh-gia/xep-hang-csdl/tu-cham-diem/ky/K-MTT-DEMO-03/P-K-MTT-DEMO-03-DV-BO-BTC` |
| B05 Thẩm định hồ sơ, chấm điểm | Tính điểm và tổng hợp | `c12.thamdinh` | Mức thẩm định + lý do đã nhập, chưa Hoàn thành chấm | `#/kiem-soat-va-danh-gia/xep-hang-csdl/tinh-diem-va-tong-hop/ky/K-MTT-DEMO-05/P-K-MTT-DEMO-05-DV-BO-BTC` |
| B06 Bổ sung bằng chứng | Danh sách yêu cầu bổ sung | `bn.canbo.btc` | YCBS-DEMO-M06 (CS03, CS05); BTC đã tải tệp bổ sung, chưa phản hồi | `#/kiem-soat-va-danh-gia/xep-hang-csdl/gui-yeu-cau-phoi-hop/YCBS-DEMO-M06` |
| B07 Thành lập đoàn kiểm tra | Kiểm tra thực địa | `c12.taolap` | Đoàn DKT-DEMO-MTT-07 Nháp, chưa gửi duyệt | `#/kiem-soat-va-danh-gia/xep-hang-csdl/quan-ly-doan-kiem-tra/DKT-DEMO-MTT-07` |
| B08 Kiểm tra thực địa | Kiểm tra thực địa | `doan.93.2 (mật khẩu tạm Dm@932kQ7x)` | Kết quả kiểm tra + biên bản đã nhập, chưa gửi Trưởng đoàn | `#/kiem-soat-va-danh-gia/xep-hang-csdl/quan-ly-doan-kiem-tra/DKT-DEMO-MTT-08` |
| B09 Tổng hợp, hiệu chỉnh điểm | Tính điểm và tổng hợp | `c12.thamdinh` | Đã chấm xong, chưa Gửi phê duyệt | `#/kiem-soat-va-danh-gia/xep-hang-csdl/tinh-diem-va-tong-hop/ky/K-MTT-DEMO-09` |
| B10 Lãnh đạo phê duyệt KQ sơ bộ | Tính điểm và tổng hợp | `c12.lanhdao` | Đợt tính điểm chờ phê duyệt | `#/kiem-soat-va-danh-gia/xep-hang-csdl/tinh-diem-va-tong-hop/ky/K-MTT-DEMO-10` |
| B11 Khóa và gửi KQ sơ bộ | Kết quả chấm điểm sơ bộ | `c12.thamdinh` | Căn cứ pháp lý đã điền, chưa gửi phê duyệt | `#/kiem-soat-va-danh-gia/xep-hang-csdl/khoa-ket-qua-cham-diem/K-MTT-DEMO-11` |
| B12 Chấp thuận / khiếu nại | Giải trình kết quả theo yêu cầu | `bn.canbo.btc` | Khiếu nại 3 chỉ số (CS03, CS07, CS14) đã soạn + minh chứng, chưa gửi | `#/kiem-soat-va-danh-gia/xep-hang-csdl/giai-trinh-ket-qua/muc-truong-thanh/ky/m09-ky-demo-12/m09-dt-demo-12` |
| B13 Xem xét khiếu nại | Tổng hợp kết quả giải trình | `c12.thamdinh` | Bộ đã gửi khiếu nại; kết luận + phản hồi C12 đã điền sẵn, chưa gửi | `#/kiem-soat-va-danh-gia/xep-hang-csdl/tong-hop-giai-trinh/muc-truong-thanh/ky/m09-ky-demo-13` |
| B14 Trình Hội đồng | Tổng hợp kết quả giải trình | `c12.thamdinh` | Tổng hợp đã duyệt, Hội đồng đã thành lập; chưa bấm Trình Hội đồng | `#/kiem-soat-va-danh-gia/xep-hang-csdl/tong-hop-giai-trinh/muc-truong-thanh/ky/m09-ky-demo-14` |
| B15 Hội đồng phê duyệt KQ chính thức | Hội đồng thẩm định | `hddemo15.chutich (mật khẩu tạm Hd#150kQ8x)` | Hội đồng Chờ thông qua, đã có kết quả của Bộ Tài chính | `#/kiem-soat-va-danh-gia/xep-hang-csdl/hoi-dong-tham-dinh/m10-phien-demo-15` |
| B16 Công bố kết quả | Xếp loại và công bố | `c12.taolap` | Thông tin công bố đã điền, chưa gửi duyệt. Báo cáo theo cơ quan + Kế hoạch nâng cấp (Nháp) của kỳ này cũng sẵn | `#/kiem-soat-va-danh-gia/xep-hang-csdl/xep-loai-va-cong-bo/m11-ky-demo-mtt-16` |

## Xoá dữ liệu demo sau buổi demo

Chạy `python3 _handoff/scripts/demo_remove.py` ở gốc repo rồi commit + push (một thay đổi duy nhất trong `index.html`):

- Xoá khối `<script id="xh-demo-seed">` (toàn bộ dữ liệu demo).
- Thay bằng khối `<script id="xh-demo-cleanup">`: lần mở trang tiếp theo, trình duyệt tự gỡ mọi bản ghi demo đã lưu (kể cả bản ghi phát sinh khi bấm thử trong buổi demo), không xoá dữ liệu khác.
- Hai móc nhỏ `window.xhDemo` (lúc nạp dữ liệu mẫu) và `window.xhDemoSkip` (Báo cáo theo cơ quan/Kế hoạch) tự vô hiệu khi không còn khối demo.

Script sinh dữ liệu: `_handoff/scripts/demo_gen/` (gen.py, steps.py, demo.js, build.py).

## Bổ sung 16/12/2026 09:00 – bộ ngành đang giải trình (MTT)
Kỳ KMT-DEMO-12 (màn Giải trình kết quả theo yêu cầu) có thêm 5 đơn vị ngoài Bộ Tài chính: Bộ Công an, Bộ Y tế, UBND TP Hà Nội ở trạng thái **Đang phản hồi** (đã lưu nháp 1–2 chỉ số đề xuất), Bộ Tư pháp và UBND TP Hồ Chí Minh ở trạng thái **YC Bộ/Ngành phản hồi** (chưa giải trình). Hạn 24/12/2026. Mở đối tượng (nút xem) → bảng chỉ số có nút **Giải trình** từng dòng, và các nút Đồng ý tất cả / Lưu nháp / Gửi phản hồi. Đăng nhập superadmin thấy cả 6 đơn vị; bn.lanhdao.bca chỉ thấy Bộ Công an; bn.canbo.btc chỉ thấy Bộ Tài chính. Mã bản ghi: m09-dt-demo-12-1 … -5 (được demo_remove.py xoá cùng các dữ liệu demo khác).
