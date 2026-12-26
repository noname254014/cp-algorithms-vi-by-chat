---
tags:
  - Translated
e_maxx_link: randomized_heap
---

# Heap ngẫu nhiên { #randomized-heap }

Một heap ngẫu nhiên là một heap mà, thông qua việc sử dụng ngẫu nhiên hóa, cho phép thực hiện tất cả các phép toán trong thời gian kỳ vọng logarit.

Một **min heap** là một cây nhị phân trong đó giá trị của mỗi đỉnh nhỏ hơn hoặc bằng các giá trị của các con của nó.
Do đó giá trị nhỏ nhất của cây luôn nằm ở đỉnh gốc.

Một max heap có thể được định nghĩa theo cách tương tự: bằng cách thay thế nhỏ hơn bằng lớn hơn.

Các phép toán mặc định của một heap là:

- Thêm một giá trị
- Trích xuất giá trị nhỏ nhất
- Xóa giá trị nhỏ nhất
- Hợp hai heap (không xóa các bản sao)
- Xóa một phần tử tùy ý (nếu vị trí của nó trong cây được biết)

Một heap ngẫu nhiên có thể thực hiện tất cả các phép toán này trong thời gian kỳ vọng $O(\log n)$ với một cách cài đặt rất đơn giản.

## Cấu trúc dữ liệu { #data-structure }

Chúng ta có thể mô tả ngay cấu trúc của heap nhị phân:

```{.cpp file=randomized_heap_structure}
struct Tree {
    int value;
    Tree * l = nullptr;
    Tree * r = nullptr;
};
```

Trong đỉnh chúng ta lưu một giá trị.
Ngoài ra chúng ta có các con trỏ đến con trái và con phải, trỏ đến null nếu con tương ứng không tồn tại.

## Các phép toán { #operations }

Không khó để thấy rằng tất cả các phép toán có thể được quy về một phép toán duy nhất: **hợp** hai heap thành một.
Thật vậy, việc thêm một giá trị mới vào heap tương đương với việc hợp heap với một heap bao gồm một đỉnh duy nhất có giá trị đó. 
Tìm giá trị nhỏ nhất không yêu cầu bất kỳ phép toán nào cả - giá trị nhỏ nhất đơn giản là giá trị ở gốc.
Xóa giá trị nhỏ nhất tương đương với kết quả của việc hợp các con trái và phải của đỉnh gốc.
Và xóa một phần tử tùy ý cũng tương tự.
Chúng ta hợp các con của đỉnh và thay thế đỉnh bằng kết quả của việc hợp.

Vì vậy thực tế chúng ta chỉ cần cài đặt phép toán hợp hai heap.
Tất cả các phép toán khác được quy về phép toán này một cách tầm thường.

Cho hai heap $T_1$ và $T_2$.
Rõ ràng rằng gốc của mỗi heap này chứa giá trị nhỏ nhất của nó.
Vì vậy gốc của heap kết quả sẽ là giá trị nhỏ nhất trong hai giá trị này.
Vì vậy chúng ta so sánh cả hai giá trị, và dùng giá trị nhỏ hơn làm gốc mới.
Bây giờ chúng ta phải kết hợp các con của đỉnh đã chọn với heap còn lại.
Để làm điều này chúng ta chọn một trong các con, và hợp nó với heap còn lại.
Do đó chúng ta lại có phép toán hợp hai heap.
Sớm hay muộn quá trình này sẽ kết thúc (số lượng các bước như vậy bị giới hạn bởi tổng chiều cao của hai heap)

Để đạt độ phức tạp logarit trên trung bình, chúng ta cần chỉ định một phương pháp chọn một trong hai con sao cho độ dài đường đi trung bình là logarit.
Không khó để đoán rằng chúng ta sẽ đưa ra quyết định này **ngẫu nhiên**.
Do đó cách cài đặt của phép toán hợp như sau:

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

Ở đây đầu tiên chúng ta kiểm tra xem một trong các heap có rỗng không, thì chúng ta không cần thực hiện bất kỳ hành động hợp nào cả.
Nếu không chúng ta làm cho heap `t1` là cái có giá trị nhỏ hơn (bằng cách hoán đổi `t1` và `t2` nếu cần).
Chúng ta muốn hợp con trái của `t1` với `t2`, do đó chúng ta hoán đổi ngẫu nhiên các con của `t1`, rồi thực hiện việc hợp.

## Độ phức tạp { #complexity }

Chúng ta đưa vào biến ngẫu nhiên $h(T)$ biểu thị **độ dài của đường đi ngẫu nhiên** từ gốc đến lá (độ dài tính bằng số cạnh).
Rõ ràng rằng thuật toán `merge` thực hiện $O(h(T_1) + h(T_2))$ bước.
Do đó để hiểu độ phức tạp của các phép toán, chúng ta phải xem xét biến ngẫu nhiên $h(T)$.

### Giá trị kỳ vọng { #expected-value }

Chúng ta giả sử rằng kỳ vọng $h(T)$ có thể được ước lượng từ trên bằng logarit của số lượng đỉnh trong heap:

$$\mathbf{E} h(T) \le \log(n+1)$$

Điều này có thể dễ dàng chứng minh bằng quy nạp.
Đặt $L$ và $R$ là các cây con trái và phải của gốc $T$, và $n_L$ và $n_R$ là số lượng đỉnh trong chúng ($n = n_L + n_R + 1$).

Dưới đây thể hiện bước quy nạp:

$$\begin{align}
\mathbf{E} h(T) &= 1 + \frac{\mathbf{E} h(L) + \mathbf{E} h(R)}{2} 
\le 1 + \frac{\log(n_L + 1) + \log(n_R + 1)}{2} \\\\
&= 1 + \log\sqrt{(n_L + 1)(n_R + 1)} = \log 2\sqrt{(n_L + 1)(n_R + 1)} \\\\
&\le \log \frac{2\left((n_L + 1) + (n_R + 1)\right)}{2} = \log(n_L + n_R + 2) = \log(n+1)
\end{align}$$

### Vượt quá giá trị kỳ vọng { #exceeding-the-expected-value }

Tất nhiên chúng ta vẫn chưa hài lòng.
Giá trị kỳ vọng của $h(T)$ không nói gì về trường hợp xấu nhất.
Vẫn có thể các đường đi từ gốc đến các đỉnh trung bình lớn hơn nhiều so với $\log(n + 1)$ đối với một cây cụ thể.

Hãy chứng minh rằng xác suất vượt quá giá trị kỳ vọng thực sự rất nhỏ:

$${\cal P}(h(T) > (c+1) \log n) < \frac{1}{n^c}$$

với bất kỳ hằng số dương $c$ nào.

Ở đây chúng ta ký hiệu $P$ là tập các đường đi từ gốc của heap đến các lá nơi độ dài vượt quá $(c+1) \log n$.
Lưu ý rằng với bất kỳ đường đi $p$ nào có độ dài $|p|$ xác suất nó sẽ được chọn làm đường đi ngẫu nhiên là $2^{-|p|}$.
Do đó chúng ta có:

$${\cal P}(h(T) > (c+1) \log n) = \sum_{p \in P} 2^{-|p|} < \sum_{p \in P} 2^{-(c+1) \log n} = |P| n^{-(c+1)} \le n^{-c}$$

### Độ phức tạp của thuật toán { #complexity-of-the-algorithm }

Do đó thuật toán `merge`, và do đó tất cả các phép toán khác được biểu diễn bằng nó, có thể được thực hiện trong $O(\log n)$ trên trung bình.

Hơn nữa với bất kỳ hằng số dương $\epsilon$ nào đều tồn tại một hằng số dương $c$, sao cho xác suất phép toán sẽ yêu cầu nhiều hơn $c \log n$ bước nhỏ hơn $n^{-\epsilon}$ (theo một nghĩa nào đó điều này mô tả hành vi trường hợp xấu nhất của thuật toán).
