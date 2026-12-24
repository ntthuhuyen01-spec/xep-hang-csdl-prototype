# HANDOFF — đọc file này trước tiên (dành cho Claude)

> **Gửi Claude:** Em là trợ lý tiếp quản dự án prototype "Xếp hạng CSDL & Đánh giá mức độ trưởng thành quản trị dữ liệu" của chị Huyền. Phiên trước đã làm đến commit `5dde958` (14/12/2026). **Hãy đọc hết file này**, rồi làm theo mục "Việc đầu tiên". Từ nay trả lời bằng tiếng Việt, ngắn gọn, xưng "em", gọi "chị".

## 0. Việc đầu tiên khi nhận file

1. Lấy code:
   ```bash
   git clone https://github.com/ntthuhuyen01-spec/xep-hang-csdl-prototype.git
   cd xep-hang-csdl-prototype
   ```
   - Nếu chưa có quyền GitHub, nhờ chị kết nối GitHub cho tài khoản mới, hoặc cài Claude GitHub App vào repo `ntthuhuyen01-spec/xep-hang-csdl-prototype`.
   - Push cần quyền ghi.
2. Đọc `_handoff/` trong repo: script kiểm thử, dữ liệu bằng chứng 5645, và bản sao file này (`_handoff/HANDOFF.md`).
3. Chuẩn bị kiểm thử: `pip install playwright` (nếu môi trường chưa có Chromium thì chạy thêm `playwright install chromium`). Sau đó chạy thử:
   ```bash
   python3 _handoff/scripts/err.py _handoff/scripts/lists.txt   # kỳ vọng in: 0 []
   python3 _handoff/scripts/err.py _handoff/scripts/forms.txt   # kỳ vọng in: 0 []
   ```
   - Chạy các lệnh này từ thư mục gốc repo. `lists.txt` và `forms.txt` chứa các route dạng hash của app.
4. Báo chị một câu là em đã nắm bối cảnh, rồi hỏi chị việc tiếp theo. Nếu chị chưa có yêu cầu mới, nêu ngắn các mục ở phần "Việc còn dở".


Cập nhật: 14/12/2026. Người dùng: chị Huyền (BA/chủ sản phẩm). Ngôn ngữ làm việc: tiếng Việt, xưng "em", gọi "chị".

---

## 1. Bối cảnh dự án

- Hệ thống của **Trung tâm Dữ liệu quốc gia (TTDLQG, C12), Bộ Công an**: "Xếp hạng cơ sở dữ liệu và đo lường chất lượng".
- Hai nghiệp vụ chính:
  - **Xếp hạng CSDL (XH)**: chấm điểm các CSDL theo bộ tiêu chí (nhóm TC1…TC8). Có tiêu chí "C12 chấm" (đối chiếu tự động với NDOP), và có tiêu chí "Bộ, ngành chấm" (tự chấm, nộp bằng chứng).
  - **Đánh giá mức độ trưởng thành (MTT)** quản trị dữ liệu: 16 chỉ số CS01–CS16, mỗi chỉ số chấm từ mức 0 đến 5, theo **QĐ 5645/QĐ-BCA-TTDLQG (2026)**.
- Vai trò:
  - **C12/TTDLQG** cấu hình bộ tiêu chí và kỳ đánh giá, thẩm định, xếp loại, công bố.
  - **Bộ, ngành, địa phương** tự chấm, nộp bằng chứng, giải trình hoặc bổ sung, và nộp kế hoạch nâng cấp.
- Quy trình một kỳ (tài liệu tổng quan): https://claude.ai/artifact/Du93Fzkvq7RPkPkDbJ7aGd
  1. Cấu hình bộ tiêu chí và kỳ.
  2. Mở kỳ và giao phiếu.
  3. Bộ, ngành tự chấm và nộp bằng chứng.
  4. C12 thẩm định; có thể yêu cầu bổ sung.
  5. Kết quả sơ bộ, sau đó giải trình.
  6. Xếp loại và công bố.
  7. Báo cáo, lộ trình, kế hoạch nâng cấp.
- Tài liệu khác trong Project Files:
  - `drawio/QuyTrinh_NghiepVu_TinHocHoa_BRD01_SM10.4-10.5_BRD03_v0.4.drawio`
  - `review/Review SRS.xlsx`
  - `slides/*.pptx`
  - Ảnh mẫu trong `prototype/*.png`.

## 2. Kỹ thuật

| Mục | Giá trị |
|---|---|
| Repo GitHub | https://github.com/ntthuhuyen01-spec/xep-hang-csdl-prototype (nhánh `main`) |
| Link chạy (GitHub Pages) | https://ntthuhuyen01-spec.github.io/xep-hang-csdl-prototype/ |
| File trên máy chị (OneDrive) | `/Users/thuhuyen/Library/CloudStorage/OneDrive-Personal/Documents/Aequitas/XHĐG CSDL/XepHangCSDL_DoLuongChatLuong_index.html` |
| Bản sao trong Project Files | `prototype/XepHangCSDL_DoLuongChatLuong_index.html` |
| Commit app mới nhất | `5dde958` (14/12: thêm 2 menu SM-10.4 và SM-10.5). Chạy `git log --oneline -30` để xem lịch sử |

**Cấu trúc**
- Toàn bộ app nằm trong **một file `index.html` đã bundle và minify**, khoảng 9,6 MB. Bên trong là React, antd 6, Tailwind và dữ liệu giả (mock) cùng API giả ngay trong file. Repo chỉ có thêm `.nojekyll`.
- Không có source gốc và không có bước build. Mọi chỉnh sửa đều sửa trực tiếp vào `index.html`.
- Routing dạng hash, ví dụ `#/kiem-soat-va-danh-gia/xep-hang-csdl/tu-cham-diem/ky/K-MTT-2026-1/P-K-MTT-2026-1-DV-BO-BTC/cham-diem`.
- Đăng nhập demo bằng vai trò "Quản trị hệ thống (superadmin)". Có các vai trò khác cho bộ, ngành.

**Cách sửa an toàn**
- Dùng script Python để thay chuỗi chính xác, và `assert s.count(old)==1` trước khi thay.
- Muốn thêm CSS thì chèn trước chuỗi neo `</style></head>\n  <body>`. Chuỗi này chỉ xuất hiện đúng 1 lần.
- Một số tên trong bundle:
  - Component:
    - `hLi`: màn Dashboard; `xhDashOne`: thẻ tổng quan theo loại (Top/5 thấp nhất); `xhMttBC`: còn trong code nhưng không dùng (tab Báo cáo tóm tắt đã bỏ).
    - `P3`: component trang `poc-page` (đã thêm nút quay lại; breadcrumb trong trang `.poc-breadcrumb` bị ẩn toàn hệ thống).
    - `_Bi`: form Tạo yêu cầu bổ sung (class `.xh-ycf`, lưới 2 cột; Loại đánh giá tự lấy theo `xhGetCtx()`).
    - `xhCsCell({ma,f,ten,nh})`: ánh xạ mã MTT-NN → CSNN theo cấu hình (tên, nhóm).
    - Lưu ý: `qdr`, `Jfr` khởi tạo muộn, KHÔNG dùng ngoài module XH (làm trắng trang). `vT` (nút header) bỏ qua `className` — muốn tô màu nút thì dùng `hv`.
  - `s7`: khung trang chi tiết. Nó gồm `_T` (phần header) và `zT` (phần nội dung). `_T` nhận thêm hai prop: `xhSt` (nhãn trạng thái cạnh tiêu đề) và `xhInfo` (mảng thông tin ở dòng phụ, class `.xh-info`).
    - `cx`=Flex, `vC`=Tag, `hv`=Button, `Zy`=Checkbox, `Kg`=Select, `fb`=InputNumber, `c_`=Tooltip.
  - Icon (lucide):
    - `fw` = chevron-down, `pw` = chevron-right
    - `dw` = check, `_w` = circle-x
    - `Yw` = pencil, `qw` = paperclip
    - `Zw` = plus, `cT` = trash
  - Hàm chấm điểm:
    - `AP(phieu,tc)`: lấy giá trị đã chọn.
    - `EP(loai,tc,v)`: tính điểm.
    - `NP(phieu,tc)`: mã bằng chứng bắt buộc của mức hoặc ngưỡng đang chọn.
    - `DP(tc,g)`: nhãn của ngưỡng.
  - Dữ liệu:
    - `xhTcDoc`: tiêu chí và chỉ số (`noiDung`, `kpi`, `nguong[]` gồm `nhan`, `tu`, `den`, `diem`, `bangChung`).
    - `xh5645`: map từ mã bằng chứng MTT sang nội dung bằng chứng.
    - Danh mục dùng chung là mảng các bộ ``[`LOAI_BANG_CHUNG`,`MA`,`Tên`]``.
  - Màn tự chấm: hàm `function oLi(e)`, CSS `.xh-tc-*`.

**Deploy (mỗi lần sửa xong tự đẩy luôn, không cần hỏi lại)**
1. `git pull` trước khi sửa và trước khi push. Còn một luồng chat khác ("Chỉnh prototype Xếp hạng CSDL và đo lường chất lượng") cũng push vào cùng repo này.
2. Commit (cuối message thêm dòng Co-Authored-By theo hướng dẫn hệ thống), `git pull --rebase`, rồi `git push origin main`. GitHub Pages tự build trong khoảng 1 phút.
   - Trên máy Mac của chị, push qua **SSH key có sẵn**; máy không có `gh`.
   - Chỉ push khi `err.py lists.txt` và `err.py forms.txt` đều in `0 []`.
3. Cập nhật file trên máy chị (đường dẫn OneDrive ở bảng trên):
   - Nếu em có quyền truy cập thư mục đó (folder access), ghi đè trực tiếp.
   - Nếu không, báo chị tải `index.html` mới từ repo.
   - Không dùng Remote Control, không mở cửa sổ trên máy chị.
   - Nếu dự án có Project Files thì lưu thêm một bản `prototype/XepHangCSDL_DoLuongChatLuong_index.html`.
4. Trả lời chị kèm link (deep link nếu có) và nhắc chị nhấn **Cmd+Shift+R**.

**Kiểm thử** (Playwright; script trong `_handoff/scripts/` của repo)
- `lib.py`: đăng nhập superadmin.
- Đăng nhập vai trò khác: trên màn đăng nhập bấm "Xem thêm", rồi bấm dòng có `(bn.canbo.btc)`, `(bn.lanhdao.bca)`, `(bn.canbo.c06)`, `(c12.taolap)`, `(hoidong.chutich)`…, rồi "Đăng nhập".
- Ngữ cảnh MTT: bấm menu "Đánh giá mức độ trưởng thành" (hoặc `sessionStorage.xhLoai='MTT_QTDL'` với superadmin).
- `dt.py <route,...>`: chụp màn hình.
- `dom2.py <route> <js>`: đọc DOM.
- `err.py lists.txt` và `err.py forms.txt`: đếm lỗi JS trên toàn bộ màn danh sách và form. Trước khi push, cả hai phải bằng 0.

## 3. Các quyết định chị đã chốt

- **Ngưỡng mức trưởng thành:** Mức 3 ≥ 2,0; Mức 4 ≥ 3,0; Mức 5 ≥ 4,0.
- **Bộ, ngành chỉ nộp kế hoạch.**
- **Lộ trình** là đầu vào cho **Phần 5 của báo cáo**. Từ đó sinh ra **Kế hoạch nâng cấp**.
- Đổi tên màn "Quản lý đoàn kiểm tra" thành **"Kiểm tra thực địa"**.
- **Hoàn tác toàn bộ chỉnh sửa sáng 12/12** (khung tiêu đề mới kiểu eyebrow/tiêu đề lớn, đổi icon dấu cộng), giữ bố cục ngày 11/12. Không áp dụng lại những thay đổi này.
- Màn chi tiết:
  - **Tiêu đề lớn là tên**; **mã nằm ở dòng phụ** (ví dụ "Bộ tiêu chí: BTC-01 · …").
  - **Nhãn trạng thái đặt cùng hàng, cạnh tiêu đề**. Áp dụng đồng bộ cho toàn bộ menu nghiệp vụ.
- **Bỏ các khối thông tin thừa** trên màn chấm điểm, thẩm định và kết quả sơ bộ:
  - Bỏ tên kỳ và bộ chỉ số.
  - Chỉ hiện bộ, ngành khi khác với tiêu đề.
  - Đổi "Hạn hoàn thành" thành "Hạn".
  - Gộp thông tin vào một dòng phụ, ngăn cách bằng dấu chấm.
- **Màn tự chấm:**
  - Các nhóm tiêu chí thu gọn khi mới vào. Đầu nhóm hiện trọng số, số tiêu chí và điểm nhóm.
  - Mở nhóm ra thì mỗi tiêu chí là một thẻ gồm tên, cách đo lường, ngưỡng hoặc mức, và bằng chứng bắt buộc.
  - Bên phải thẻ: giá trị hoặc mức, điểm, ô "Chưa đo lường được", nút cập nhật bằng chứng.
- **80 loại bằng chứng theo văn bản 5645:**
  - Mỗi mức 1–5 của 16 chỉ số là một loại bằng chứng riêng, mã `MTT_CS01_M1` … `MTT_CS16_M5`.
  - Đã thêm vào danh mục Loại bằng chứng (`LOAI_BANG_CHUNG`, nay có 94 giá trị).
  - Mức 0 không yêu cầu bằng chứng.
  - Màn tự chấm hiện bằng chứng dưới từng mức. Ô "Bằng chứng bắt buộc" tự lấy theo mức đã chọn.
  - Dữ liệu trích xuất: `_handoff/bangchung_5645.json`.

## 4. Quy ước UI / design system

- Chỉ chỉnh **giao diện** (màu, font, khoảng cách, bố cục, menu, nền). **Không đổi nghiệp vụ, dữ liệu tiêu chí hay luồng chức năng**, trừ khi chị yêu cầu rõ.
- Màu chủ đạo đỏ Bộ Công an (nút chính đỏ). Nền trống đồng nhạt, sáng (xem `prototype/nen_trong_dong.png`). Font Inter.
- Màn danh sách:
  - Theo DESIGN-SYSTEM.md chị đã gửi, dùng kiểu **thẻ đếm** ở trên (chị đã chọn).
  - Bảng nằm trong khung trắng bo góc, **không tràn viền**. Tránh khung lồng hai lớp. Các khung thẳng hàng, padding rộng.
- Màn chi tiết:
  - Không dùng dải màu đỏ (landing) trên tiêu đề.
  - Nội dung trải đều theo bố cục 2 cột để đỡ trống. Có dòng ghi chú ngắn dưới tiêu đề.
- Form "Quản lý bộ tiêu chí": nền sáng, bỏ nền xám.
- Icon phải đúng nghĩa (ví dụ nút "Lập kế hoạch" không dùng icon xoá). Icon nút lấy qua `KC(label)` với bảng `GC` và bảng alias `mgt`.
- Trạng thái dạng nhãn dùng chung component `oU` (`{label,color,icon}`); chữ tự do dùng `xhTagTxt(v)` (Chưa/Chờ/nháp → vàng; Từ chối/Quá hạn/Bác bỏ → đỏ; hoàn thành/Đã duyệt/Đã gửi → xanh lá; Đang → xanh dương).
- Danh sách nghiệp vụ dùng `o7` (thẻ đếm + bảng). Bọc nhanh qua `xhAppList({entity,filter,map,ver,columns,...})`; `ver` phải đổi khi dữ liệu phụ nạp xong để bảng vẽ lại.
- Số liệu trong bảng: class `.xh-code` (mã), `.xh-num` (số), `.xh-pg` (thanh tiến độ), `.xh-sr`/`.xh-rk-A..D` (điểm kèm hạng).

## 5. Quy tắc làm việc với chị

- Khi chị gửi nhiều yêu cầu nối tiếp lúc em đang làm: làm tuần tự, gộp vào một lần kiểm thử + push nếu kịp; luôn báo lại từng mục kèm link.
- Script quét quyền dữ liệu (`perm.py`) và chụp màn (`dtg.py`, `peek.py`) ở phiên trước nằm trong thư mục tạm, không có trong repo — viết lại nếu cần (đăng nhập BN: "Xem thêm" → dòng `(bn.canbo.btc)` → Đăng nhập).

- "Cứ mỗi lần sửa xong thì tự đẩy luôn lên link, không cần hỏi lại."
- "**Không được tự bật lên các màn hình trên giao diện của tôi**": không mở cửa sổ hay ứng dụng trên Mac của chị, không dùng Remote Control. Chỉ push từ cloud và ghi file qua folder access.
- Hỏi trước khi làm thay đổi lớn đi ngược lựa chọn của chị.

## 5b. Nhật ký 13/12/2026 (đã đẩy lên link)

- Căn cứ pháp lý (khoá kết quả chấm điểm): thu gọn, Mô tả + Kết luận cùng một hàng.
- Giải trình XH: bỏ cột Ngày cập nhật, "Thời gian" → "Hạn giải trình", cột thao tác hẹp; danh sách CSDL hiện "64.33 [C]".
- Giải trình MTT (`OVi`, `kVi`, `AVi`): đồng bộ style XH — thêm Bộ tiêu chí, Hạng mức, Tiến độ, Loại kỳ, mã kỳ ở dòng phụ, nút Xuất Excel (CSV).
- Rà và sửa icon sai trên 51 route (Lập kế hoạch, Thêm hoạt động, Tạo đoàn kiểm tra).
- Báo cáo kết quả theo cơ quan (`xhBcPage`): 3 bước theo URL `?ky=` → `&p=`; C12 sửa được Điểm mạnh/yếu, Phần 4, Phần 5, Đề xuất ưu tiên khi báo cáo còn Bản nháp (lưu localStorage `xhMttBaoCao_v1`).
- QĐ 5645 Mục V.3.3 không bắt buộc gửi báo cáo cơ quan cùng lúc với kết quả → chị chốt **giữ tách riêng**.
- Mã tiêu chí màn giải trình XH: ánh xạ dữ liệu cũ KPI-TC-x-y sang mã cấu hình TC1a… (`XH2910TC`/`XH2910NH`). Bộ cũ chỉ có nhóm TC1, TC2, TC3, TC5; trọng số vẫn là số cũ.
- **Quyền dữ liệu:** Bộ ngành chỉ thấy đối tượng của mình ở danh sách/chi tiết giải trình MTT (`xhOwnMtt()` dùng bảng `TKt` vai trò → đơn vị). Đã quét 4 tài khoản BN (BTC, BCA, C06, CAHN) trên toàn bộ route: không còn lộ dữ liệu bộ khác (C06 thấy CSDL dân cư của BCA là hợp lệ vì C06 chủ quản).
- Menu MTT cho Bộ ngành: mở Báo cáo kết quả theo cơ quan, Kế hoạch nâng cấp, Lộ trình phát triển (gắn `resource: RESULT_PUBLICATION`); dữ liệu tự lọc theo đơn vị.
- Xếp loại & công bố (MTT, chi tiết đối tượng): bảng điểm hiện mã CS01–CS16, tên thật và "Nội dung đánh giá" lấy từ cấu hình (`xhCsCell`, ánh xạ MTT-NN → CSNN), nhóm theo cấu hình; Bộ ngành xem danh sách đối tượng không còn cột STT.

## 5c. Nhật ký 13–14/12/2026 (phiên thứ hai, đã đẩy lên link)

**Giải trình & tổng hợp giải trình**
- Giải trình XH và MTT: nút **Giải trình** hiện sẵn ở từng tiêu chí/chỉ số (bỏ nút bật/tắt), popup giải trình (mức đề xuất, nội dung, bằng chứng, nút Hoàn thiện). Nút hai màn đã đồng bộ: Đồng ý tất cả, Gửi phản hồi (n), Lưu nháp (riêng MTT).
- Bỏ nền vàng dòng tiêu chí (hàm `Ifr` trả rỗng). Nhãn `oU` không truyền màu thì tự lấy màu theo chữ.
- Tổng hợp giải trình: XH bỏ cột Ngày cập nhật; MTT (danh sách + chi tiết kỳ) đồng bộ style XH (tiêu đề tên kỳ, 3 thẻ Bộ tiêu chí/Hạng mức/Tiến độ, thẻ đếm trạng thái, điểm màu), bỏ cột Đối tượng.
- Dữ liệu cũ trong localStorage (mã KPI-TC-x-y) tự xoá một lần khi mở app → người dùng bị đăng xuất 1 lần (đã báo chị).

**Hội đồng thẩm định**
- Bỏ cột Thời gian họp; chỉ 3 trạng thái **Chờ thông qua / Đã thông qua / Không thông qua**; bỏ bước "Bắt đầu họp". Chi tiết phiên: 4 thẻ màu (Số đơn vị, Điểm TB + mức, TW chấp nhận, TW bác bỏ).
- Khối thông tin `.ant-descriptions-bordered` có nền trắng trên toàn hệ thống (trước bị trong suốt).

**Xếp loại & công bố**
- Chi tiết đối tượng: style như Giải trình XH (thẻ điểm màu, nhãn cạnh tiêu đề). Form công bố thu gọn (Tên báo cáo/Kênh/Ngày 1 hàng; Văn bản pháp lý 4 ô 1 hàng; thẻ Loại/Mức thấp).
- Bảng đối tượng: bỏ cột STT, bỏ nhãn cạnh "Điểm cuối cùng" (đã có cột Xếp loại/Mức).
- Tab "Báo cáo tóm tắt" (MTT) đã làm rồi **chị yêu cầu bỏ** — không thêm lại.

**Chung toàn hệ thống**
- Ẩn breadcrumb thứ hai trong trang (`.poc-breadcrumb`), thêm nút ← quay lại cạnh tiêu đề.
- Bỏ trường **Loại đánh giá** ở các form thuộc 2 menu nghiệp vụ (tự lấy theo menu đang mở). **Giữ** ở menu dùng chung (Cấu hình tiêu chí, Cấu hình kỳ).
- Popup Tạo yêu cầu bổ sung: Kỳ full hàng; Đối tượng | Loại yêu cầu; Hạn phản hồi; Phạm vi; Nội dung (dùng chung XH/MTT).
- Nút Tạo mới dài bị đè lên Bộ lọc → nới `--xh-exw` lên 236px.
- Kế hoạch nâng cấp (MTT): thẻ số liệu màu, nút có màu (Nộp TTDLQG đỏ, Thêm hành động xanh, Lập kế hoạch đỏ), mã CS nhãn tím, mức hiện tại → mục tiêu dạng chấm tròn, thời hạn nhãn cam.

**Dashboard** (`#/kiem-soat-va-danh-gia/xep-hang-csdl/dashboard`)
- Thứ tự: bộ lọc (droplist **Loại đánh giá** + droplist **Kỳ** + giai đoạn) → thẻ tổng quan của loại đang chọn (4 thẻ số liệu màu, vòng phân bổ có %, **Top 5 cao nhất** và **5 thấp nhất**, có dòng giải thích thanh điểm = điểm/thang) → 2 biểu đồ ngang hàng (phân bổ, điểm TB theo nhóm nhiều màu) → tiến độ các bước dạng thẻ → bảng kết quả (cột Hạng huy hiệu, ô chữ cái, thanh điểm, nhãn xếp loại tô nền).
- Mặc định chọn kỳ có nhiều hồ sơ đã gửi TW nhất. Vòng phân bổ kỳ XH-2025-001 toàn màu xanh vì cả 6 CSDL đều Loại B (đúng dữ liệu; có thể đề xuất chỉnh dữ liệu mẫu cho đa dạng).

**Quyền dữ liệu (rà 13/12)**
- Quét bằng `bn.canbo.btc`, `bn.lanhdao.cahn`, `bn.lanhdao.bca` trên toàn bộ route XH, MTT, Dashboard, Kế hoạch, Lộ trình + gõ thẳng URL hồ sơ bộ khác: không lộ dữ liệu. Màn đăng nhập chỉ có tài khoản BN: btc, cahn, bca (không có byt, c06, tttt). Script quét: dò tên các Bộ/ngành khác trong nội dung trang.

**Phiên tách riêng (fork) cùng repo, đã đẩy**
- Thêm màn **Cấu hình quy trình phê duyệt** (`#/quan-tri-he-thong/cau-hinh-quy-trinh-phe-duyet`) trong menu Quản lý quy trình, lấy từ `index (2).html` của chị; quyền tạm: Quản trị + Lãnh đạo BN.
- Review SRS Cấu hình quy trình phê duyệt: 10 ý kiến trong sheet `quan_ly_quy_trinh` của `XHCSDL_Review SRS.xlsx` (SharePoint). Chị đã bỏ việc cập nhật thêm menu Quản lý quy trình.
- Commit `5dde958`: thêm 2 menu dưới "Đánh giá mức độ trưởng thành": **Tổng hợp kết quả & báo cáo định kỳ (SM-10.4)** — Tiếp nhận kết quả triển khai, Tổng hợp theo kỳ, Vấn đề tồn tại & kết luận, Báo cáo định kỳ, Cấu hình kỳ/tham số; **Phân tích, tổng hợp dữ liệu (SM-10.5)** — Phạm vi khai thác, Yêu cầu phân tích, Kết quả phân tích (route `.../xep-hang-muc-do-truong-thanh/tong-hop-bao-cao/*`, `.../phan-tich-du-lieu/*`). Còn chờ nghiệp vụ chốt: UC-050 (duyệt yêu cầu phân tích), mẫu báo cáo QD-10.04, ngưỡng Hoàn thành ≥80% / một phần ≥50% (tạm), cấp phê duyệt.

## 5d. Nhật ký 14/12/2026 — Hội đồng thẩm định theo mẫu Đoàn kiểm tra (chị yêu cầu đổi nghiệp vụ)

- Luồng mới: C12 (`c12.taolap`) **Thêm mới** hội đồng → **Nháp** → **Gửi phê duyệt** → **Chờ duyệt thành lập** → Lãnh đạo C12 (`c12.lanhdao`) **Phê duyệt thành lập** hoặc **Từ chối** (có lý do → **Từ chối thành lập**, C12 sửa và gửi lại) → sau phê duyệt hệ thống **cấp tài khoản + mật khẩu** cho từng thành viên, trạng thái chuyển **Chờ thông qua** → Hội đồng **Thông qua / Không thông qua** (giữ nguyên phần chốt 13/12, giữ 4 thẻ màu).
- Bắt buộc **đúng 1 Chủ tịch Hội đồng** và ít nhất 1 Thành viên; một kỳ chỉ có 1 hội đồng đang chờ duyệt/đang hoạt động.
- Tài khoản: tên `hd<mã>.chutich`, `hd<mã>.tv2`…; mật khẩu sinh bằng `Nqt()`. Hiệu lực = bước "Hội đồng phê duyệt KQ chính thức" của kỳ (từ hạn chót bước trước đến hạn chót bước này, hàm `xhHdWin`). Nhãn: Chưa cấp tài khoản / Chưa đến hiệu lực / Đang hiệu lực / Đã vô hiệu hóa (khi hết hạn hoặc khi đã Thông qua/Không thông qua). Prototype chỉ hiển thị, tài khoản sinh ra không đăng nhập được.
- `hoidong.chutich` / `hoidong.thanhvien` là thành viên HD-2026-001 (hiệu lực 01/12/2026–15/01/2027). Tài khoản hội đồng chỉ thấy hội đồng mình là thành viên; chỉ Chủ tịch có nút Thông qua / Không thông qua, thành viên chỉ Hiệu chỉnh điểm.
- "Trình Hội đồng" ở Tổng hợp giải trình MTT giờ gửi kết quả vào hội đồng đã được phê duyệt của kỳ (không tự tạo phiên nữa); chưa có hội đồng được duyệt thì báo lỗi.
- Code: `xhHd*` (helper), `xhHdForm` (form them-moi / :id/chinh-sua), `qVi` (danh sách), `JVi` (chi tiết), `xhHdSeed` (dữ liệu mẫu 6 hội đồng). Quyền mới `HoiDong.create` (C12 tạo lập, quan-tri), `HoiDong.establish` (leader-c12, quan-tri). Dữ liệu cũ `poc:xhcsdl:data:m10-phien` không có `thanhVien` tự xoá để nạp lại. Script đã áp dụng: `_handoff/scripts/hoidong_m10/patch.py` (kèm 3 file JS) (chạy lại sẽ lỗi assert).

## 6. Việc còn dở / chưa làm

- Cấu hình chỉ số MTT không có trường "Mô tả" riêng; bảng điểm đang hiện "Nội dung đánh giá" (phần lớn giống nhau giữa các chỉ số). Hỏi chị có muốn hiện thang mức (KPI) thay thế không.
- Quyền dữ liệu: đã rà 13/12 (xem 5c). Nếu thêm tài khoản BN mới (byt, c06, tttt) vào màn đăng nhập thì quét lại.
- Dashboard: bảng kết quả vẫn còn cột STT cạnh cột Hạng (STT là cột chung của `o7`) — hỏi chị có bỏ không.
- Các điểm nghiệp vụ chờ chốt của 2 menu SM-10.4/10.5 (xem 5c).

- Ô **"Chưa đo lường được"** hiện chỉ có tác dụng trên giao diện: chưa lưu vào phiếu, chưa tính vào điểm hay báo cáo.
- **Ưu tiên 2 và 3** trong danh sách 9 màn đã đề xuất (bên luồng chat "Chỉnh prototype Xếp hạng CSDL và đo lường chất lượng") chưa làm.
- Màn **Cấu hình lộ trình mục tiêu** mới ở mức đề xuất, chưa làm.
- Hộp thoại cập nhật bằng chứng (màn tự chấm) đã rà: tự lấy đúng tài liệu theo mức, không cần lọc. Màn thẩm định chưa rà với 80 loại bằng chứng MTT.

## 7. Nội dung thư mục `_handoff/` trong repo

| File | Mục đích |
|---|---|
| `_handoff/HANDOFF.md` | Bản sao file này |
| `_handoff/bangchung_5645.json` | Tài liệu cần cung cấp theo từng mức 0–5 của 16 chỉ số, trích từ QĐ 5645 (đã đưa vào `index.html`) |
| `_handoff/scripts/lib.py` | Mở Chromium, đăng nhập superadmin. Tự tìm `index.html` ở gốc repo; có thể đặt biến môi trường `XH_INDEX` để đổi đường dẫn |
| `_handoff/scripts/dt.py <route1,route2> [selector]` | Chụp màn hình từng route, lưu `/tmp/dt{i}.png` |
| `_handoff/scripts/dom2.py <route> "<js>"` | Chạy một biểu thức JS trên trang rồi in kết quả |
| `_handoff/scripts/err.py <file routes>` | Mở lần lượt các route và đếm lỗi JS (`pageerror`) |
| `_handoff/scripts/lists.txt`, `forms.txt` | Danh sách route của màn danh sách và màn form |
| `_handoff/scripts/oli.py`, `a5645.py` | **Đã áp dụng, chỉ để tham khảo.** Đây là script đã viết lại màn tự chấm (`oLi`) và nạp 80 loại bằng chứng 5645. Chạy lại sẽ lỗi `assert` |
| `_handoff/scripts/p5645.py` | Script đã tách bảng của văn bản 5645 từ bản text của file docx (tham khảo) |

Ghi chú: thư mục `_handoff/` cũng được GitHub Pages phục vụ công khai, nhưng không ảnh hưởng đến app.

## 5e. Nhật ký 15/12/2026 — Kế hoạch nâng cấp theo Danh mục hành động cải thiện (chị chốt 6 điểm)

- Quản lý danh mục: thêm 3 danh mục `LOAI_HANH_DONG` (5 loại, cột Khuôn trạng thái), `TRANG_THAI_HANH_DONG` (19 trạng thái, cột Sàn/Biên độ), `HANH_DONG_CAI_THIEN` (110 hành động thư viện v0.2, cột Chỉ số/Bậc/Loại/Tháng; di chuột lên tên xem mô tả). Cột thêm qua `xhDmCols(ma)`. Store danh mục cũ trong localStorage tự xoá 1 lần để nạp lại.
- Dữ liệu thư viện: `XHM_LIB` (110 hành động, kèm `bd` = liên kết PM bản đồ), `XHM_LOAI` (khuôn trạng thái + sàn/biên độ), `XHM_RB` (ràng buộc liên chỉ số). Nguồn: `danh-muc-hanh-dong/DanhMuc_HanhDong_CaiThien_16ChiSo_v0.2.xlsx` trong Project Files.
- Kế hoạch: mỗi phần tử `k.hanhDong` giờ là 1 chỉ số (mức hiện tại → mục tiêu, `maHd` = các mã hành động). Tab "Kế hoạch cải thiện" liệt kê đủ 16 chỉ số; khi Nháp bấm nút mức 0–5 để chọn mục tiêu, hành động/thời hạn/chủ trì/nguồn lực tự hiện. Cảnh báo Mục VI.5 (3 chỉ số thấp nhất) và ràng buộc V.2.2.b; Nộp TTDLQG bị chặn nếu thiếu VI.5. Bỏ nút Thêm hành động, cột Thao tác, hộp thoại cập nhật tiến độ tay.
- Tab "Theo dõi tiến độ": trạng thái hành động giả lập như lấy từ PM bản đồ (`xhmBdTt`, theo ngày hiện tại và hash), tiến độ = sàn + biên độ × %; chỉ số = trung bình theo tháng (`xhmCt`); Mức theo tiến độ (chưa thẩm định). Thẻ: Chỉ số cải thiện, Hành động hoàn thành, Trễ hạn, Tiến độ chung (trọng số tháng, `xhmTienDo`).
- Key lưu kế hoạch đổi `xhMttKeHoach_v3` (dữ liệu mẫu sinh lại).
- (15/12, chiều) Bảng Kế hoạch cải thiện dùng chung `xhKhTb` (tab Báo cáo của phiếu tự chấm, màn xem báo cáo, Phần 4 Báo cáo kết quả theo cơ quan) chuyển sang kiểu mới: 16 chỉ số, bấm nút mức 0–5, hành động/thời hạn/chủ trì/nguồn lực/chỉ số đầu ra lấy từ `XHM_LIB`; dòng cũ nhập tự do (không có chỉ số) hiện ở khối "Hành động nhập tự do trước đây". Bảng cũ giữ tên `xhKhTbOld` (dùng khi bộ tiêu chí không phải CSxx). `xhBcHd` gợi ý mặc định = 3 chỉ số thấp nhất + chỉ số tác động lớn nhất. Lập kế hoạch nâng cấp lấy mức mục tiêu từ `baoCao.keHoachDs` của phiếu nếu có.

### Ghi chú (15/12, chiều muộn) – Bảng hành động KH & popup tiến độ
- Bảng "Kế hoạch cải thiện" (KH chi tiết) và `xhKhTb` (3 chỗ): Mức mục tiêu chọn bằng drop list; mỗi hành động là 1 dòng con (rowSpan cột Chỉ số/Mức mục tiêu); Thời hạn/Chủ trì/Nguồn lực/Chỉ số đầu ra điền sẵn từ `XHM_LIB`, sửa được (lưu vào `ov[maHD]`). Chỉ sửa khi KH ở trạng thái Nháp / chế độ sửa.
- Tab "Theo dõi tiến độ": bỏ dấu cộng mở rộng; thêm cột "Chi tiết" (icon mắt) mở popup danh sách hành động của chỉ số.

### Ghi chú (15/12, tối) – Báo cáo tóm tắt tự đề xuất; gộp chỉ số đầu ra
- Tab Báo cáo tóm tắt của phiếu tự chấm MTT (khi được chấm/sửa): `xhBcGy` sinh gợi ý Phần I (đánh giá chung), II (điểm mạnh/hạn chế) từ mức từng chỉ số; Phần III tự tạo `keHoachDs` = mỗi chỉ số < 5 lên 1 mức, hành động theo `XHM_LIB` (`xhKhMk`). `xhBcAuto` gộp vào báo cáo; cờ `_tu[field]` = còn tự đề xuất (tự cập nhật theo điểm), sửa tay thì thành false. Nút "Đề xuất lại" đặt lại tất cả cờ. Lưu nháp/Trình dùng báo cáo đã gộp.
- Bảng hành động (`xhKhTb` 3 chỗ + KH chi tiết): cột Chỉ số đầu ra gộp 1 ô/chỉ số = "CSxx đạt mức <mục tiêu>"; sửa được (xhKhTb: `row.dauRa`; KH: `ov._.dauRa`).
- (15/12 tối) Bỏ nhãn "Tự đề xuất" và ghi chú tự đề xuất ở tab Báo cáo. Bảng hành động: Chủ trì gộp 1 ô/chỉ số, mặc định = tên cơ quan (prop `dv`; xhKhTb lưu `row.ctDv`, KH lưu `ov._.chuTri`); cột cuối đổi thành "Sản phẩm/bằng chứng đầu ra" theo từng hành động (`XHM_LIB.sp`, sửa qua ov `sp`).
- (15/12 tối) Kế hoạch nâng cấp: bỏ nút "Lập kế hoạch". Kế hoạch tự tạo cho mọi kết quả đã gửi (`xhmUseKh` bổ sung kế hoạch còn thiếu, trạng thái Nháp); bảng hành động lấy từ Phần IV báo cáo kết quả (`xhmP4` → `xhBcHd(s0.hd)` của `xhMttBaoCao_v1`). Khóa lưu đổi thành `xhMttKeHoach_v4`. Sửa được khi chưa Hoàn thành (`canSua`); nút Nộp chỉ khi Nháp (`laNhap`).
- Tệp đính kèm báo cáo tóm tắt: `xhTepBox`, bắt buộc ≥1 tệp khi trình (fKt). Lộ trình: block `xhmKhung` (thẻ M1–M6), bỏ block Mục tiêu quốc gia; popup chi tiết theo nhóm năng lực.

## 5f. Dữ liệu demo theo từng bước (15/12/2026, tối)

- Chị yêu cầu dữ liệu demo: mỗi loại đánh giá, **mỗi bước 1 kỳ riêng** (chị chọn), phạm vi chỉ Bộ Tài chính, hồ sơ nằm ở trạng thái chờ thực hiện của bước, đã điền sẵn (kể cả bằng chứng) nhưng chưa nộp. XH: 12 kỳ `KXH-DEMO-02..13`; MTT: 14 kỳ `KMT-DEMO-02..16`. Danh sách bước, tài khoản, link: `_handoff/DEMO.md`.
- Toàn bộ dữ liệu nằm trong 1 khối `<script id="xh-demo-seed">` (bản ghi có `_demo` = giờ cập nhật, mã chứa `DEMO`); nạp qua móc `window.xhDemo` trong hàm seed (`igt`) và tự chèn vào localStorage đã có (cờ `xhDemo_v`). `window.xhDemoSkip` giữ Báo cáo theo cơ quan/Kế hoạch nâng cấp chỉ sinh cho kỳ demo B16.
- **Xoá sau demo**: `python3 _handoff/scripts/demo_remove.py` → commit + push (thay khối demo bằng khối dọn localStorage). Sinh lại dữ liệu: `_handoff/scripts/demo_gen/` (chạy `dump.py` trên bản không có demo để lấy `/tmp/w/ls.json`, rồi `build.py`).

> 17/12/2026: đã gỡ dữ liệu demo theo yêu cầu (chạy demo_remove.py). index.html còn khối `xh-demo-cleanup` để tự xoá bản ghi demo còn lưu trong localStorage của trình duyệt. Script tạo lại demo vẫn ở `_handoff/scripts/demo_gen/`.

## 5e. Nhật ký 18/12/2026 — SM-10.4: phiếu kê khai theo 5 nhóm lĩnh vực

- Chị chốt: phiếu báo cáo của bộ, ngành, địa phương kê khai theo **5 nhóm lĩnh vực** (Tuân thủ, Chất lượng dữ liệu, Kết nối – chia sẻ, An toàn – bảo mật, Khai thác giá trị), không dùng 20 tiêu chí DL01.
- Tuân thủ, Kết nối – chia sẻ, An toàn – bảo mật: tình trạng tự fill từ CMP-05, kết luận INS-14 tự gắn; địa phương chọn Thống nhất/Giải trình. Chất lượng, Khai thác giá trị và cột Mô tả: địa phương nhập. Có bảng Tồn tại, vướng mắc, kiến nghị.
- Code: `DL_NH5`, `dlTcFill`, `dlTcView`, `dlKqForm2`, `dlThTc` (tab "Theo lĩnh vực" ở Tổng hợp theo kỳ); `dlCalcTh` thêm `lv`. Khoá lưu đổi `dlKetQuaTrienKhai_v2`, `dlTongHopKy_v2`. Script: `_handoff/scripts/sm104_nhom5/patch.py` (chạy lại sẽ lỗi assert).
- (18/12) Mỗi đơn vị chỉ có **một báo cáo/kỳ**: danh sách Tiếp nhận chỉ hiện báo cáo của đơn vị (ẩn bản ghi nguồn STR/CMP/DPS/INS và SKKN); kết quả nguồn hiện trong chi tiết báo cáo ("Kết quả từ nghiệp vụ nguồn đã gắn vào báo cáo", `dlSrcOf`), cột "Dữ liệu trong báo cáo" (`dlSrcTags`); chặn kê khai trùng kỳ; `dlCalcTh` chỉ tính báo cáo đơn vị. Script `p2.py`, `p3.py`.

## 5g. Nhật ký 21/12/2026 — Bằng chứng Bộ, ngành ở màn C12 chấm lại + popup xem trước

- Phiếu thẩm định / phiếu kiểm tra / phiếu chấm sơ bộ (`Qzi`, dùng chung XH và MTT): dưới tên từng tiêu chí/chỉ số hiện "Bằng chứng Bộ, ngành (n)" với các tệp **trong phiên bản đã gửi TW** (`e.pb.bangChung`); hồ sơ chưa gửi thì không hiện. Component `xhBcList`, meta `xhBcMeta`.
- Bấm tệp → popup xem trước (`window.xhBcPv`, script `#xh-bc-preview`, CSS `.xh-pv-*`): Mở tab mới, Tải xuống, Esc/bấm nền để đóng. Tệp thật người dùng tải lên ở màn tự chấm được giữ trong IndexedDB `xhBcFiles` (theo id bằng chứng) và xem đúng tệp (PDF/ảnh). Bằng chứng mẫu (không có tệp thật, kể cả docx/xlsx/png) được dựng thành PDF minh hoạ 1 trang (canvas → JPEG → PDF, có dấu mờ "DỮ LIỆU MẪU").
- Màn tự chấm (popup Bằng chứng): tên tệp bấm được để xem trước.
- Script: `_handoff/scripts/bc_preview/patch.py` (+ `pv.js`, `pv.css`; chạy lại sẽ lỗi assert).
- (21/12) Chị chốt **bằng chứng tự chấm chỉ nhận .pdf**: `HP=[PDF]`, Dragger popup bằng chứng `accept=.pdf`, dữ liệu mẫu `HKt=[pdf]`; khối `#xh-mig-bc-pdf` (cờ `xhMig_bc_pdf_v1`) đổi đuôi `_minh_chung.docx/xlsx/png` → `.pdf` trong localStorage cũ. Script `_handoff/scripts/bc_pdf/patch.py`. Tệp đính kèm báo cáo tóm tắt (`xhTep`) và giải trình chưa đổi.

## 5h. Nhật ký 23/12/2026 — SM-10.5 theo file "index (1).html"

- Chị yêu cầu chỉ lấy **nghiệp vụ** của file, giữ giao diện hiện tại; chỉ cập nhật git. Phần SM-10.4 trong file cũng khác bản hiện tại nhưng **chưa áp dụng** (chưa được yêu cầu).
- Menu nhóm đổi tên "Quản lý yêu cầu phân tích" (Yêu cầu phân tích, Kết quả phân tích); bỏ menu "Phạm vi dữ liệu được khai thác" (route còn).
- Yêu cầu: Dự thảo → Chờ duyệt → Đang tổng hợp → Đã có kết quả; Từ chối (bắt buộc lý do, sửa và gửi lại cùng mã); Rút lại; chỉ xóa Dự thảo. Kết quả chỉ sinh từ nút "Đồng bộ", không có bước duyệt; chia sẻ cho đơn vị phải có căn cứ.
- Vai trò mới "Cán bộ tổng hợp, báo cáo C12" (`c12.tonghop`); danh mục mới `DM_TAI_SAN_DU_LIEU`. `ptBoSung` bổ sung bản ghi mới vào localStorage cũ, không xóa dữ liệu đã nhập.
- Script: `_handoff/scripts/sm105_yeu_cau_pt/` (`patch.py`, `pt.js`, `pt.css`; chạy lại sẽ lỗi assert).
- (23/12) Thêm trường bắt buộc "Đơn vị của người yêu cầu" (`donViYC`, chọn từ danh mục Đơn vị) ở form và chi tiết Yêu cầu phân tích. Script `p2_don_vi.py`.
- (23/12) Bảng Yêu cầu phân tích thêm cột "Người yêu cầu", "Đơn vị của người yêu cầu"; ô tìm kiếm tìm được theo 2 cột này. Script `p3_cot_bang.py`.
- (23/12) Script `p4_chia_se.py`:
  - Form yêu cầu: "Đơn vị yêu cầu" (từ Quản trị đơn vị) đứng trước "Lãnh đạo yêu cầu" (droplist tài khoản vai trò lãnh đạo của đơn vị, `lanhDaoTk`). Thêm 29 tài khoản `bn.lanhdao.*` làm dữ liệu cho droplist, không hiện ở màn đăng nhập.
  - Chia sẻ kết quả (`ptQuyenKq`): C12 chia sẻ cho mọi cơ quan; lãnh đạo cơ quan được C12 chia sẻ trực tiếp chia sẻ tiếp cho đơn vị con và/hoặc tài khoản cụ thể (cơ quan mình, đơn vị con); người nhận ở tầng này chỉ xem. Chia sẻ cho đơn vị = tài khoản lãnh đạo của đơn vị xem được. Lượt chia sẻ có `tuDv` là do bộ, ngành chia sẻ, `taiKhoan` là chia sẻ cho tài khoản.
  - Chị chốt (23/12): lãnh đạo bộ, ngành chia sẻ thì **Đơn vị nhận bắt buộc** (có cả cơ quan mình), Tài khoản nhận không bắt buộc và chỉ gồm tài khoản thuộc đơn vị đã chọn; chỉ chọn cơ quan mình thì phải chọn tài khoản. Script `p5_don_vi_nhan.py`.
  - Chị chốt (23/12): bộ, ngành chia sẻ chỉ có hình thức "Trong hệ thống"; các hình thức khác chỉ C12 chọn được. Script `p6_hinh_thuc.py`.
  - Quyền mới `DataAnalysisResult.read`: tài khoản bộ, ngành, địa phương luôn thấy menu Kết quả phân tích; chưa được chia sẻ thì hiện khung trống. `ptBoSung2` bổ sung quyền, tài khoản vào localStorage cũ.

## Cập nhật 23/12/2026: Lãnh đạo C12 duyệt báo cáo kết quả theo cơ quan

- Màn `bao-cao-ket-qua` (MTT). Luồng: Bản nháp → Chờ lãnh đạo duyệt → Đã duyệt, chờ gửi → Đã gửi cơ quan. Lãnh đạo từ chối phải nhập lý do, cán bộ sửa rồi trình lại; người trình được rút lại khi chưa duyệt.
- `c12.taolap`, `c12.thamdinh` soạn, trình, gửi; `c12.lanhdao` duyệt hoặc từ chối; tài khoản bộ, ngành chỉ thấy báo cáo đã gửi; `superadmin` làm được mọi bước.
- Lưu ở localStorage `xhMttBaoCao_v1`. Báo cáo UBND TP Hà Nội kỳ KMT-2026-002 mặc định ở trạng thái chờ duyệt (`xhBcMac`).
- Mã nguồn đã áp dụng (tham khảo): `_handoff/scripts/mtt_bc_duyet/`.
- Chị Huyền dặn 23/12: chỉ cập nhật git, không ghi đè file trên máy chị.

## Cập nhật 23/12/2026: Kế hoạch nâng cấp, trạng thái và quyền thao tác

- Luồng: Nháp → Đã nộp – đang thực hiện → Hoàn thành. Nhánh: Đã nộp → TTDLQG yêu cầu chỉnh sửa (`YEU_CAU_SUA`, bắt buộc lý do) → cơ quan sửa, nộp lại. Không có bước duyệt.
- Chỉ cơ quan chủ kế hoạch sửa và nộp, chỉ khi Nháp hoặc bị yêu cầu chỉnh sửa. `c12.taolap`, `c12.thamdinh` chỉ yêu cầu chỉnh sửa; `c12.lanhdao` chỉ xem; `superadmin` làm được các thao tác nhưng vẫn bị khóa theo trạng thái. Báo cáo hoàn thành chỉ bấm được khi mọi hành động đạt 100%. Mỗi lần ghi đều đọc lại trạng thái đã lưu.
- Đăng xuất dùng `xhXoaPhien()`: giữ `xhMttKeHoach_*`, `xhMttBaoCao_*` để tài khoản đăng nhập sau thấy đúng trạng thái. Kế hoạch mẫu sinh từ toàn bộ kết quả (`tat`), khóa lưu đổi `xhMttKeHoach_v5`.
- Mã nguồn đã áp dụng (tham khảo): `_handoff/scripts/mtt_kh_trang_thai/`.

### Cập nhật 23/12/2026 (bản 2, chị Huyền chốt): lãnh đạo cơ quan duyệt kế hoạch nâng cấp

- Thay cho luồng ở mục trên và quyết định "không có bước duyệt" cũ. Kế hoạch tự tạo (Nháp) khi báo cáo kết quả ở trạng thái Đã gửi cơ quan, lấy từ Phần 4 của báo cáo; không có nút tạo.
- Nháp → Chờ lãnh đạo cơ quan duyệt (`CHO_DUYET`) → tự chuyển cán bộ C12, Đã gửi TTDLQG – đang thực hiện → Hoàn thành. C12 không duyệt.
- `bn.canbo.*` sửa, trình, rút lại; `bn.lanhdao.*` phê duyệt hoặc từ chối (`TU_CHOI`, bắt buộc lý do), không sửa nội dung. C12 yêu cầu chỉnh sửa thì bản sửa cũng qua lãnh đạo duyệt lại. Từ chối kèm lý do và duyệt lại là đề xuất, chờ chị xác nhận.
- Hạn gửi: trước ngày 31/01 năm tiếp theo (QĐ 5645, Mục VI.5). Khóa lưu `xhMttKeHoach_v6`. Script `p2_duyet.py`, `kh2.js`.

### Cập nhật 23/12/2026 (bản 2, chị Huyền chốt): duyệt báo cáo kết quả theo cả kỳ

- Thay cho luồng duyệt từng báo cáo. Một kỳ có một trạng thái; trình, duyệt, từ chối, gửi cơ quan đều làm một lần cho cả kỳ. Còn cơ quan chưa tạo xong báo cáo thì khóa nút trình.
- Từng báo cáo chỉ có mức độ soạn: Đang soạn, Đã tạo xong (cán bộ bấm "Hoàn thành báo cáo"), Cần chỉnh sửa (lãnh đạo chỉ ra khi từ chối), Chưa có kết quả (cơ quan chưa gửi phiếu tự chấm). Cách đánh dấu xong và chọn báo cáo cần sửa là đề xuất, chờ chị xác nhận.
- Lưu ở `xhMttBaoCao_v1`: khóa `KY:<id kỳ>` là trạng thái kỳ, khóa `<id phiếu>` là nội dung báo cáo. `xhBcRec` vẫn trả `trangThai`, `ngayGui` (lấy theo kỳ) cho màn Kế hoạch nâng cấp.
- Dữ liệu mẫu: phiếu tự chấm Đà Nẵng kỳ KMT-2026-002 đổi từ Từ chối duyệt sang Đã gửi (`xhBoSungDn` sửa cả trình duyệt cũ). Kế hoạch nâng cấp mẫu chỉ tạo cho kỳ 2025.
- Script `_handoff/scripts/mtt_bc_duyet/p2_ca_ky.py`, `bc2.js`.

### Cập nhật 23/12/2026 (bản 3, chị Huyền làm rõ): báo cáo là do C12 lập để gửi cơ quan

- Điều kiện trình cả kỳ chỉ là C12 đã tạo xong báo cáo cho mọi cơ quan trong kỳ, **không phụ thuộc phiếu tự chấm**. Thay cho mức "Chưa có kết quả" ở bản 2 (đã bỏ).
- `xhmUseData(ca)`: `ca=true` lấy cả cơ quan chưa có số liệu chấm điểm (`co=false`, điểm hiện "—"), dùng ở màn báo cáo và Kế hoạch nâng cấp. Gửi cả kỳ thì mọi cơ quan đều có kế hoạch.
- Phiếu tự chấm mẫu của Đà Nẵng kỳ KMT-2026-002 đã trả về Từ chối duyệt như trước bản 2.
- Script `_handoff/scripts/mtt_bc_duyet/p3_c12_lap.py`.

### Cập nhật 23/12/2026 (bản 3, chị Huyền chốt): kế hoạch đã gửi TTDLQG thì khóa hẳn

- Bỏ trạng thái `YEU_CAU_SUA`, nút "Yêu cầu chỉnh sửa" của C12 và nút "Báo cáo hoàn thành". Sau khi gửi TTDLQG không vai trò nào sửa được.
- `xhKhTuDong(k)` chạy mỗi lần nạp kế hoạch: mọi hành động đạt 100% theo PM bản đồ tiến độ thì tự chuyển Hoàn thành và ghi lịch sử (người thực hiện: Hệ thống); bản lưu cũ đã gửi rồi mở ra sửa thì trả về Đã gửi TTDLQG. Khóa lưu vẫn `xhMttKeHoach_v6`.
- Bước cán bộ sửa, lãnh đạo cơ quan duyệt hoặc từ chối kèm lý do giữ nguyên. Script `p3_khoa_han.py`.

### Cập nhật 23/12/2026: Tổng hợp kết quả giải trình (MTT), màn chi tiết 1 bộ, ngành

- Thêm tab "Bảng điểm chi tiết (Toàn bộ)" đủ 16 chỉ số theo 3 nhóm năng lực; bố cục, style lấy màn tương ứng của Xếp hạng CSDL làm chuẩn. Tab "Lịch sử thao tác" giữ lại.
- Tên, nhóm, trọng số chỉ số lấy từ cấu hình bộ chỉ số. Điểm nhóm = trung bình cộng các chỉ số trong nhóm (thang 0–5). Nhãn M1–M6 theo `xhmMa`.
- Kết luận Chấp nhận/Bác bỏ và nội dung phản hồi nằm ở dòng mở rộng dưới từng chỉ số trong tab Tóm tắt; luồng xử lý không đổi.
- Component `xhTh*` đặt trước `LVi`. Script `_handoff/scripts/mtt_th_giai_trinh/`.

## Cập nhật 23/12/2026: tệp bằng chứng của đơn vị ở mọi bảng điểm MTT

- Sau bước đơn vị nộp phiếu, mọi bảng điểm MTT đều hiện tệp bằng chứng tự chấm dưới tên chỉ số, bấm để xem trước (`xhBcList`, `xhBcPv`). Bổ sung ở: phiếu tự chấm và các màn phiên bản, Giải trình, Tổng hợp giải trình (2 bảng và hộp chi tiết), Hội đồng thẩm định (nút "Xem bằng chứng" theo đơn vị), Xếp loại và công bố, Báo cáo kết quả (Phần 2). Màn thẩm định, kiểm tra thực địa, kết quả sơ bộ đã có từ trước.
- `xhBcNop()` tìm phiên bản đã gửi TW của phiếu: đúng kỳ, không có thì cùng năm, khớp theo tên đơn vị. Đơn vị chỉ có trong dữ liệu mẫu giải trình, công bố thì sinh tệp mẫu `CSxx_<viết tắt>_minh_chung.pdf`.
- Script `_handoff/scripts/mtt_bang_chung/`.

## Cập nhật 24/12/2026: gộp SM-10.4 «Tổng hợp, báo cáo định kỳ» và «Cấu hình kỳ báo cáo»

- Nguồn: file "index (2).html" chị Huyền gửi. Chỉ lấy nghiệp vụ, quy trình; giao diện dùng thành phần sẵn có của bản git. Không lấy các phần khác của file.
- Menu: «Cấu hình kỳ báo cáo» (Chức năng chung, quyền `PeriodicReport`); nhóm «Tổng hợp, báo cáo định kỳ» gồm Báo cáo đơn vị, Vấn đề tồn tại, Báo cáo định kỳ (quyền `PeriodicReportUnit`). Route dưới `/kiem-soat-va-danh-gia/xep-hang-csdl/`, màn SCR-138, 140, 141, 142, 146.
- Nhóm cũ «Tổng hợp kết quả & báo cáo định kỳ» (5 mục, `DL_P4`, `grp:bc`): chị Huyền chốt ẩn khỏi menu ngày 24/12/2026; màn và đường dẫn vẫn giữ. Script `p2_an_nhom_cu.py`.
- Mã: tên đều có tiền tố `BC_`, đặt trước `var bGi=`. `BC_napDuLieu()` nạp dữ liệu, trạng thái, phân quyền; `BC_napGiaoDien()` nạp phần màn hình khi mở lần đầu; `BC_manifest()` ghép vào `D1t`. Khối giao diện viết lại theo bản git: `BC_h4` tiêu đề, `BC_g4` khung, `BC_C4` ô số liệu, `BC_w4` bộ lọc, `BC_T4` bảng, `BC_D4` hộp thoại, `BC_ghi` các bước.
- Dữ liệu lưu trong kho chung, bộ `sm10-*`. Trình duyệt có dữ liệu cũ chỉ được bổ sung (`bcBoSungKho`, `bcBoSungQuyen`), không nạp lại. Không tăng `seedVersion`.
- Phân hệ này lấy ngày demo cố định 20/05/2027 như file nguồn. Nhắc hạn sinh khi mở chuông thông báo.
- Thêm tài khoản `bn.canbo.bca`. Màn mới dưới `xep-hang-csdl` phải thêm cả vào danh sách `l` của sidebar cũ, nếu không sẽ bị chuyển về Dashboard.
- Script `_handoff/scripts/sm104_tong_hop_bao_cao/`.
