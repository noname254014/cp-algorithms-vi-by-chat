---
tags:
  - Translated
e_maxx_link: matrix_rank
---

> **B?n d?ch:** [B?i g?c](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/linear_algebra/rank-matrix.md); gi?y ph?p [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Tìm thứ hạng của ma trận
**Thứ hạng của ma trận** là số lượng hàng/cột độc lập tuyến tính lớn nhất của ma trận. Thứ hạng không chỉ được xác định cho ma trận vuông.
Thứ hạng của ma trận cũng có thể được định nghĩa là cấp lớn nhất của bất kỳ thứ yếu nào khác 0 trong ma trận.
Cho ma trận có dạng hình chữ nhật và có kích thước $N \times M$.
Lưu ý rằng nếu ma trận là hình vuông và định thức của nó khác 0 thì hạng là $N$ ($=M$); nếu không thì sẽ ít hơn. Nói chung, thứ hạng của ma trận không vượt quá $\min (N, M)$.
Thuật toán ## 
Bạn có thể tìm kiếm thứ hạng bằng cách sử dụng [Loại bỏ Gaussian](linear-system-gauss.md). Chúng ta sẽ thực hiện các thao tác tương tự như khi giải hệ hoặc tìm định thức của nó. Nhưng nếu ở bất kỳ bước nào trong cột $i$-th không có hàng nào có mục nhập không trống trong số những hàng mà chúng tôi chưa chọn thì chúng tôi bỏ qua bước này.
Mặt khác, nếu chúng tôi tìm thấy một hàng có phần tử khác 0 trong cột thứ $i$ trong bước thứ $i$, thì chúng tôi đánh dấu hàng này là hàng đã chọn, tăng thứ hạng lên một (ban đầu thứ hạng được đặt bằng $0$) và thực hiện các thao tác thông thường để lấy hàng này ra khỏi hàng còn lại.
## Độ phức tạp
Thuật toán này chạy trong $\mathcal{O}(n^3)$.
## Thực hiện
```{.cpp file=matrix-rank}
const double EPS = 1E-9;

int compute_rank(vector<vector<double>> A) {
    int n = A.size();
    int m = A[0].size();

    int rank = 0;
    vector<bool> row_selected(n, false);
    for (int i = 0; i < m; ++i) {
        int j;
        for (j = 0; j < n; ++j) {
            if (!row_selected[j] && abs(A[j][i]) > EPS)
                break;
        }

        if (j != n) {
            ++rank;
            row_selected[j] = true;
            for (int p = i + 1; p < m; ++p)
                A[j][p] /= A[j][i];
            for (int k = 0; k < n; ++k) {
                if (k != j && abs(A[k][i]) > EPS) {
                    for (int p = i + 1; p < m; ++p)
                        A[k][p] -= A[j][p] * A[k][i];
                }
            }
        }
    }
    return rank;
}
```
## Sự cố
 * [TIMUS1041 Nikifor](http://acm.timus.ru/problem.aspx?space=1&num=1041)