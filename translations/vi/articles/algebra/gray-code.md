---
tags:
  - Translated
e_maxx_link: gray_code
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/gray-code.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Mã Gray

Mã Gray là một hệ đếm nhị phân trong đó hai giá trị liên tiếp chỉ khác nhau ở một bit.

Ký hiệu $G(n)$ là biểu diễn của số $n$ theo mã Gray. Dãy mã Gray cho các số 3 bit là: 000, 001, 011, 010, 110, 111, 101, 100; do đó $G(4) = (110)_2 = 6$. Chẳng hạn, $G(3) = (010)_2$ và $G(4) = (110)_2$ chỉ khác nhau ở một bit, là bit ngoài cùng bên trái. Tương tự, $G(4) = (110)_2$ và $G(5) = (111)_2$ chỉ khác nhau ở bit ngoài cùng bên phải. Tính chất này đúng với mọi cặp số liên tiếp.

Mã này do Frank Gray phát minh vào năm 1953.

## Tìm mã Gray

Hãy xét các bit của số $n$ và các bit của số $G(n)$. Bit thứ $i$ của $G(n)$ bằng 1 khi và chỉ khi bit thứ $i$ và bit thứ $i+1$ của $n$ khác nhau (một bit bằng 1, bit còn lại bằng 0). Vì vậy, $G(n) = n \oplus (n >> 1)$:

```cpp
int g (int n) {
    return n ^ (n >> 1);
}
```

## Tìm mã Gray ngược

Cho mã Gray $g$, hãy khôi phục số ban đầu $n$.

Ta duyệt từ bit có trọng số lớn nhất đến bit có trọng số nhỏ nhất (bit có trọng số nhỏ nhất mang chỉ số 1, bit có trọng số lớn nhất mang chỉ số $k$). Quan hệ giữa các bit $n_i$ của số $n$ và các bit $g_i$ của số $g$ là:

$$\begin{align}
  n_k &= g_k, \\
  n_{k-1} &= g_{k-1} \oplus n_k = g_k \oplus g_{k-1}, \\
  n_{k-2} &= g_{k-2} \oplus n_{k-1} = g_k \oplus g_{k-1} \oplus g_{k-2}, \\
  n_{k-3} &= g_{k-3} \oplus n_{k-2} = g_k \oplus g_{k-1} \oplus g_{k-2} \oplus g_{k-3},
  \vdots
\end{align}$$

Cách viết đơn giản nhất bằng mã là:

```cpp
int rev_g (int g) {
  int n = 0;
  for (; g; g >>= 1)
    n ^= g;
  return n;
}
```

## Ứng dụng thực tế

Mã Gray có một số ứng dụng hữu ích, đôi khi khá bất ngờ:

* Mã Gray gồm $n$ bit tạo thành một chu trình Hamilton trên siêu lập phương, trong đó mỗi bit tương ứng với một chiều.

* Mã Gray được dùng để giảm thiểu lỗi khi chuyển đổi tín hiệu số sang tương tự (chẳng hạn trong cảm biến).

* Có thể dùng mã Gray để giải bài toán Tháp Hà Nội. Gọi $n$ là số đĩa. Bắt đầu bằng mã Gray độ dài $n$ gồm toàn số 0 ($G(0)$), rồi lần lượt chuyển giữa các mã Gray liên tiếp (từ $G(i)$ sang $G(i+1)$). Xem bit thứ $i$ của mã Gray hiện tại là đĩa thứ $i$ (bit có trọng số nhỏ nhất ứng với đĩa nhỏ nhất, còn bit có trọng số lớn nhất ứng với đĩa lớn nhất). Vì mỗi bước chỉ có đúng một bit thay đổi, ta có thể xem việc thay đổi bit thứ $i$ là di chuyển đĩa thứ $i$. Ở mỗi bước (trừ trạng thái bắt đầu và kết thúc), mỗi đĩa trừ đĩa nhỏ nhất chỉ có đúng một lựa chọn di chuyển. Đĩa nhỏ nhất luôn có hai lựa chọn, nhưng có một chiến lược luôn dẫn đến lời giải: nếu $n$ lẻ, dãy di chuyển của đĩa nhỏ nhất là $f \to t \to r \to f \to t \to r \to ...$, trong đó $f$ là cọc ban đầu, $t$ là cọc đích và $r$ là cọc còn lại; nếu $n$ chẵn, dãy là $f \to r \to t \to f \to r \to t \to ...$.

* Mã Gray còn được sử dụng trong lý thuyết thuật toán di truyền.

## Bài tập thực hành

*   <a href="https://cses.fi/problemset/task/2205">Mã Gray &nbsp;&nbsp;&nbsp;&nbsp; [Độ khó: dễ]</a>
*   <a href="http://codeforces.com/problemsets/acmsguru/problem/99999/249">SGU #249 <b>"Matrix"</b> &nbsp;&nbsp;&nbsp;&nbsp; [Độ khó: trung bình]</a>
