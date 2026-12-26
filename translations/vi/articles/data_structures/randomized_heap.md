---
tags:
  - Translated
e_maxx_link: randomized_heap
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/data_structures/randomized_heap.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Randomized Heap

Randomized heap là một heap sử dụng tính ngẫu nhiên để thực hiện mọi thao tác trong thời gian logarit kỳ vọng.

**Min-heap** là cây nhị phân mà giá trị ở mỗi đỉnh nhỏ hơn hoặc bằng giá trị tại các nút con. Do đó, giá trị nhỏ nhất của cây luôn nằm ở nút gốc.

Max-heap được định nghĩa tương tự, chỉ cần thay điều kiện “nhỏ hơn” bằng “lớn hơn”.

Các thao tác cơ bản của heap gồm:

- Thêm một giá trị.
- Lấy giá trị nhỏ nhất.
- Xóa giá trị nhỏ nhất.
- Gộp hai heap (không xóa các phần tử trùng nhau).
- Xóa một phần tử bất kỳ (nếu biết vị trí của nó trong cây).

Randomized heap có thể thực hiện mọi thao tác này trong thời gian kỳ vọng $O(\log n)$ với cách cài đặt rất đơn giản.

## Cấu trúc dữ liệu

Ta có thể mô tả ngay cấu trúc của heap nhị phân:

```{.cpp file=randomized_heap_structure}
struct Tree {
    int value;
    Tree * l = nullptr;
    Tree * r = nullptr;
};
```

Mỗi đỉnh lưu một giá trị. Ngoài ra, ta có con trỏ đến cây con trái và phải; con trỏ tương ứng sẽ là null nếu cây con đó không tồn tại.

## Các thao tác

Có thể thấy mọi thao tác đều quy về một thao tác duy nhất: **gộp** hai heap thành một. Thật vậy, thêm giá trị mới tương đương gộp heap hiện tại với một heap chỉ gồm một nút mang giá trị đó. Việc tìm giá trị nhỏ nhất không cần thao tác nào — giá trị nhỏ nhất chính là giá trị ở gốc. Xóa giá trị nhỏ nhất tương đương lấy kết quả gộp hai cây con của nút gốc. Xóa một phần tử bất kỳ cũng tương tự: gộp các cây con của nút chứa phần tử đó rồi thay nút bằng kết quả.

Vì vậy, ta chỉ cần cài đặt thao tác gộp hai heap. Các thao tác còn lại đều dễ dàng được quy về thao tác này.

Cho hai heap $T_1$ và $T_2$. Gốc của mỗi heap chứa giá trị nhỏ nhất của heap đó. Vì vậy, gốc của heap kết quả sẽ là giá trị nhỏ hơn trong hai giá trị này. Ta so sánh chúng và chọn giá trị nhỏ hơn làm gốc mới. Tiếp theo, cần kết hợp các cây con của nút được chọn với heap còn lại. Ta chọn một trong các cây con rồi gộp nó với heap còn lại; như vậy lại thu được bài toán gộp hai heap. Quá trình này cuối cùng sẽ kết thúc, vì số bước bị giới hạn bởi tổng chiều cao của hai heap.

Để đạt độ phức tạp logarit trung bình, ta cần chọn một trong hai cây con sao cho độ dài đường đi trung bình là logarit. Cách tự nhiên là chọn **ngẫu nhiên**. Khi đó, cài đặt thao tác gộp như sau:

```{.cpp file=randomized_heap_merge}
Tree* merge(Tree* t1, Tree* t2) {
    if (!t1 || !t2)
        return t1 ? t1 : t2;
    if (t2->value < t1->value)
        swap(t1, t2);
    if (rand() & 1)
        swap(t1->l, t1->r);
    t1->l = merge(t1->l, t2);
    return t1;
}
```

Trước tiên, ta kiểm tra xem có heap nào rỗng không; nếu có thì không cần gộp thêm. Nếu cả hai đều không rỗng, ta bảo đảm `t1` là heap có giá trị nhỏ hơn bằng cách hoán đổi `t1` và `t2` nếu cần. Ta muốn gộp cây con trái của `t1` với `t2`, nên hoán đổi ngẫu nhiên hai cây con của `t1`, rồi thực hiện phép gộp.

## Độ phức tạp

Ta xét biến ngẫu nhiên $h(T)$, biểu thị **độ dài đường đi ngẫu nhiên** từ gốc đến lá (độ dài tính theo số cạnh). Rõ ràng, thuật toán `merge` thực hiện $O(h(T_1) + h(T_2))$ bước. Vì vậy, để hiểu độ phức tạp của các thao tác, ta cần xét biến ngẫu nhiên $h(T)$.

### Giá trị kỳ vọng

Ta giả sử có thể chặn trên kỳ vọng của $h(T)$ bằng logarit của số đỉnh trong heap:

$$\mathbf{E} h(T) \le \log(n+1)$$

Có thể chứng minh điều này dễ dàng bằng quy nạp. Gọi $L$ và $R$ là các cây con trái và phải của gốc $T$, còn $n_L$ và $n_R$ là số đỉnh trong chúng ($n = n_L + n_R + 1$).

Bước quy nạp như sau:

$$\begin{align}
\mathbf{E} h(T) &= 1 + \frac{\mathbf{E} h(L) + \mathbf{E} h(R)}{2} 
\le 1 + \frac{\log(n_L + 1) + \log(n_R + 1)}{2} \\\\
&= 1 + \log\sqrt{(n_L + 1)(n_R + 1)} = \log 2\sqrt{(n_L + 1)(n_R + 1)} \\\\
&\le \log \frac{2\left((n_L + 1) + (n_R + 1)\right)}{2} = \log(n_L + n_R + 2) = \log(n+1)
\end{align}$$

### Vượt quá giá trị kỳ vọng

Tuy nhiên, ta vẫn chưa thể yên tâm. Kỳ vọng của $h(T)$ không nói lên điều gì về trường hợp xấu nhất. Với một cây cụ thể, độ dài trung bình của các đường đi từ gốc đến các đỉnh vẫn có thể lớn hơn nhiều so với $\log(n+1)$.

Ta sẽ chứng minh rằng xác suất vượt quá giá trị kỳ vọng thực sự rất nhỏ:

$${\cal P}(h(T) > (c+1) \log n) < \frac{1}{n^c}$$

với mọi hằng số dương $c$.

Gọi $P$ là tập các đường đi từ gốc heap đến lá có độ dài lớn hơn $(c+1) \log n$. Với một đường đi $p$ có độ dài $|p|$, xác suất để nó được chọn làm đường đi ngẫu nhiên là $2^{-|p|}$. Do đó:

$${\cal P}(h(T) > (c+1) \log n) = \sum_{p \in P} 2^{-|p|} < \sum_{p \in P} 2^{-(c+1) \log n} = |P| n^{-(c+1)} \le n^{-c}$$

### Độ phức tạp của thuật toán

Do đó, thuật toán `merge` — và suy ra mọi thao tác được biểu diễn bằng nó — có thể thực hiện trong thời gian trung bình $O(\log n)$.

Hơn nữa, với mọi hằng số dương $\epsilon$, tồn tại hằng số dương $c$ sao cho xác suất một thao tác cần nhiều hơn $c \log n$ bước nhỏ hơn $n^{-\epsilon}$ (theo một nghĩa nào đó, điều này mô tả hành vi trường hợp xấu nhất của thuật toán).
