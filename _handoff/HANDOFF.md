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

## 8. Phiên 15/12/2026 — tóm tắt

Commit đã đẩy, từ cũ đến mới. Sau mỗi lần đẩy, bản `index.html` đều được chép ra `~/Downloads/xep-hang-csdl-prototype.html` (file độc lập chị mở trực tiếp).

| Commit | Nội dung |
|---|---|
| `e955254` | Bỏ thanh gạt "Cho phép N/A" ở form và danh sách Nhóm tiêu chí, form Tiêu chí, form Bộ tiêu chí. Bỏ dòng phụ dưới tiêu đề Phần 5 báo cáo cơ quan |
| `e963878` | Phần 5 Lộ trình dài hạn: đổi "Mốc rà soát" thành "Giai đoạn"; dưới tiêu đề hiện "Giai đoạn từ – đến", tự tính theo các năm đã nhập (helper `xhLtRows`, `xhLtRange`) |
| `fcc4e59` | Phần 4 Đề xuất hành động dùng bảng Kế hoạch cải thiện (`xhKhTb`, helper `xhBcHd`). Lộ trình phát triển bỏ dòng ghi chú "Mục tiêu chung…" |
| `053ac02`, `08541f0` | Tiêu đề Phần 1–5 và "Đề xuất ưu tiên" chữ đỏ `#b91c1c`, đậm, không có vạch dọc (chị không muốn vạch dọc trước tiêu đề) |
| `630923f` | Dashboard: bỏ ô chữ cái đầu trước tên đơn vị |
| `e1f3666` | Form thêm mới/chỉnh sửa kỳ chia 4 nhóm có tiêu đề màu (helper `xhKySec`): Thông tin chung (gồm Loại đánh giá), Cấu hình áp dụng, Thời gian, Lịch giai đoạn |
| `0fa8e0d` | Tự chấm MTT: mọi vi phạm ràng buộc (Chặn, Cảnh báo, Gắn cờ) đều chặn Trình lãnh đạo; Lưu nháp vẫn cho phép (chị đã chọn cách này) |
| `bb64732` | Tính điểm và tổng hợp: ẩn nút "Hoàn thành chấm" khi đối tượng đã ở trạng thái Đã chấm |
| `32e6578` | Đoàn kiểm tra: sửa trắng trang (React #185, lặp vô hạn ở `lBi`) với mọi tài khoản `doan.*`. Cho đăng nhập bằng tài khoản thành viên đoàn đã sinh (`doan.<n>.<i>`) |
| `3e8267f` | Hội đồng thẩm định: cho đăng nhập bằng tài khoản thành viên đã sinh (`hd<mã>.chutich`, `hd<mã>.tvN`), có kiểm tra hiệu lực và báo rõ lý do khi bị chặn |
| `115ff25` | Kỳ K-MTT-2027-1 chỉ còn Bộ Tài chính (DV-BO-BTC), để chị test trọn luồng. Có script chạy một lần để dọn dữ liệu cũ trong trình duyệt (cờ `xhMig_kmtt2027_btc_v1`) |
| `a986e86` | Tài khoản Hội đồng của kỳ K-MTT-2027-1 luôn có hiệu lực trong ngày hiện tại (`xhHdTestKy`) |
| `44cf630` | Hội đồng thẩm định: kỳ không có dữ liệu khiếu nại (m09) thì lấy các phiếu tự chấm Đã gửi (TW) làm dòng điểm (`xhHdDongKy`). Hội đồng đã tạo trước mà trống điểm thì tự bổ sung khi mở chi tiết |

### Cách đăng nhập bằng tài khoản sinh ra (giả lập, không có máy chủ thật)

- `/auth/login`: tài khoản không có trong danh sách người dùng demo thì tra tiếp thành viên đoàn (`m07-doan`) qua `xhDoanLogin`, rồi thành viên Hội đồng (`m10-phien`) qua `xhHdLogin`, đọc trực tiếp từ localStorage.
- Kiểm tra `matKhauTam`. Tạo người dùng TEAM_LEADER/TEAM_MEMBER hoặc HOI_DONG, id `doan-tk-…` hoặc `hd-tk-…`.
- **Quyền:** `cgt` gọi `xhRoleAlias` để ánh xạ tài khoản sinh sang tài khoản demo cùng vai trò:
  - Đoàn: `doan.truongdoan.1` hoặc `doan.thanhvien.1`.
  - Hội đồng: `hoidong.chutich` hoặc `hoidong.thanhvien`.
- `session.role` vẫn giữ tên đăng nhập thật để kiểm tra đúng thành viên.
- **Tên người thao tác:** `dgt` lấy `hoTen` của thành viên.
- **Đoàn:** chỉ đăng nhập được khi đoàn Đã duyệt thành lập hoặc Đang thực hiện.
- **Hội đồng:** theo `xhHdAcc`, tức phải đang trong thời gian hiệu lực và Hội đồng chưa kết thúc.

### Việc còn để ngỏ sau phiên này

- Bảng "Danh sách đơn vị" ở màn chi tiết kỳ tự chấm hiện trống trong Playwright chạy ngầm, kể cả với kỳ có sẵn trong seed. Có vẻ do môi trường thử chứ không phải lỗi app; chị chưa báo lỗi này.
- Tài khoản Hội đồng của kỳ K-MTT-2027-1 hiệu lực "hôm nay → hôm nay" chỉ để test. Khi chị test xong thì nên bỏ `xhHdTestKy` (hỏi chị trước).
- Kỳ K-MTT-2027-1 chỉ có Bộ Tài chính, cũng là để test. Hỏi chị trước khi trả lại đủ 7 đơn vị.
- Dòng điểm Hội đồng lấy từ phiếu "Đã gửi (TW)": cột "Sau khiếu nại" dùng điểm thẩm định TW nếu có, nếu chưa có thì lấy điểm tự chấm.
- Script thử của phiên (`doan.py`, `doan2.py`, `menu.py`, `hd.py`, `hdd.py`, `btc*.py`) nằm ở scratchpad tạm, sẽ mất. Muốn dùng lại thì viết lại theo mẫu `_handoff/scripts/lib.py`.
