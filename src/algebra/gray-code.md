---
tags:
  - Translated
e_maxx_link: gray_code
---

# Mã Gray { #gray-code }

Mã Gray là một hệ đếm nhị phân trong đó hai giá trị liên tiếp chỉ khác nhau ở đúng một bit. 

Ký hiệu $G(n)$ là biểu diễn của số $n$ dùng mã Gray. Dãy các mã Gray cho các số 3 bit là: 000, 001, 011, 010, 110, 111, 101, 100, nên $G(4) = (110)_2 = 6$. 
Ví dụ, $G(3) = (010)_2$ và $G(4) = (110)_2$ khác nhau đúng ở một bit, bit ngoài cùng bên trái. Tương tự, $G(4) = (110)_2$ và $G(5) = (111)_2$ khác nhau đúng ở một bit, bit ngoài cùng bên phải. Điều này đúng với mọi cặp số liên tiếp. 

Mã này được Frank Gray phát minh năm 1953.

## Tìm mã Gray { #finding-gray-code }

Hãy nhìn vào các bit của số $n$ và các bit của số $G(n)$. Chú ý rằng bit thứ $i$ của $G(n)$ bằng 1 chỉ khi bit thứ $i$ của $n$ bằng 1 và bit thứ $i + 1$ bằng 0 hoặc ngược lại (bit thứ $i$ bằng 0 và bit thứ $i + 1$ bằng 1). Vì vậy, $G(n) = n \oplus (n >> 1)$:  

```cpp
int g (int n) {
    return n ^ (n >> 1);
}
```

## Tìm mã Gray ngược { #finding-inverse-gray-code }

Cho mã Gray $g$, khôi phục số gốc $n$.

Ta sẽ đi từ các bit quan trọng nhất đến các bit ít quan trọng nhất (bit ít quan trọng nhất có chỉ số 1 và bit quan trọng nhất có chỉ số $k$). Quan hệ giữa các bit $n_i$ của số $n$ và các bit $g_i$ của số $g$:

$$\begin{align}
  n_k &= g_k, \\
  n_{k-1} &= g_{k-1} \oplus n_k = g_k \oplus g_{k-1}, \\
  n_{k-2} &= g_{k-2} \oplus n_{k-1} = g_k \oplus g_{k-1} \oplus g_{k-2}, \\
  n_{k-3} &= g_{k-3} \oplus n_{k-2} = g_k \oplus g_{k-1} \oplus g_{k-2} \oplus g_{k-3},
  \vdots
\end{align}$$

Cách dễ nhất để viết nó trong mã là:

```cpp
int rev_g (int g) {
  int n = 0;
  for (; g; g >>= 1)
    n ^= g;
  return n;
}
```

## Ứng dụng thực tế { #practical-applications }
Mã Gray có một số ứng dụng hữu ích, đôi khi khá bất ngờ:

*   Mã Gray $n$ bit tạo thành một chu trình Hamilton trên siêu khối, trong đó mỗi bit tương ứng với một chiều. 

*   Mã Gray được dùng để giảm thiểu lỗi trong chuyển đổi tín hiệu số-sang-tương tự (ví dụ, trong các cảm biến). 

*   Mã Gray có thể được dùng để giải bài toán Tháp Hà Nội.
    Gọi $n$ là số đĩa. Bắt đầu với mã Gray độ dài $n$ gồm toàn số không ($G(0)$) và di chuyển giữa các mã Gray liên tiếp (từ $G(i)$ đến $G(i+1)$).
    Gọi bit thứ $i$ của mã Gray hiện tại đại diện cho đĩa thứ $i$ 
    (bit ít quan trọng nhất tương ứng với đĩa nhỏ nhất và bit quan trọng nhất với đĩa lớn nhất). 
    Vì đúng một bit thay đổi ở mỗi bước, ta có thể coi việc thay đổi bit thứ $i$ là di chuyển đĩa thứ $i$.
    Chú ý rằng có đúng một lựa chọn di chuyển cho mỗi đĩa (trừ đĩa nhỏ nhất) ở mỗi bước (trừ vị trí bắt đầu và kết thúc).
    Luôn có hai lựa chọn di chuyển cho đĩa nhỏ nhất nhưng có một chiến lược sẽ luôn dẫn đến lời giải:
    nếu $n$ lẻ thì dãy các nước đi của đĩa nhỏ nhất trông như $f \to t \to r \to f \to t \to r \to ...$
    trong đó $f$ là cột ban đầu, $t$ là cột đích và $r$ là cột còn lại, và 
    nếu $n$ chẵn: $f \to r \to t \to f \to r \to t \to ...$.

*   Mã Gray cũng được dùng trong lý thuyết thuật toán di truyền.


## Bài tập thực hành { #practice-problems }
*   <a href="https://cses.fi/problemset/task/2205">Gray Code &nbsp;&nbsp;&nbsp;&nbsp; [Difficulty: easy]</a>
*   <a href="http://codeforces.com/problemsets/acmsguru/problem/99999/249">SGU #249 <b>"Matrix"</b> &nbsp;&nbsp;&nbsp;&nbsp; [Difficulty: medium]</a>
