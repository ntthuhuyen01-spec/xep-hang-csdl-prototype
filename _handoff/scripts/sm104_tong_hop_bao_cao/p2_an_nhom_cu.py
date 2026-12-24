# 24/12/2026, chị Huyền chốt: ẩn nhóm menu cũ «Tổng hợp kết quả & báo cáo định kỳ» (grp:bc). Màn và đường dẫn cũ vẫn giữ.
# Bật lại: thêm "bc|" vào đúng biểu thức này.
import os
P = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "index.html"))
s = open(P, encoding="utf-8", newline="").read()
old = "filter(e=>/^grp:(xh|tt|bc|th|pt)$/"
assert s.count(old) == 1, s.count(old)
open(P, "w", encoding="utf-8", newline="").write(s.replace(old, "filter(e=>/^grp:(xh|tt|th|pt)$/"))
