---
tags:
  - Translated
e_maxx_link: maximum_zero_submatrix
---

# Tìm ma trận con toàn số 0 lớn nhất { #finding-the-largest-zero-submatrix }

Cho một ma trận gồm `n` hàng và `m` cột. Hãy tìm ma trận con lớn nhất chỉ gồm các số 0 (ma trận con là một vùng hình chữ nhật của ma trận).

## Thuật toán { #algorithm }

Gọi các phần tử của ma trận là `a[i][j]`, với `i = 0...n - 1`, `j = 0... m - 1`. Để đơn giản, ta coi mọi phần tử khác 0 đều bằng 1.

### Bước 1: Quy hoạch động phụ { #step-1-auxiliary-dynamic }

Trước tiên, ta tính ma trận phụ sau: `d[i][j]` là hàng gần nhất có số 1 nằm phía trên `a[i][j]`. Nói một cách hình thức, `d[i][j]` là số thứ tự hàng lớn nhất (từ `0` đến `i - 1`) mà tại đó có phần tử bằng `1` ở cột `j`.
Khi duyệt từ góc trên trái xuống góc dưới phải, lúc đang ở hàng `i` ta đã biết các giá trị của hàng trước, nên chỉ cần cập nhật những phần tử có giá trị `1`. Ta có thể lưu các giá trị này trong một mảng đơn `d[i]`, `i = 1...m - 1`, vì ở phần sau của thuật toán ta xử lý ma trận từng hàng một và chỉ cần các giá trị của hàng hiện tại.

<!-- vi:them -->
> **Ghi chú của người dịch:** Chỉ số của mảng này đúng ra chạy từ `0` đến `m - 1`. Ngoài ra, trong cài đặt bên dưới, `d[j]` tính cả hàng `i` (nếu `a[i][j]` bằng `1` thì `d[j] = i`), và bằng `-1` khi cột `j` chưa có số `1` nào.
<!-- /vi:them -->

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

### Bước 2: Giải bài toán { #step-2-problem-solving }

Ta có thể giải bài toán trong $O(n m^2)$ bằng cách duyệt từng hàng, xét mọi cặp cột trái và cột phải có thể của ma trận con. Cạnh dưới của hình chữ nhật là hàng hiện tại, và nhờ `d[i][j]` ta tìm được hàng trên cùng. Tuy nhiên, ta có thể đi xa hơn và cải thiện đáng kể độ phức tạp của lời giải.

Rõ ràng ma trận con toàn 0 cần tìm bị chặn ở cả bốn phía bởi các số 1, khiến nó không thể lớn thêm để cải thiện đáp án. Do đó, ta sẽ không bỏ sót đáp án nếu làm như sau: với mỗi ô `j` ở hàng `i` (hàng dưới cùng của một ma trận con toàn 0 tiềm năng), ta lấy `d[i][j]` làm hàng trên của ma trận con toàn 0 đang xét. Việc còn lại là xác định biên trái và biên phải tối ưu của ma trận con, tức là đẩy nó rộng tối đa sang trái và sang phải của cột `j`.

Đẩy tối đa sang trái nghĩa là gì? Nghĩa là tìm một chỉ số `k1` sao cho `d[i][k1] > d[i][j]`, đồng thời `k1` là chỉ số gần `j` nhất về bên trái. Rõ ràng khi đó `k1 + 1` là số thứ tự cột trái của ma trận con toàn 0 cần tìm. Nếu hoàn toàn không có chỉ số nào như vậy thì đặt `k1` = `-1` (tức là ta đã mở rộng được ma trận con toàn 0 hiện tại sang trái đến tận biên của ma trận `a`).

Tương tự, ta định nghĩa chỉ số `k2` cho biên phải: đó là chỉ số gần `j` nhất về bên phải sao cho `d[i][k2] > d[i][j]` (hoặc `m`, nếu không có chỉ số nào như vậy).

Vậy các chỉ số `k1` và `k2`, nếu ta biết cách tìm chúng hiệu quả, sẽ cho ta mọi thông tin cần thiết về ma trận con toàn 0 hiện tại. Cụ thể, diện tích của nó bằng `(i - d[i][j]) * (k2 - k1 - 1)`.

Làm thế nào để tìm hiệu quả các chỉ số `k1` và `k2` này với `i` và `j` cố định? Ta làm được việc đó trong $O(1)$ tính trung bình.

Để đạt độ phức tạp đó, ta có thể dùng ngăn xếp (stack) như sau. Trước hết hãy học cách tìm chỉ số `k1`, và lưu giá trị của nó cho mỗi chỉ số `j` trong hàng hiện tại `i` vào ma trận `d1[i][j]`. Để làm vậy, ta duyệt mọi cột `j` từ trái sang phải, và chỉ lưu trong stack những cột có `d[][]` lớn hơn hẳn `d[i][j]`. Rõ ràng khi chuyển từ cột `j` sang cột tiếp theo, ta cần cập nhật nội dung stack. Khi trên đỉnh stack có phần tử không phù hợp (tức là `d[][] <= d[i][j]`) thì lấy nó ra. Dễ hiểu rằng chỉ cần xóa phần tử ở đỉnh stack, không cần xóa ở bất kỳ vị trí nào khác (vì stack chứa một dãy cột có `d` tăng dần).

Giá trị `d1[i][j]` với mỗi `j` bằng giá trị đang nằm trên đỉnh stack tại thời điểm đó.

Quy hoạch động `d2[i][j]` để tìm các chỉ số `k2` được làm tương tự, chỉ khác là phải duyệt các cột từ phải sang trái.

Rõ ràng vì trên mỗi hàng có đúng `m` phần tử được thêm vào stack, số lần xóa cũng không thể nhiều hơn, nên tổng độ phức tạp là tuyến tính, và độ phức tạp cuối cùng của thuật toán là $O(nm)$.

Cũng cần lưu ý rằng thuật toán này dùng $O(m)$ bộ nhớ (không tính dữ liệu vào, tức ma trận `a[][]`).

### Cài đặt { #implementation }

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
