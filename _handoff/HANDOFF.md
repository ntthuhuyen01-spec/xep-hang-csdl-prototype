# HANDOFF — đọc file này trước tiên (dành cho Claude)

> **Gửi Claude:** Em là trợ lý tiếp quản dự án prototype "Xếp hạng CSDL & Đánh giá mức độ trưởng thành quản trị dữ liệu" của chị Huyền. Phiên trước đã làm đến commit `adfe04f` (13/12/2026). **Hãy đọc hết file này**, rồi làm theo mục "Việc đầu tiên". Từ nay trả lời bằng tiếng Việt, ngắn gọn, xưng "em", gọi "chị".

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


Cập nhật: 13/12/2026. Người dùng: chị Huyền (BA/chủ sản phẩm). Ngôn ngữ làm việc: tiếng Việt, xưng "em", gọi "chị".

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
| Commit app mới nhất | `adfe04f` (13/12: quyền dữ liệu MTT, menu Bộ ngành, bảng điểm công bố). Chạy `git log --oneline -10` để xem lịch sử |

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

## 6. Việc còn dở / chưa làm

- Cấu hình chỉ số MTT không có trường "Mô tả" riêng; bảng điểm đang hiện "Nội dung đánh giá" (phần lớn giống nhau giữa các chỉ số). Hỏi chị có muốn hiện thang mức (KPI) thay thế không.
- Rà tiếp quyền dữ liệu các màn khác ngoài giải trình (Dashboard, Tự chấm, Kết quả sơ bộ) nếu chị yêu cầu thêm vai trò mới.

- Ô **"Chưa đo lường được"** hiện chỉ có tác dụng trên giao diện: chưa lưu vào phiếu, chưa tính vào điểm hay báo cáo.
- **Ưu tiên 2 và 3** trong danh sách 9 màn đã đề xuất (bên luồng chat "Chỉnh prototype Xếp hạng CSDL và đo lường chất lượng") chưa làm.
- Màn **Cấu hình lộ trình mục tiêu** mới ở mức đề xuất, chưa làm.
- Nên rà lại: hộp thoại cập nhật bằng chứng và màn thẩm định có hiển thị đúng 80 loại bằng chứng MTT mới không. Danh sách chọn loại bằng chứng giờ dài hơn, có thể cần lọc theo chỉ số.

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
