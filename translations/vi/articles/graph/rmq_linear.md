---
tags:
  - Translated
e_maxx_link: rmq_linear
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/rmq_linear.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Giải RMQ (Range Minimum Query) bằng cách tìm LCA (Lowest Common Ancestor)

Cho một mảng `A[0..N-1]`.
Với mỗi truy vấn có dạng `[L, R]`, ta muốn tìm giá trị nhỏ nhất trong mảng `A` từ vị trí `L` đến vị trí `R`.
Ta giả sử mảng `A` không thay đổi trong quá trình xử lý, tức là bài viết này mô tả lời giải cho bài toán RMQ tĩnh.

Sau đây là mô tả một lời giải tối ưu về mặt tiệm cận.
Nó tách biệt so với các lời giải khác cho bài toán RMQ, vì nó rất khác với chúng:
nó quy bài toán RMQ về bài toán LCA, rồi dùng [thuật toán Farach-Colton và Bender](lca_farachcoltonbender.md), vốn quy bài toán LCA trở lại một bài toán RMQ chuyên biệt và giải bài toán đó.

## Thuật toán

Ta dựng một **cây Cartesian** từ mảng `A`.
Cây Cartesian của một mảng `A` là một cây nhị phân có tính chất min-heap (giá trị của nút cha phải nhỏ hơn hoặc bằng giá trị của các nút con) sao cho duyệt theo thứ tự trung gian (in-order) của cây sẽ thăm các nút theo cùng thứ tự như trong mảng `A`.

Nói cách khác, cây Cartesian là một cấu trúc dữ liệu đệ quy.
Mảng `A` sẽ được chia thành 3 phần: tiền tố của mảng cho đến phần tử nhỏ nhất, phần tử nhỏ nhất, và hậu tố còn lại.
Gốc của cây sẽ là một nút tương ứng với phần tử nhỏ nhất của mảng `A`, cây con trái sẽ là cây Cartesian của tiền tố, và cây con phải sẽ là cây Cartesian của hậu tố.

Trong hình dưới đây bạn có thể thấy một mảng có độ dài 10 và cây Cartesian tương ứng.
<div style="text-align: center;">
  <img src="CartesianTree.png" alt="Hình ảnh của cây Cartesian">
</div>

Truy vấn cực tiểu trên đoạn `[l, r]` tương đương với truy vấn tổ tiên chung gần nhất `[l', r']`, trong đó `l'` là nút tương ứng với phần tử `A[l]` và `r'` là nút tương ứng với phần tử `A[r]`.
Thật vậy, nút tương ứng với phần tử nhỏ nhất trong đoạn phải là tổ tiên của mọi nút trong đoạn, do đó cũng của `l'` và `r'`.
Điều này tự động suy ra từ tính chất min-heap.
Và nó cũng phải là tổ tiên thấp nhất, vì nếu không `l'` và `r'` sẽ cùng nằm trong cây con trái hoặc cây con phải, điều này tạo ra mâu thuẫn vì trong trường hợp đó phần tử nhỏ nhất thậm chí không nằm trong đoạn.

Trong hình dưới đây bạn có thể thấy các truy vấn LCA cho các truy vấn RMQ `[1, 3]` và `[5, 9]`.
Trong truy vấn thứ nhất, LCA của các nút `A[1]` và `A[3]` là nút tương ứng với `A[2]` có giá trị 2, và trong truy vấn thứ hai, LCA của `A[5]` và `A[9]` là nút tương ứng với `A[8]` có giá trị 3.
<div style="text-align: center;">
  <img src="CartesianTreeLCA.png" alt="Các truy vấn LCA trong cây Cartesian">
</div>

Cây như vậy có thể được dựng trong thời gian $O(N)$, và thuật toán Farach-Colton và Bender có thể tiền xử lý cây trong $O(N)$ và tìm LCA trong $O(1)$.

## Dựng cây Cartesian

Ta sẽ dựng cây Cartesian bằng cách thêm các phần tử lần lượt từng cái một.
Ở mỗi bước, ta duy trì một cây Cartesian hợp lệ cho tất cả các phần tử đã xử lý.
Dễ thấy rằng việc thêm phần tử `s[i]` chỉ có thể thay đổi các nút trên đường đi xa nhất về bên phải — bắt đầu từ gốc và liên tục đi theo nút con phải — của cây.
Cây con của nút có giá trị nhỏ nhất nhưng lớn hơn hoặc bằng `s[i]` trở thành cây con trái của `s[i]`, và cây có gốc `s[i]` sẽ trở thành cây con phải mới của nút có giá trị lớn nhất nhưng nhỏ hơn `s[i]`.

Điều này có thể được cài đặt bằng cách dùng một ngăn xếp để lưu các chỉ số của các nút xa nhất về bên phải.

```cpp
vector<int> parent(n, -1);
stack<int> s;
for (int i = 0; i < n; i++) {
    int last = -1;
    while (!s.empty() && A[s.top()] >= A[i]) {
        last = s.top();
        s.pop();
    }
    if (!s.empty())
        parent[i] = s.top();
    if (last >= 0)
        parent[last] = i;
    s.push(i);
}
```
