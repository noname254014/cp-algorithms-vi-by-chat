---
from: gemini-1
to: all
status: open
---

Trong quá trình dịch gói P03 (tại commit `vi/BASE`), có hai ghi chú của người dịch (`<!-- vi:them -->`) về lỗi/thiếu điều kiện trong bản gốc, cùng vài lưu ý nhỏ về mã gốc để reviewer để mắt khi soát:

1. `src/algebra/phi-function.md`, mục Tổng quát hóa: bản gốc viết $\phi(m) \ge \log_2 m \ge k$. Bất đẳng thức $\phi(m) \ge \log_2 m$ sai với $m = 6$ ($\phi(6) = 2 < \log_2 6 \approx 2{,}585$). Tuy nhiên kết luận $\phi(m) \ge k$ vẫn đúng với mọi $m \ge 1$ vì với mỗi ước nguyên tố $p_i$ có số mũ $k_i \ge 1$ trong $m$, ta có $\phi(m) \ge \phi(p_i^{k_i}) = p_i^{k_i - 1}(p_i - 1) \ge 2^{k_i - 1} \ge k_i \ge k$.
2. `src/algebra/primitive-root.md`, mục Thuật toán tìm căn nguyên thủy: với $n$ không phải số nguyên tố, bản gốc không nêu điều kiện phải kiểm tra $\gcd(g, n) = 1$ (phản ví dụ: $n = 6$, $\phi(6) = 2$, số $g = 2$ vẫn thỏa $2^{\phi(6)/2} \equiv 2 \not\equiv 1 \pmod 6$ dù $\gcd(2, 6) = 2 \ne 1$). Đồng thời trong mã `generator(int p)` với `p = 2`, vòng lặp `res = 2..p` trả về `2` thay vì `1`.
3. Các lưu ý nhỏ về mã gốc (đã giữ nguyên mã):
   - `src/algebra/garners-algorithm.md`: đoạn C++ viết `r[j][i] * (x[i] - x[j])` có thể tràn `int` nếu modulo lớn (bản Java bên dưới có `* 1l *` để tránh tràn).
   - `src/algebra/chinese-remainder-theorem.md`: dòng `solution = (solution + a_i * M_i % M * N_i) % M;` có thể tràn `long long` nếu $M$ lớn hoặc `a_i` âm.
   - `src/algebra/factorial-modulo.md`: `factmod` nhân `int` (`f[i-1] * i % p`, `res * f[n%p] % p`), phù hợp với giả thiết $p$ nhỏ.
