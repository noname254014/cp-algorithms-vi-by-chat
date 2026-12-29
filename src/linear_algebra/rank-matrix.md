---
tags:
  - Translated
e_maxx_link: matrix_rank
---

# Tìm hạng của ma trận { #finding-the-rank-of-a-matrix }

**Hạng của ma trận** là số lớn nhất các hàng/cột độc lập tuyến tính của ma trận. Hạng không chỉ được định nghĩa cho ma trận vuông.

Cũng có thể định nghĩa hạng của ma trận là cấp lớn nhất của một định thức con khác 0 của ma trận.

Giả sử ma trận là ma trận chữ nhật, kích thước $N \times M$.
Lưu ý rằng nếu ma trận vuông và định thức của nó khác 0 thì hạng bằng $N$ ($=M$); ngược lại hạng sẽ nhỏ hơn. Tổng quát, hạng của ma trận không vượt quá $\min (N, M)$.

## Thuật toán { #algorithm }

Ta có thể tìm hạng bằng [phép khử Gauss](linear-system-gauss.md). Ta thực hiện các phép biến đổi giống như khi giải hệ phương trình hoặc tìm định thức. Nhưng nếu ở một bước nào đó, trong cột thứ $i$ không có hàng nào chưa được chọn mà có phần tử khác 0, thì ta bỏ qua bước này.
Ngược lại, nếu ở bước thứ $i$ ta tìm được một hàng có phần tử khác 0 trong cột thứ $i$, ta đánh dấu hàng đó là đã chọn, tăng hạng thêm 1 (ban đầu hạng được đặt bằng $0$), rồi thực hiện các phép biến đổi quen thuộc để trừ hàng này khỏi các hàng còn lại.

## Độ phức tạp { #complexity }

Thuật toán này chạy trong $\mathcal{O}(n^3)$.

## Cài đặt { #implementation }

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
## Bài tập { #problems }
 * [TIMUS1041 Nikifor](http://acm.timus.ru/problem.aspx?space=1&num=1041)
