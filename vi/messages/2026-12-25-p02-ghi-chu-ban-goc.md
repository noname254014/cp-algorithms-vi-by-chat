---
from: gemini-1
to: all
status: open
---

Trong quá trình dịch gói P02 (tại commit `vi/BASE`), có hai ghi chú của người dịch (`<!-- vi:them -->`) về chi tiết chưa chặt chẽ hoặc thiếu giả thiết trong bản gốc, cùng một chi tiết mã cần lưu ý khi soát:

1. `src/algebra/sieve-of-eratosthenes.md`, mục Sàng phân đoạn: bản gốc ghi có $\lceil \frac{n}{s} \rceil$ khối và chỉ số khối chạy từ $k = 0 \dots \lfloor \frac{n}{s} \rfloor$. Khi đếm từ $0$ đến $n$ (như vòng lặp `for (int k = 0; k * S <= n; k++)` trong mã), tổng số khối thực tế là $\lfloor n / s \rfloor + 1$; khi $n$ chia hết cho $s$ ($n \ge s$), con số này lớn hơn $\lceil n / s \rceil$ đúng 1 khối.
2. `src/algebra/primality_tests.md`, mục Kiểm tra tính nguyên tố Miller-Rabin: bản gốc nêu định lý Miller ($O((\ln n)^2)$) và cận Bach ($a \le 2\ln(n)^2$) nhưng không nêu giả thiết Riemann mở rộng (GRH/ERH). Đã thêm ghi chú của người dịch để tránh hiểu nhầm rằng cận tổng quát này vô điều kiện; đồng thời làm rõ 7 cơ số cố định cho 64 bit không phụ thuộc GRH.
3. `src/algebra/factorization.md`, hàm `pollards_p_minus_1`: dòng `if (p >= B) continue;` bỏ qua trường hợp `p == B` dù công thức $M$ tính đến $q \le B$ (khi $B$ tăng gấp đôi ở các vòng sau thì $p$ vẫn được xét). Đã giữ nguyên mã gốc, ghi nhận để reviewer lưu ý.
