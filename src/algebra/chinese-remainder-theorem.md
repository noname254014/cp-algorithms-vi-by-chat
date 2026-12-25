---
tags:
  - Translated
e_maxx_link: chinese_theorem
---

# Định lý thặng dư Trung Hoa { #chinese-remainder-theorem }

Định lý thặng dư Trung Hoa (gọi tắt là CRT trong phần còn lại của bài viết) được nhà toán học Trung Hoa Tôn Tử (Sun Zi) phát hiện.

## Phát biểu { #formulation }

Đặt $m = m_1 \cdot m_2 \cdots m_k$, trong đó các $m_i$ nguyên tố cùng nhau từng đôi một. Ngoài các $m_i$, ta còn được cho một hệ đồng dư

$$\left\{\begin{array}{rcl}
    a & \equiv & a_1 \pmod{m_1} \\
    a & \equiv & a_2 \pmod{m_2} \\
      & \vdots & \\
    a & \equiv & a_k \pmod{m_k}
\end{array}\right.$$

trong đó $a_i$ là các hằng số cho trước. Dạng gốc của CRT khẳng định rằng hệ đồng dư trên luôn có *một và chỉ một* nghiệm theo modulo $m$.

Ví dụ, hệ đồng dư

$$\left\{\begin{array}{rcl}
    a & \equiv & 2 \pmod{3} \\
    a & \equiv & 3 \pmod{5} \\
    a & \equiv & 2 \pmod{7}
\end{array}\right.$$

có nghiệm là $23$ theo modulo $105$, vì $23 \bmod{3} = 2$, $23 \bmod{5} = 3$, và $23 \bmod{7} = 2$.
Ta có thể viết mọi nghiệm dưới dạng $23 + 105\cdot k$ với $k \in \mathbb{Z}$.


### Hệ quả { #corollary }

Một hệ quả của CRT là phương trình

$$x \equiv a \pmod{m}$$

tương đương với hệ phương trình

$$\left\{\begin{array}{rcl}
    x & \equiv & a_1 \pmod{m_1} \\
      & \vdots & \\
    x & \equiv & a_k \pmod{m_k}
\end{array}\right.$$

(Như ở trên, giả sử $m = m_1 m_2 \cdots m_k$ và các $m_i$ nguyên tố cùng nhau từng đôi một).

## Lời giải cho hai modulo { #solution-for-two-moduli }

Xét hệ hai phương trình với hai số nguyên tố cùng nhau $m_1, m_2$:

$$
\left\{\begin{align}
    a &\equiv a_1 \pmod{m_1} \\
    a &\equiv a_2 \pmod{m_2} \\
\end{align}\right.
$$

Ta muốn tìm nghiệm cho $a \pmod{m_1 m_2}$. Dùng [thuật toán Euclid mở rộng](extended-euclid-algorithm.md), ta có thể tìm các hệ số Bézout $n_1, n_2$ sao cho

$$n_1 m_1 + n_2 m_2 = 1.$$

Thực chất $n_1$ và $n_2$ chính là các [nghịch đảo modulo](module-inverse.md) của $m_1$ và $m_2$ lần lượt theo modulo $m_2$ và $m_1$.
Ta có $n_1 m_1 \equiv 1 \pmod{m_2}$ nên $n_1 \equiv m_1^{-1} \pmod{m_2}$, và ngược lại $n_2 \equiv m_2^{-1} \pmod{m_1}$.

Với hai hệ số đó, ta có thể định nghĩa một nghiệm:

$$a = a_1 n_2 m_2 + a_2 n_1 m_1 \bmod{m_1 m_2}$$

Dễ dàng kiểm chứng đây thực sự là nghiệm bằng cách tính $a \bmod{m_1}$ và $a \bmod{m_2}$.

$$
\begin{array}{rcll}
a & \equiv & a_1 n_2 m_2 + a_2 n_1 m_1 & \pmod{m_1}\\
  & \equiv & a_1 (1 - n_1 m_1) + a_2 n_1 m_1 & \pmod{m_1}\\
  & \equiv & a_1 - a_1 n_1 m_1 + a_2 n_1 m_1 & \pmod{m_1}\\
  & \equiv & a_1 & \pmod{m_1}
\end{array}
$$

Lưu ý rằng định lý thặng dư Trung Hoa cũng đảm bảo chỉ tồn tại duy nhất 1 nghiệm theo modulo $m_1 m_2$.
Điều này cũng dễ chứng minh.

Giả sử có hai nghiệm khác nhau là $x$ và $y$.
Vì $x \equiv a_i \pmod{m_i}$ và $y \equiv a_i \pmod{m_i}$, suy ra $x − y \equiv 0 \pmod{m_i}$ và do đó $x − y \equiv 0 \pmod{m_1 m_2}$, hay tương đương $x \equiv y \pmod{m_1 m_2}$.
Vậy $x$ và $y$ thực chất là cùng một nghiệm.

## Lời giải cho trường hợp tổng quát { #solution-for-general-case }

### Lời giải quy nạp { #inductive-solution }

Vì $m_1 m_2$ nguyên tố cùng nhau với $m_3$, ta có thể lặp lại lời giải cho hai modulo theo quy nạp với số lượng modulo tùy ý.
Đầu tiên ta tính $b_2 := a \pmod{m_1 m_2}$ từ hai đồng dư đầu,
sau đó tính $b_3 := a \pmod{m_1 m_2 m_3}$ từ hai đồng dư $a \equiv b_2 \pmod{m_1 m_2}$ và $a \equiv a_3 \pmod {m_3}$, cứ tiếp tục như vậy.

### Xây dựng trực tiếp { #direct-construction }

Ta cũng có thể xây dựng trực tiếp theo cách tương tự nội suy Lagrange.

Đặt $M_i := \prod_{j \neq i} m_j$ là tích mọi modulo trừ $m_i$, và $N_i$ là nghịch đảo modulo $N_i := M_i^{-1} \bmod{m_i}$.
Khi đó một nghiệm của hệ đồng dư là:

$$a \equiv \sum_{i=1}^k a_i M_i N_i \pmod{m_1 m_2 \cdots m_k}$$

Ta có thể kiểm chứng đây đúng là nghiệm bằng cách tính $a \bmod{m_i}$ với mọi $i$.
Vì $M_j$ là bội của $m_i$ với mọi $i \neq j$, ta có

$$\begin{array}{rcll}
a & \equiv & \sum_{j=1}^k a_j M_j N_j & \pmod{m_i} \\
  & \equiv & a_i M_i N_i              & \pmod{m_i} \\
  & \equiv & a_i M_i M_i^{-1}         & \pmod{m_i} \\
  & \equiv & a_i                      & \pmod{m_i}
\end{array}$$

### Cài đặt { #implementation }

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

## Lời giải khi các modulo không nguyên tố cùng nhau { #solution-for-not-coprime-moduli }

Như đã nêu, thuật toán trên chỉ hoạt động với các modulo nguyên tố cùng nhau $m_1, m_2, \dots m_k$.

Trong trường hợp không nguyên tố cùng nhau, hệ đồng dư có đúng một nghiệm theo modulo $\text{lcm}(m_1, m_2, \dots, m_k)$, hoặc vô nghiệm hoàn toàn.

Ví dụ trong hệ dưới đây, đồng dư thứ nhất suy ra nghiệm là số lẻ, còn đồng dư thứ hai suy ra nghiệm là số chẵn.
Một số không thể vừa lẻ vừa chẵn, nên hệ rõ ràng vô nghiệm.

$$\left\{\begin{align}
    a & \equiv 1 \pmod{4} \\
    a & \equiv 2 \pmod{6}
\end{align}\right.$$

Khá đơn giản để xác định một hệ có nghiệm hay không.
Và nếu có nghiệm, ta có thể dùng thuật toán gốc để giải một hệ đồng dư đã chỉnh sửa đôi chút.

Một đồng dư đơn lẻ $a \equiv a_i \pmod{m_i}$ tương đương với hệ đồng dư $a \equiv a_i \pmod{p_j^{n_j}}$, trong đó $p_1^{n_1} p_2^{n_2}\cdots p_k^{n_k}$ là phân tích thừa số nguyên tố của $m_i$.

Nhờ tính chất này, ta có thể biến đổi hệ đồng dư thành một hệ chỉ có các lũy thừa nguyên tố làm modulo.
Chẳng hạn, hệ đồng dư trên tương đương với:

$$\left\{\begin{array}{ll}
    a \equiv 1          & \pmod{4} \\
    a \equiv 2 \equiv 0 & \pmod{2} \\
    a \equiv 2          & \pmod{3}
\end{array}\right.$$

Do ban đầu một số modulo có ước chung, ta sẽ nhận được vài đồng dư theo cùng một số nguyên tố, nhưng có thể với các lũy thừa khác nhau.

Có thể nhận thấy rằng đồng dư có modulo là lũy thừa nguyên tố lớn nhất sẽ là đồng dư mạnh nhất trong tất cả các đồng dư cùng cơ số nguyên tố đó.
Hoặc nó sẽ mâu thuẫn với một đồng dư nào đó khác, hoặc nó sẽ kéo theo luôn mọi đồng dư còn lại.

Trong ví dụ của ta, đồng dư đầu tiên $a \equiv 1 \pmod{4}$ suy ra $a \equiv 1 \pmod{2}$, do đó mâu thuẫn với đồng dư thứ hai $a \equiv 0 \pmod{2}$.
Vì vậy hệ đồng dư này vô nghiệm.

Nếu không có mâu thuẫn nào, thì hệ phương trình có nghiệm.
Ta có thể bỏ qua tất cả các đồng dư trừ những đồng dư có modulo là lũy thừa nguyên tố cao nhất.
Các modulo này lúc này đã nguyên tố cùng nhau từng đôi, nên ta có thể giải hệ bằng thuật toán đã bàn ở các mục trước.

Ví dụ, hệ dưới đây có nghiệm theo modulo $\text{lcm}(10, 12) = 60$.

$$\left\{\begin{align}
    a & \equiv 3 \pmod{10} \\
    a & \equiv 5 \pmod{12}
\end{align}\right.$$

Hệ đồng dư này tương đương với hệ đồng dư:

$$\left\{\begin{align}
    a & \equiv 3 \equiv 1 \pmod{2} \\
    a & \equiv 3 \equiv 3 \pmod{5} \\
    a & \equiv 5 \equiv 1 \pmod{4} \\
    a & \equiv 5 \equiv 2 \pmod{3}
\end{align}\right.$$

Cặp đồng dư duy nhất có cùng cơ số nguyên tố là $a \equiv 1 \pmod{4}$ và $a \equiv 1 \pmod{2}$.
Đồng dư thứ nhất đã suy ra đồng dư thứ hai, nên ta có thể bỏ qua đồng dư thứ hai và giải hệ sau với các modulo nguyên tố cùng nhau:

$$\left\{\begin{align}
    a & \equiv 3 \equiv 3 \pmod{5} \\
    a & \equiv 5 \equiv 1 \pmod{4} \\
    a & \equiv 5 \equiv 2 \pmod{3}
\end{align}\right.$$

Hệ này có nghiệm $53 \pmod{60}$, và thật vậy $53 \bmod{10} = 3$ và $53 \bmod{12} = 5$.

## Thuật toán Garner { #garners-algorithm }

Một hệ quả khác của CRT là ta có thể biểu diễn các số lớn bằng một mảng các số nguyên nhỏ.

Thay vì thực hiện nhiều phép tính với những con số rất lớn, vốn có thể tốn kém (hãy nghĩ đến việc chia hai số có 1000 chữ số), bạn có thể chọn một vài modulo nguyên tố cùng nhau, biểu diễn số lớn thành một hệ đồng dư, và thực hiện mọi phép toán trên hệ phương trình đó.
Bất kỳ số $a$ nào nhỏ hơn $m_1 m_2 \cdots m_k$ đều có thể biểu diễn thành mảng $a_1, \ldots, a_k$, trong đó $a \equiv a_i \pmod{m_i}$.

Bằng cách dùng thuật toán trên, bạn có thể khôi phục lại số lớn bất cứ khi nào cần.

Ngoài ra, bạn có thể biểu diễn số trong **hệ cơ số hỗn hợp** (mixed radix):

$$a = x_1 + x_2 m_1 + x_3 m_1 m_2 + \ldots + x_k m_1 \cdots m_{k-1} \text{ với }x_i \in [0, m_i)$$

Thuật toán Garner, được bàn trong bài viết riêng [Thuật toán Garner](garners-algorithm.md), giúp tính các hệ số $x_i$.
Và với các hệ số đó, bạn có thể khôi phục lại toàn bộ số ban đầu.

## Bài tập luyện tập: { #practice-problems }

* [Google Code Jam - Golf Gophers](https://github.com/google/coding-competitions-archive/blob/main/codejam/2019/round_1a/golf_gophers/statement.pdf)
* [Hackerrank - Number of sequences](https://www.hackerrank.com/contests/w22/challenges/number-of-sequences)
* [Codeforces - Remainders Game](http://codeforces.com/problemset/problem/687/B)
