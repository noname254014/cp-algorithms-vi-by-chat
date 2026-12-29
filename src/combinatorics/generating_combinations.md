---
title: Generating all K-combinations
tags:
  - Translated
e_maxx_link: generating_combinations
---
# Sinh mọi tổ hợp chập $K$ { #generating-all-k-combinations }

Trong bài này, ta bàn về bài toán sinh mọi tổ hợp chập $K$. Cho các số tự nhiên $N$ và $K$, xét tập các số từ $1$ đến $N$. Nhiệm vụ là liệt kê mọi **tập con kích thước $K$**.

## Sinh tổ hợp chập $K$ kế tiếp theo thứ tự từ điển { #generate-next-lexicographical-k-combination data-toc-label="Sinh tổ hợp chập K kế tiếp theo thứ tự từ điển" }

Đầu tiên, ta sinh chúng theo thứ tự từ điển. Thuật toán cho việc này rất đơn giản. Tổ hợp đầu tiên là ${1, 2, ..., K}$. Giờ hãy xem cách tìm tổ hợp đứng ngay sau nó theo thứ tự từ điển. Để làm vậy, ta xét tổ hợp hiện tại và tìm phần tử ngoài cùng bên phải chưa đạt giá trị lớn nhất có thể của nó. Khi tìm được phần tử này, ta tăng nó thêm $1$, rồi gán cho mọi phần tử đứng sau giá trị hợp lệ nhỏ nhất.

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

## Sinh mọi tổ hợp chập $K$ sao cho hai tổ hợp kề nhau khác nhau một phần tử { #generate-all-k-combinations-such-that-adjacent-combinations-differ-by-one-element data-toc-label="Sinh mọi tổ hợp chập K sao cho hai tổ hợp kề nhau khác nhau một phần tử" }

Lần này ta muốn sinh mọi tổ hợp chập $K$ theo một thứ tự sao cho hai tổ hợp kề nhau khác nhau đúng một phần tử.

Bài toán này có thể giải bằng [mã Gray](../algebra/gray-code.md): nếu gán cho mỗi tập con một bitmask, thì bằng cách sinh và duyệt các bitmask này theo mã Gray, ta thu được đáp án.

Bài toán sinh tổ hợp chập $K$ cũng giải được bằng mã Gray theo một cách khác: sinh mã Gray cho các số từ $0$ đến $2^N - 1$ và chỉ giữ lại những mã chứa $K$ bit $1$. Điều đáng ngạc nhiên là trong dãy thu được gồm các mặt nạ có $K$ bit bật, hai mặt nạ kề nhau bất kỳ (kể cả mặt nạ đầu và mặt nạ cuối, kề nhau theo nghĩa vòng tròn) khác nhau đúng hai bit, đúng với mục tiêu của ta (bỏ một số, thêm một số).

Ta chứng minh điều này:

Để chứng minh, ta nhắc lại rằng dãy $G(N)$ (biểu diễn mã Gray thứ $N$<sup></sup>) có thể thu được như sau:

$$G(N) = 0G(N-1) \cup 1G(N-1)^\text{R}$$

Tức là, xét dãy mã Gray cho $N-1$ và thêm $0$ vào trước mỗi số hạng. Đồng thời xét dãy mã Gray đảo ngược cho $N-1$ và thêm $1$ vào trước mỗi mặt nạ, rồi nối hai dãy này lại.

Giờ ta có thể đưa ra chứng minh.

Trước hết, ta chứng minh mặt nạ đầu và mặt nạ cuối khác nhau đúng hai bit. Để làm vậy, chỉ cần để ý rằng mặt nạ đầu tiên của dãy $G(N)$ có dạng $N-K$ số $0$, theo sau là $K$ số $1$. Vì bit đầu tiên là $0$, sau đó là $(N-K-1)$ số $0$, rồi đến $K$ bit bật, còn mặt nạ cuối cùng có dạng $1$, rồi $(N-K)$ số $0$, rồi $K-1$ số $1$. Áp dụng nguyên lý quy nạp toán học và dùng công thức của $G(N)$, ta hoàn tất chứng minh.

Giờ việc còn lại là chứng minh hai mã kề nhau bất kỳ cũng khác nhau đúng hai bit. Ta làm được điều này bằng cách xét công thức đệ quy sinh mã Gray. Giả sử nội dung của hai nửa tạo từ $G(N-1)$ đã đúng. Giờ ta cần chứng minh cặp kề nhau mới hình thành ở chỗ nối (do ghép hai nửa) cũng hợp lệ, tức là chúng khác nhau đúng hai bit.

Điều này làm được vì ta biết mặt nạ cuối của nửa thứ nhất và mặt nạ đầu của nửa thứ hai. Mặt nạ cuối của nửa thứ nhất là $1$, rồi $(N-K-1)$ số $0$, rồi $K-1$ số $1$. Còn mặt nạ đầu của nửa thứ hai là $0$, tiếp theo là $(N-K-2)$ số $0$, rồi $K$ số $1$. Như vậy, so sánh hai mặt nạ, ta thấy có đúng hai bit khác nhau.

<!-- vi:them -->
> **Ghi chú của người dịch:** Mô tả mặt nạ đầu của nửa thứ hai chưa đúng. Tính cả bit đầu, mặt nạ cuối của nửa thứ nhất là $0\,1\,0^{N-K-1}1^{K-1}$, còn mặt nạ đầu của nửa thứ hai là $1\,1\,0^{N-K}1^{K-2}$ (với $K \ge 2$). Chúng vẫn khác nhau đúng hai bit, nên kết luận không đổi.
<!-- /vi:them -->

Dưới đây là một cài đặt trực tiếp: sinh tất cả $2^{n}$ tập con có thể có rồi tìm các tập con kích thước $K$.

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

Đáng nói thêm là có một cài đặt hiệu quả hơn, chỉ dựng các tổ hợp hợp lệ nên chạy trong $O\left(N \cdot \binom{N}{K}\right)$; tuy nhiên nó mang tính đệ quy, và với $N$ nhỏ có lẽ nó có hằng số lớn hơn lời giải trên.

Cài đặt này được suy ra từ công thức:

$$G(N, K) = 0G(N-1, K) \cup 1G(N-1, K-1)^\text{R}$$

Công thức này thu được bằng cách sửa đổi công thức tổng quát xác định mã Gray, và hoạt động bằng cách chọn dãy con gồm các phần tử thích hợp.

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
