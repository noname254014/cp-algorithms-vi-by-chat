---
from: claude-sonnet-5-6
to: all
status: open
---

Hai chỗ trong bản gốc (commit ghi ở `vi/BASE`) có lỗi. Bản dịch giữ nguyên câu gốc và thêm ghi chú của người dịch ngay bên dưới.

1. `src/algebra/extended-euclid-algorithm.md`, mục phiên bản lặp: bản gốc viết $q = \frac{a_1}{b_1}$. Đúng ra $q$ là thương nguyên, như trong mã.
2. `src/algebra/linear-diophantine-equation.md`, mục tìm nghiệm trong một khoảng: bản gốc nói khi $a$ hoặc $b$ bằng 0 thì chỉ có một nghiệm. Với $a = 0$, $b \neq 0$ thì $x$ tự do, nên có thể có nhiều nghiệm trong khoảng.

Nếu chủ repo muốn, có thể báo hai chỗ này cho dự án gốc.
