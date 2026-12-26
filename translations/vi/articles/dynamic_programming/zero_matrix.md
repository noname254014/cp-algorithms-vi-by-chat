---
tags:
  - Translated
e_maxx_link: maximum_zero_submatrix
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/dynamic_programming/zero_matrix.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Tìm ma trận con toàn số 0 lớn nhất

Bạn được cho một ma trận có `n` hàng và `m` cột. Tìm ma trận con lớn nhất chỉ gồm số 0 (ma trận con là một vùng chữ nhật của ma trận).

## Thuật toán

Các phần tử của ma trận sẽ là `a[i][j]`, với $i = 0 \ldots n - 1$, $j = 0 \ldots m - 1$. Để đơn giản, ta coi mọi số khác 0 đều bằng 1.

### Bước 1: Dữ liệu phụ trợ

Đầu tiên, ta tính ma trận phụ trợ sau: `d[i][j]`, hàng gần nhất có giá trị 1 ở phía trên `a[i][j]`. Nói cách khác, `d[i][j]` là số thứ tự hàng lớn nhất từ `0` đến `i - 1`, trong đó có một phần tử bằng 1 ở cột thứ `j`.

Trong quá trình duyệt từ trái trên xuống phải dưới, khi đứng ở hàng `i`, ta biết giá trị của hàng trước đó, nên chỉ cần cập nhật các phần tử có giá trị 1. Có thể lưu các giá trị trong mảng đơn giản `d[i]`, `i = 1...m-1`, vì trong thuật toán tiếp theo ta sẽ xử lý ma trận theo từng hàng và chỉ cần giá trị của hàng hiện tại.

```cpp
vector<int> d(m, -1);
for (int i = 0; i < n; ++i) {
    for (int j = 0; j < m; ++j) {
        if (a[i][j] == 1) {
            d[j] = i;
        }
    }
}
```

### Bước 2: Giải bài toán

Ta có thể giải bài toán trong $O(n m^2)$ bằng cách duyệt qua các hàng, xét mọi cặp cột trái-phải có thể làm ranh giới cho ma trận con. Đáy của hình chữ nhật là hàng hiện tại, và dùng `d[i][j]` ta có thể tìm hàng trên cùng. Tuy nhiên, ta còn có thể đi xa hơn và cải thiện đáng kể độ phức tạp.

Rõ ràng, ma trận con 0 cần tìm sẽ bị chặn trên bốn cạnh bởi các số 1, các số này ngăn không cho nó mở rộng thêm và cải thiện đáp án. Vì vậy, ta không bỏ sót đáp án nếu làm như sau: với mọi ô `j` trên hàng `i` (hàng dưới cùng của một ma trận con 0 tiềm năng), ta lấy `d[i][j]` làm hàng trên cùng của ma trận con 0 hiện tại. Bây giờ còn phải xác định các ranh giới trái-phải tối ưu, tức là đẩy ma trận con này sang trái và sang phải tối đa quanh cột `j`.

Đẩy tối đa sang trái nghĩa là tìm chỉ số `k1` sao cho `d[i][k1] > d[i][j]` và đồng thời `k1` là chỉ số gần nhất ở trái của `j`. Khi đó `k1 + 1` cho số thứ tự cột trái của ma trận con 0 cần tìm. Nếu không có chỉ số nào như vậy, đặt `k1 = -1` (nghĩa là ta có thể mở rộng ma trận con hiện tại về trái đến tận biên của ma trận `a`).

Lập luận tương tự, ta xác định `k2` cho biên phải: đây là chỉ số gần nhất ở phải của `j` sao cho `d[i][k2] > d[i][j]` (hoặc `m` nếu không tồn tại).

Như vậy, nếu biết cách tìm các chỉ số `k1` và `k2` hiệu quả, ta sẽ có đủ thông tin về ma trận con 0 hiện tại. Đặc biệt, diện tích của nó bằng `(i - d[i][j]) * (k2 - k1 - 1)`.

Làm thế nào để tìm các chỉ số này hiệu quả với cố định `i` và `j`? Ta có thể làm trong $O(1)$ trung bình.

Để đạt độ phức tạp đó, ta có thể dùng ngăn xếp như sau. Trước tiên học cách tìm `k1`, và lưu giá trị của nó cho mỗi chỉ số `j` trong hàng hiện tại `i` vào ma trận `d1[i][j]`. Ta duyệt tất cả các cột `j` từ trái sang phải, và chỉ lưu vào ngăn xếp các cột có `d[][]` lớn hơn `d[i][j]`. Rõ ràng khi chuyển từ cột `j` sang cột kế tiếp, cần cập nhật nội dung ngăn xếp. Khi phần tử ở đỉnh ngăn xếp không thích hợp (tức là `d[][] <= d[i][j]`) thì lấy ra. Dễ thấy là ta chỉ cần xóa từ đỉnh ngăn xếp, không cần xóa ở positions khác (vì ngăn xếp sẽ chứa một dãy tăng của `d`).

Giá trị `d1[i][j]` ở mỗi `j` sẽ là giá trị đang nằm trên đỉnh ngăn xếp.

Quá trình `d2[i][j]` để tìm chỉ số `k2` tương tự, chỉ khác là ta duyệt các cột từ phải sang trái.

Rõ ràng, vì mỗi hàng chỉ thêm đúng `m` phần tử vào ngăn xếp, và không thể có nhiều hơn mức xóa, tổng độ phức tạp sẽ tuyến tính, vì vậy độ phức tạp cuối cùng của thuật toán là $O(nm)$.

Cũng cần lưu ý rằng thuật toán này tiêu tốn $O(m)$ bộ nhớ (không tính dữ liệu đầu vào - ma trận `a[][]`).

### Cài đặt

```cpp
int zero_matrix(vector<vector<int>> a) {
    int n = a.size();
    int m = a[0].size();

    int ans = 0;
    vector<int> d(m, -1), d1(m), d2(m);
    stack<int> st;
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < m; ++j) {
            if (a[i][j] == 1)
                d[j] = i;
        }

        for (int j = 0; j < m; ++j) {
            while (!st.empty() && d[st.top()] <= d[j])
                st.pop();
            d1[j] = st.empty() ? -1 : st.top();
            st.push(j);
        }
        while (!st.empty())
            st.pop();

        for (int j = m - 1; j >= 0; --j) {
            while (!st.empty() && d[st.top()] <= d[j])
                st.pop();
            d2[j] = st.empty() ? m : st.top();
            st.push(j);
        }
        while (!st.empty())
            st.pop();

        for (int j = 0; j < m; ++j)
            ans = max(ans, (i - d[j]) * (d2[j] - d1[j] - 1));
    }
    return ans;
}
```
