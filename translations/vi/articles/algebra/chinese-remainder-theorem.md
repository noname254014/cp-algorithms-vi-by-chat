---
tags:
  - Translated
e_maxx_link: chinese_theorem
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/chinese-remainder-theorem.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Định lý phần dư Trung Hoa

Định lý phần dư Trung Hoa (sau đây gọi tắt là CRT) được nhà toán học Trung Hoa Tôn Tử phát hiện.

## Phát biểu

Cho $m = m_1 \cdot m_2 \cdots m_k$, trong đó các $m_i$ đôi một nguyên tố cùng nhau. Ngoài các $m_i$, ta còn có hệ đồng dư:

$$\left\{\begin{array}{rcl}
    a & \equiv & a_1 \pmod{m_1} \\
    a & \equiv & a_2 \pmod{m_2} \\
      & \vdots & \\
    a & \equiv & a_k \pmod{m_k}
\end{array}\right.$$

trong đó $a_i$ là các hằng số đã cho. Phát biểu gốc của CRT khẳng định hệ đồng dư này luôn có đúng một nghiệm modulo $m$.

Ví dụ, hệ đồng dư

$$\left\{\begin{array}{rcl}
    a & \equiv & 2 \pmod{3} \\
    a & \equiv & 3 \pmod{5} \\
    a & \equiv & 2 \pmod{7}
\end{array}\right.$$

có nghiệm $23$ modulo $105$, vì $23 \bmod{3} = 2$, $23 \bmod{5} = 3$ và $23 \bmod{7} = 2$.
Ta có thể viết mọi nghiệm dưới dạng $23 + 105\cdot k$ với $k \in \mathbb{Z}$.

### Hệ quả

Một hệ quả của CRT là phương trình

$$x \equiv a \pmod{m}$$

tương đương với hệ phương trình:

$$\left\{\begin{array}{rcl}
    x & \equiv & a_1 \pmod{m_1} \\
      & \vdots & \\
    x & \equiv & a_k \pmod{m_k}
\end{array}\right.$$

(Như trên, giả sử $m = m_1 m_2 \cdots m_k$ và các $m_i$ đôi một nguyên tố cùng nhau.)

## Lời giải cho hai modulo

Xét hệ gồm hai phương trình với $m_1, m_2$ nguyên tố cùng nhau:

$$
\left\{\begin{align}
    a &\equiv a_1 \pmod{m_1} \\
    a &\equiv a_2 \pmod{m_2} \\
\end{align}\right.
$$

Ta cần tìm nghiệm của hệ theo modulo $m_1 m_2$. Dùng [thuật toán Euclid mở rộng](extended-euclid-algorithm.md), ta có thể tìm các hệ số Bézout $n_1, n_2$ sao cho

$$n_1 m_1 + n_2 m_2 = 1.$$

Thực ra, $n_1$ và $n_2$ lần lượt là [nghịch đảo modulo](module-inverse.md) của $m_1$ modulo $m_2$ và của $m_2$ modulo $m_1$.
Ta có $n_1 m_1 \equiv 1 \pmod{m_2}$, nên $n_1 \equiv m_1^{-1} \pmod{m_2}$; tương tự, $n_2 \equiv m_2^{-1} \pmod{m_1}$.

Từ hai hệ số này, ta có thể xác định một nghiệm:

$$a = a_1 n_2 m_2 + a_2 n_1 m_1 \bmod{m_1 m_2}$$

Dễ kiểm tra đây đúng là nghiệm bằng cách tính $a \bmod{m_1}$ và $a \bmod{m_2}$:

$$
\begin{array}{rcll}
a & \equiv & a_1 n_2 m_2 + a_2 n_1 m_1 & \pmod{m_1}\\
  & \equiv & a_1 (1 - n_1 m_1) + a_2 n_1 m_1 & \pmod{m_1}\\
  & \equiv & a_1 - a_1 n_1 m_1 + a_2 n_1 m_1 & \pmod{m_1}\\
  & \equiv & a_1 & \pmod{m_1}
\end{array}
$$

Định lý phần dư Trung Hoa cũng đảm bảo chỉ có duy nhất một nghiệm modulo $m_1 m_2$. Điều này cũng dễ chứng minh.

Giả sử $x$ và $y$ là hai nghiệm khác nhau. Vì $x \equiv a_i \pmod{m_i}$ và $y \equiv a_i \pmod{m_i}$, ta có $x - y \equiv 0 \pmod{m_i}$, do đó $x - y \equiv 0 \pmod{m_1 m_2}$, hay tương đương $x \equiv y \pmod{m_1 m_2}$.
Vậy $x$ và $y$ thực ra là cùng một nghiệm.

## Lời giải cho trường hợp tổng quát

### Lời giải quy nạp

Vì $m_1 m_2$ nguyên tố cùng nhau với $m_3$, ta có thể lặp lại lời giải cho hai modulo theo cách quy nạp để xử lý số lượng modulo bất kỳ.
Trước tiên, tính $b_2 := a \pmod{m_1 m_2}$ từ hai đồng dư đầu tiên.
Sau đó, dùng các đồng dư $a \equiv b_2 \pmod{m_1 m_2}$ và $a \equiv a_3 \pmod {m_3}$ để tính $b_3 := a \pmod{m_1 m_2 m_3}$, v.v.

### Phép dựng trực tiếp

Có thể dựng nghiệm trực tiếp theo cách tương tự phép nội suy Lagrange.

Đặt $M_i := \prod_{j \neq i} m_j$, tức tích của mọi modulo ngoại trừ $m_i$, và gọi $N_i$ là nghịch đảo modulo $N_i := M_i^{-1} \bmod{m_i}$.
Khi đó, một nghiệm của hệ đồng dư là:

$$a \equiv \sum_{i=1}^k a_i M_i N_i \pmod{m_1 m_2 \cdots m_k}$$

Ta có thể kiểm tra đây là nghiệm bằng cách tính $a \bmod{m_i}$ với mọi $i$.
Vì $M_j$ chia hết cho $m_i$ khi $i \neq j$, ta có:

$$\begin{array}{rcll}
a & \equiv & \sum_{j=1}^k a_j M_j N_j & \pmod{m_i} \\
  & \equiv & a_i M_i N_i              & \pmod{m_i} \\
  & \equiv & a_i M_i M_i^{-1}         & \pmod{m_i} \\
  & \equiv & a_i                      & \pmod{m_i}
\end{array}$$

### Cài đặt

```{.cpp file=chinese_remainder_theorem}
struct Congruence {
    long long a, m;
};

long long chinese_remainder_theorem(vector<Congruence> const& congruences) {
    long long M = 1;
    for (auto const& congruence : congruences) {
        M *= congruence.m;
    }

    long long solution = 0;
    for (auto const& congruence : congruences) {
        long long a_i = congruence.a;
        long long M_i = M / congruence.m;
        long long N_i = mod_inv(M_i, congruence.m);
        solution = (solution + a_i * M_i % M * N_i) % M;
    }
    return solution;
}
```

## Lời giải khi các modulo không nguyên tố cùng nhau

Như đã đề cập, thuật toán trên chỉ áp dụng được khi các modulo $m_1, m_2, \dots, m_k$ đôi một nguyên tố cùng nhau.

Trong trường hợp các modulo không nguyên tố cùng nhau, hệ đồng dư có đúng một nghiệm modulo $\text{lcm}(m_1, m_2, \dots, m_k)$ hoặc hoàn toàn không có nghiệm.

Ví dụ, trong hệ sau, đồng dư thứ nhất yêu cầu nghiệm là số lẻ, còn đồng dư thứ hai yêu cầu nghiệm là số chẵn.
Một số không thể vừa chẵn vừa lẻ, nên hệ này rõ ràng vô nghiệm.

$$\left\{\begin{align}
    a & \equiv 1 \pmod{4} \\
    a & \equiv 2 \pmod{6}
\end{align}\right.$$

Việc xác định một hệ có nghiệm hay không khá đơn giản.
Nếu có nghiệm, ta có thể dùng thuật toán ban đầu để giải một hệ đồng dư đã được biến đổi đôi chút.

Một đồng dư đơn $a \equiv a_i \pmod{m_i}$ tương đương với hệ đồng dư $a \equiv a_i \pmod{p_j^{n_j}}$, trong đó $p_1^{n_1} p_2^{n_2}\cdots p_k^{n_k}$ là phân tích $m_i$ thành thừa số nguyên tố.

Dựa trên nhận xét này, ta có thể biến đổi hệ đồng dư thành một hệ chỉ có các lũy thừa nguyên tố làm modulo.
Ví dụ, hệ đồng dư ở trên tương đương với:

$$\left\{\begin{array}{ll}
    a \equiv 1          & \pmod{4} \\
    a \equiv 2 \equiv 0 & \pmod{2} \\
    a \equiv 2          & \pmod{3}
\end{array}\right.$$

Do ban đầu có các modulo chung ước, hệ sau khi biến đổi sẽ có một số đồng dư dựa trên cùng một số nguyên tố, nhưng có thể ứng với các lũy thừa nguyên tố khác nhau.

Có thể thấy đồng dư có modulo là lũy thừa nguyên tố cao nhất sẽ là điều kiện mạnh nhất trong số các đồng dư cùng dựa trên một số nguyên tố.
Đồng dư đó hoặc mâu thuẫn với một đồng dư khác, hoặc đã kéo theo tất cả các đồng dư còn lại.

Trong ví dụ này, đồng dư thứ nhất $a \equiv 1 \pmod{4}$ kéo theo $a \equiv 1 \pmod{2}$, do đó mâu thuẫn với đồng dư thứ hai $a \equiv 0 \pmod{2}$.
Vì vậy, hệ đồng dư này vô nghiệm.

Nếu không có mâu thuẫn thì hệ có nghiệm.
Ta có thể bỏ qua mọi đồng dư, ngoại trừ những đồng dư có modulo là lũy thừa nguyên tố cao nhất.
Các modulo này đôi một nguyên tố cùng nhau, nên có thể giải hệ bằng thuật toán đã trình bày ở trên.

Ví dụ, hệ sau có nghiệm modulo $\text{lcm}(10, 12) = 60$:

$$\left\{\begin{align}
    a & \equiv 3 \pmod{10} \\
    a & \equiv 5 \pmod{12}
\end{align}\right.$$

Hệ đồng dư này tương đương với:

$$\left\{\begin{align}
    a & \equiv 3 \equiv 1 \pmod{2} \\
    a & \equiv 3 \equiv 3 \pmod{5} \\
    a & \equiv 5 \equiv 1 \pmod{4} \\
    a & \equiv 5 \equiv 2 \pmod{3}
\end{align}\right.$$

Các đồng dư duy nhất có cùng số nguyên tố trong modulo là $a \equiv 1 \pmod{4}$ và $a \equiv 1 \pmod{2}$.
Đồng dư thứ nhất đã kéo theo đồng dư thứ hai, nên ta có thể bỏ qua đồng dư thứ hai và thay bằng hệ có các modulo đôi một nguyên tố cùng nhau:

$$\left\{\begin{align}
    a & \equiv 3 \equiv 3 \pmod{5} \\
    a & \equiv 5 \equiv 1 \pmod{4} \\
    a & \equiv 5 \equiv 2 \pmod{3}
\end{align}\right.$$

Hệ có nghiệm $53 \pmod{60}$; quả thực, $53 \bmod{10} = 3$ và $53 \bmod{12} = 5$.

## Thuật toán Garner

Một hệ quả khác của CRT là ta có thể biểu diễn số lớn bằng một mảng các số nguyên nhỏ.

Thay vì thực hiện nhiều phép tính với các số rất lớn — vốn có thể tốn kém, chẳng hạn phép chia các số có 1000 chữ số — ta có thể chọn một số modulo đôi một nguyên tố cùng nhau, biểu diễn số lớn thành một hệ đồng dư và thực hiện các phép toán trên hệ đó.
Mọi số $a$ nhỏ hơn $m_1 m_2 \cdots m_k$ đều có thể được biểu diễn bằng một mảng $a_1, \ldots, a_k$, trong đó $a \equiv a_i \pmod{m_i}$.

Dùng thuật toán ở trên, ta có thể khôi phục số lớn khi cần.

Một cách khác là biểu diễn số theo **hệ cơ số hỗn hợp**:

$$a = x_1 + x_2 m_1 + x_3 m_1 m_2 + \ldots + x_k m_1 \cdots m_{k-1} \text{ with }x_i \in [0, m_i)$$

Trong đó, mỗi hệ số $x_i$ thuộc khoảng $[0, m_i)$.

[Thuật toán Garner](garners-algorithm.md), được trình bày trong bài riêng, tính các hệ số $x_i$.
Sau đó, dùng các hệ số này để khôi phục toàn bộ số.

## Bài tập thực hành

* [Google Code Jam - Golf Gophers](https://github.com/google/coding-competitions-archive/blob/main/codejam/2019/round_1a/golf_gophers/statement.pdf)
* [Hackerrank - Number of sequences](https://www.hackerrank.com/contests/w22/challenges/number-of-sequences)
* [Codeforces - Remainders Game](http://codeforces.com/problemset/problem/687/B)
