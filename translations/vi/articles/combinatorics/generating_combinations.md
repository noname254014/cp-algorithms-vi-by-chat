---
title: Sinh tất cả các tổ hợp K phần tử
tags:
  - Translated
e_maxx_link: generating_combinations
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/combinatorics/generating_combinations.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Sinh tất cả các tổ hợp $K$ phần tử

Trong bài viết này ta sẽ bàn bài toán sinh tất cả các tổ hợp $K$ phần tử.
Cho các số tự nhiên $N$ và $K$, và xét một tập các số từ $1$ đến $N$.
Nhiệm vụ là liệt kê tất cả các **tập con kích thước $K$**.

## Sinh tổ hợp $K$ kế tiếp theo thứ tự từ điển {data-toc-label="Sinh tổ hợp K kế tiếp theo thứ tự từ điển"}

Trước tiên ta sẽ sinh chúng theo thứ tự từ điển.
Thuật toán cho việc này đơn giản. Tổ hợp đầu tiên sẽ là ${1, 2, ..., K}$. Bây giờ hãy xem cách
tìm tổ hợp đứng ngay sau nó theo thứ tự từ điển. Để làm vậy, ta xét tổ hợp
hiện tại, và tìm phần tử ngoài cùng bên phải chưa đạt giá trị cao nhất có thể. Sau khi
tìm được phần tử này, ta tăng nó lên $1$, và gán giá trị hợp lệ thấp nhất cho tất cả các phần tử
tiếp theo.

```{.cpp file=next_combination}
bool next_combination(vector<int>& a, int n) {
    int k = (int)a.size();
    for (int i = k - 1; i >= 0; i--) {
        if (a[i] < n - k + i + 1) {
            a[i]++;
            for (int j = i + 1; j < k; j++)
                a[j] = a[j - 1] + 1;
            return true;
        }
    }
    return false;
}
```

## Sinh tất cả các tổ hợp $K$ sao cho các tổ hợp kề nhau khác nhau đúng một phần tử {data-toc-label="Sinh tất cả tổ hợp K sao cho các tổ hợp kề nhau khác nhau đúng một phần tử"}

Lần này ta muốn sinh tất cả các tổ hợp $K$ theo một thứ tự
sao cho các tổ hợp kề nhau khác nhau đúng một phần tử.

Điều này có thể giải bằng [mã Gray](../algebra/gray-code.md):
Nếu ta gán một bitmask cho mỗi tập con, rồi sinh và duyệt qua các bitmask này bằng mã Gray, ta có thể nhận được đáp án.

Bài toán sinh các tổ hợp $K$ cũng có thể giải bằng mã Gray theo cách khác:
Sinh mã Gray cho các số từ $0$ đến $2^N - 1$ và chỉ giữ lại những mã chứa $K$ chữ số $1$.
Thực tế đáng ngạc nhiên là trong dãy kết quả gồm $K$ bit được đặt, bất kỳ hai mask kề nhau nào (kể cả
mask đầu và mask cuối — kề nhau theo nghĩa vòng) — sẽ khác nhau đúng hai bit, đó là mục tiêu của ta (xóa
một số, thêm một số).

Hãy chứng minh điều này:

Để chứng minh, ta nhớ lại rằng dãy $G(N)$ (biểu diễn mã Gray thứ $N$) có thể
thu được như sau:

$$G(N) = 0G(N-1) \cup 1G(N-1)^\text{R}$$

Tức là, xét dãy mã Gray cho $N-1$, và đặt $0$ trước mỗi số hạng. Và xét dãy mã Gray
đảo ngược cho $N-1$ và đặt $1$ trước mỗi mask, rồi
nối hai dãy này lại.

Bây giờ ta có thể đưa ra chứng minh.

Trước tiên, ta chứng minh rằng mask đầu và mask cuối khác nhau đúng hai bit. Để làm vậy, chỉ cần lưu ý
rằng mask đầu của dãy $G(N)$ sẽ có dạng $N-K$ chữ số $0$, theo sau là $K$ chữ số $1$. Vì
bit đầu được đặt là $0$, sau đó là $(N-K-1)$ chữ số $0$, sau đó là $K$ bit được đặt, và mask cuối sẽ có dạng $1$, rồi $(N-K)$ chữ số $0$, rồi $K-1$ chữ số $1$.
Áp dụng nguyên lý quy nạp toán học, và dùng công thức cho $G(N)$, kết luận chứng minh.

Bây giờ nhiệm vụ của ta là chỉ ra rằng bất kỳ hai mã kề nhau nào cũng khác nhau đúng hai bit; ta có thể làm điều này bằng cách xét phương trình đệ quy sinh mã Gray. Giả sử nội dung của hai nửa do $G(N-1)$ tạo thành là đúng. Bây giờ ta cần chứng minh rằng cặp liên tiếp mới được tạo ở chỗ nối (bởi phép nối hai nửa này) cũng hợp lệ, tức chúng khác nhau đúng hai bit.

Điều này có thể làm được, vì ta biết mask cuối của nửa thứ nhất và mask đầu của nửa thứ hai. Mask cuối của nửa thứ nhất sẽ là $1$, rồi $(N-K-1)$ chữ số $0$, rồi $K-1$ chữ số $1$. Và mask đầu của nửa thứ hai sẽ là $0`, rồi $(N-K-2)$ chữ số $0` sẽ theo sau, rồi $K` chữ số `1`. Như vậy, so sánh hai mask, ta tìm được đúng hai bit khác nhau.

Sau đây là một cài đặt ngây thơ hoạt động bằng cách sinh tất cả $2^{n}$ tập con có thể, và tìm các tập con kích thước
$K$.

```{.cpp file=generate_all_combinations_naive}
int gray_code (int n) {
    return n ^ (n >> 1);
}

int count_bits (int n) {
    int res = 0;
    for (; n; n >>= 1)
        res += n & 1;
    return res;
}

void all_combinations (int n, int k) {
    for (int i = 0; i < (1 << n); i++) {
        int cur = gray_code (i);
        if (count_bits(cur) == k) {
            for (int j = 0; j < n; j++) {
                if (cur & (1 << j))
                    cout << j + 1;
            }
            cout << "\n";
        }
    }
}
```

Đáng chú ý rằng tồn tại một cài đặt hiệu quả hơn chỉ dựa vào việc xây dựng các tổ hợp hợp lệ và do đó
chạy trong $O\left(N \cdot \binom{N}{K}\right)$, tuy nhiên nó có bản chất đệ quy và với các giá trị $N` nhỏ hơn nó có lẽ có hằng số
lớn hơn lời giải trước.

Cài đặt được suy ra từ công thức:

$$G(N, K) = 0G(N-1, K) \cup 1G(N-1, K-1)^\text{R}$$

Công thức này thu được bằng cách chỉnh sửa phương trình tổng quát xác định mã Gray, và hoạt động bằng cách chọn
dãy con từ các phần tử thích hợp.

Cài đặt của nó như sau:

```{.cpp file=generate_all_combinations_fast}
vector<int> ans;

void gen(int n, int k, int idx, bool rev) {
    if (k > n || k < 0)
        return;

    if (!n) {
        for (int i = 0; i < idx; ++i) {
            if (ans[i])
                cout << i + 1;
        }
        cout << "\n";
        return;
    }

    ans[idx] = rev;
    gen(n - 1, k - rev, idx + 1, false);
    ans[idx] = !rev;
    gen(n - 1, k - !rev, idx + 1, true);
}

void all_combinations(int n, int k) {
    ans.resize(n);
    gen(n, k, 0, false);
}
```
