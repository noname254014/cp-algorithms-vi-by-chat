---
tags:
  - Translated
e_maxx_link: chinese_theorem
---

# Định lý thặng dư Trung Hoa (Chinese Remainder Theorem) {: #chinese-remainder-theorem}

**Định lý thặng dư Trung Hoa** (*Chinese Remainder Theorem*, viết tắt là **CRT**) bắt nguồn từ một bài toán được nhà toán học Trung Quốc Tôn Tử trình bày.

## Phát biểu (Formulation) {: #formulation}

Cho $m=m_1m_2\cdots m_k$, trong đó các modulo $m_i$ đôi một nguyên tố cùng nhau. Xét hệ đồng dư:

$$\left\{\begin{array}{rcl}
    a &\equiv& a_1 \pmod{m_1} \\
    a &\equiv& a_2 \pmod{m_2} \\
      &\vdots& \\
    a &\equiv& a_k \pmod{m_k}
\end{array}\right.$$

Với các hằng số $a_i$ đã cho, CRT khẳng định hệ luôn có một nghiệm và nghiệm đó là duy nhất theo modulo $m$.

Ví dụ:

$$\left\{\begin{array}{rcl}
    a &\equiv& 2 \pmod{3} \\
    a &\equiv& 3 \pmod{5} \\
    a &\equiv& 2 \pmod{7}
\end{array}\right.$$

Có nghiệm $a\equiv23\pmod{105}$, vì $23\bmod3=2$, $23\bmod5=3$ và $23\bmod7=2$. Mọi nghiệm nguyên đều có dạng $23+105k$, với $k\in\mathbb Z$.

### Hệ quả (Corollary) {: #corollary}

Phương trình $x\equiv a\pmod m$ tương đương với hệ:

$$\left\{\begin{array}{rcl}
    x &\equiv& a_1 \pmod{m_1} \\
      &\vdots& \\
    x &\equiv& a_k \pmod{m_k}
\end{array}\right.$$

với điều kiện $m=m_1m_2\cdots m_k$ và các $m_i$ đôi một nguyên tố cùng nhau.

## Lời giải cho hai modulo (Solution for two moduli) {: #solution-for-two-moduli}

Xét hệ gồm hai modulo nguyên tố cùng nhau $m_1,m_2$:

$$\left\{\begin{align}
    a &\equiv a_1 \pmod{m_1} \\
    a &\equiv a_2 \pmod{m_2}
\end{align}\right.$$

Ta cần tìm nghiệm theo modulo $m_1m_2$. Dùng [thuật toán Euclid mở rộng](extended-euclid-algorithm.md), ta tìm được các hệ số Bézout $n_1,n_2$ sao cho:

$$n_1m_1+n_2m_2=1.$$

Do đó $n_1$ là nghịch đảo modulo của $m_1$ theo modulo $m_2$, còn $n_2$ là nghịch đảo modulo của $m_2$ theo modulo $m_1$:

$$n_1m_1\equiv1\pmod{m_2},\qquad n_2m_2\equiv1\pmod{m_1}.$$

Một nghiệm có thể được xây dựng như sau:

$$a=(a_1n_2m_2+a_2n_1m_1)\bmod(m_1m_2).$$

Ta có thể kiểm tra bằng cách lấy biểu thức này modulo từng modulo. Chẳng hạn, theo modulo $m_1$:

$$\begin{array}{rcll}
a &\equiv& a_1n_2m_2+a_2n_1m_1 &\pmod{m_1}\\
  &\equiv& a_1(1-n_1m_1)+a_2n_1m_1 &\pmod{m_1}\\
  &\equiv& a_1 &\pmod{m_1}.
\end{array}$$

Nghiệm là duy nhất theo modulo $m_1m_2$. Thật vậy, nếu $x,y$ đều là nghiệm thì $x-y$ chia hết cho cả $m_1$ và $m_2$. Vì hai modulo nguyên tố cùng nhau, $x-y$ phải chia hết cho tích $m_1m_2$, tức $x\equiv y\pmod{m_1m_2}$.

## Trường hợp tổng quát (General case) {: #solution-for-general-case}

### Xây dựng quy nạp (Inductive solution) {: #inductive-solution}

Có thể áp dụng lời giải cho hai modulo nhiều lần. Trước tiên, kết hợp hai phương trình đầu để tìm nghiệm $b_2$ theo modulo $m_1m_2$. Sau đó kết hợp phương trình này với phương trình thứ ba để tìm nghiệm $b_3$ theo modulo $m_1m_2m_3$, và tiếp tục cho đến khi xử lý hết hệ.

### Xây dựng trực tiếp (Direct construction) {: #direct-construction}

Đặt:

$$M_i=\prod_{j\ne i}m_j,$$

và chọn $N_i$ là nghịch đảo modulo của $M_i$ theo modulo $m_i$, tức $N_i=M_i^{-1}\bmod m_i$. Khi đó nghiệm được cho bởi:

$$a\equiv\sum_{i=1}^{k}a_iM_iN_i\pmod{m_1m_2\cdots m_k}.$$

Khi lấy modulo $m_i$, mọi số hạng ứng với $j\ne i$ đều bằng 0, còn số hạng thứ $i$ trở thành $a_iM_iM_i^{-1}\equiv a_i$. Do đó biểu thức trên thỏa mãn tất cả các phương trình.

### Cài đặt (Implementation) {: #implementation}

```cpp title="chinese_remainder_theorem"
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

Cài đặt giả định các modulo đôi một nguyên tố cùng nhau và tích của chúng nằm trong phạm vi kiểu số nguyên được sử dụng. Hàm `mod_inv` cần được cài đặt bằng thuật toán nghịch đảo modulo phù hợp.

## Các modulo không nguyên tố cùng nhau (Not coprime moduli) {: #solution-for-not-coprime-moduli}

Nếu các modulo không đôi một nguyên tố cùng nhau, hệ có thể không có nghiệm. Khi có nghiệm, nghiệm là duy nhất theo modulo $\operatorname{lcm}(m_1,\ldots,m_k)$.

Ví dụ:

$$\left\{\begin{align}
    a &\equiv 1 \pmod{4} \\
    a &\equiv 2 \pmod{6}
\end{align}\right.$$

Phương trình đầu yêu cầu $a$ lẻ, trong khi phương trình thứ hai yêu cầu $a$ chẵn, nên hệ vô nghiệm.

Có thể phân tích mỗi modulo thành các lũy thừa nguyên tố. Với các phương trình có cùng cơ số nguyên tố, phương trình chứa lũy thừa cao nhất là điều kiện mạnh nhất. Nếu các điều kiện còn lại mâu thuẫn với nó thì hệ vô nghiệm; nếu không, có thể bỏ các điều kiện yếu hơn. Những modulo lũy thừa nguyên tố còn lại sẽ đôi một nguyên tố cùng nhau và có thể giải bằng CRT cơ bản.

Ví dụ, hệ:

$$\left\{\begin{align}
    a &\equiv 3 \pmod{10} \\
    a &\equiv 5 \pmod{12}
\end{align}\right.$$

có nghiệm theo modulo $\operatorname{lcm}(10,12)=60$. Phân tích thành các điều kiện theo lũy thừa nguyên tố cho ta $a\equiv3\pmod5$, $a\equiv1\pmod4$ và $a\equiv2\pmod3$. Nghiệm là $a\equiv53\pmod{60}$; quả thật $53\bmod10=3$ và $53\bmod12=5$.

## Liên hệ với biểu diễn cơ số hỗn hợp (Garner's algorithm) {: #garners-algorithm}

CRT còn cho phép biểu diễn một số lớn bằng một dãy số dư theo các modulo nguyên tố cùng nhau. Thay vì thực hiện trực tiếp phép toán trên số có hàng nghìn chữ số, ta thực hiện phép toán riêng theo từng modulo rồi khôi phục kết quả khi cần.

Một cách biểu diễn tương đương là hệ cơ số hỗn hợp (*mixed radix*):

$$a=x_1+x_2m_1+x_3m_1m_2+\ldots+x_km_1\cdots m_{k-1},\qquad x_i\in[0,m_i).$$

[Thuật toán Garner](garners-algorithm.md) tính các hệ số $x_i$ để khôi phục số ban đầu từ biểu diễn này.

## Bài tập luyện tập (Practice problems) {: #practice-problems}

- [Google Code Jam - Golf Gophers](https://github.com/google/coding-competitions-archive/blob/main/codejam/2019/round_1a/golf_gophers/statement.pdf)
- [HackerRank - Number of sequences](https://www.hackerrank.com/contests/w22/challenges/number-of-sequences)
- [Codeforces - Remainders Game](https://codeforces.com/problemset/problem/687/B)
