---
tags:
  - Translated
e_maxx_link: reverse_element
---

# Nghịch đảo modulo { #modular-multiplicative-inverse }

## Định nghĩa { #definition }

[Nghịch đảo modulo](http://en.wikipedia.org/wiki/Modular_multiplicative_inverse) (modular multiplicative inverse) của một số nguyên $a$ là một số nguyên $x$ sao cho $a \cdot x$ đồng dư với $1$ theo một modulo $m$ nào đó.
Viết một cách hình thức: ta muốn tìm số nguyên $x$ sao cho

$$a \cdot x \equiv 1 \mod m.$$

Ta cũng sẽ ký hiệu ngắn gọn $x$ là $a^{-1}$.

Cần lưu ý rằng nghịch đảo modulo không phải lúc nào cũng tồn tại. Ví dụ, lấy $m = 4$, $a = 2$.
Bằng cách kiểm tra mọi giá trị có thể theo modulo $m$, rõ ràng ta không thể tìm được $a^{-1}$ thỏa mãn đẳng thức trên.
Có thể chứng minh rằng nghịch đảo modulo tồn tại khi và chỉ khi $a$ và $m$ nguyên tố cùng nhau (tức là $\gcd(a, m) = 1$).

Trong bài viết này, ta trình bày hai phương pháp tìm nghịch đảo modulo khi nó tồn tại, và một phương pháp tìm nghịch đảo modulo cho tất cả các số trong thời gian tuyến tính.

## Tìm nghịch đảo modulo bằng thuật toán Euclid mở rộng { #finding-the-modular-inverse-using-extended-euclidean-algorithm }

Xét phương trình sau (với ẩn $x$ và $y$):

$$a \cdot x + m \cdot y = 1$$

Đây là một [phương trình Diophantine tuyến tính hai ẩn](linear-diophantine-equation.md).
Như đã trình bày trong bài viết liên kết, khi $\gcd(a, m) = 1$, phương trình có nghiệm và có thể tìm bằng [thuật toán Euclid mở rộng](extended-euclid-algorithm.md).
Lưu ý rằng $\gcd(a, m) = 1$ cũng chính là điều kiện để nghịch đảo modulo tồn tại.

Bây giờ, nếu lấy modulo $m$ cả hai vế, ta có thể loại bỏ $m \cdot y$, và phương trình trở thành:

$$a \cdot x \equiv 1 \mod m$$

Như vậy, nghịch đảo modulo của $a$ là $x$.

Cài đặt như sau:

```cpp
int x, y;
int g = extended_euclidean(a, m, x, y);
if (g != 1) {
    cout << "No solution!";
}
else {
    x = (x % m + m) % m;
    cout << x << endl;
}
```

Hãy lưu ý cách ta chỉnh lại `x`.
Giá trị `x` trả về từ thuật toán Euclid mở rộng có thể âm, nên `x % m` cũng có thể âm, và ta phải cộng thêm `m` trước rồi mới lấy modulo để đảm bảo kết quả dương.

<div id="fermat-euler"></div>
## Tìm nghịch đảo modulo bằng lũy thừa nhị phân { #finding-the-modular-inverse-using-binary-exponentiation }

Một phương pháp khác để tìm nghịch đảo modulo là dùng định lý Euler, phát biểu rằng đồng dư sau đúng nếu $a$ và $m$ nguyên tố cùng nhau:

$$a^{\phi (m)} \equiv 1 \mod m$$

$\phi$ là [hàm phi Euler](phi-function.md).
Một lần nữa, lưu ý rằng việc $a$ và $m$ nguyên tố cùng nhau cũng chính là điều kiện để nghịch đảo modulo tồn tại.

Nếu $m$ là số nguyên tố, đẳng thức này rút gọn thành [định lý nhỏ Fermat](http://en.wikipedia.org/wiki/Fermat's_little_theorem):

$$a^{m - 1} \equiv 1 \mod m$$

Nhân cả hai vế của các đẳng thức trên với $a^{-1}$, ta thu được:

* Với modulo $m$ tùy ý (nhưng nguyên tố cùng nhau với $a$): $a ^ {\phi (m) - 1} \equiv a ^{-1} \mod m$
* Với modulo $m$ nguyên tố: $a ^ {m - 2} \equiv a ^ {-1} \mod m$

Từ các kết quả này, ta có thể dễ dàng tìm nghịch đảo modulo bằng [thuật toán lũy thừa nhị phân](binary-exp.md) với thời gian $O(\log m)$.

Dù phương pháp này dễ hiểu hơn phương pháp ở mục trước, trong trường hợp $m$ không phải số nguyên tố, ta cần tính hàm phi Euler — việc đòi hỏi phân tích thừa số nguyên tố của $m$, có thể rất khó. Nếu đã biết phân tích thừa số nguyên tố của $m$, độ phức tạp của phương pháp này là $O(\log m)$.

<div id="finding-the-modular-inverse-using-euclidean-division"></div>
## Tìm nghịch đảo modulo với modulo nguyên tố bằng phép chia Euclid { #finding-the-modular-inverse-for-prime-moduli-using-euclidean-division }

Cho modulo nguyên tố $m > a$ (hoặc ta có thể lấy modulo để làm $a$ nhỏ hơn trong 1 bước), theo [phép chia Euclid](https://en.wikipedia.org/wiki/Euclidean_division)

$$m = k \cdot a + r$$

trong đó $k = \left\lfloor \frac{m}{a} \right\rfloor$ và $r = m \bmod a$, khi đó

$$
\begin{align*}
& \implies & 0          & \equiv k \cdot a + r   & \mod m \\
& \iff & r              & \equiv -k \cdot a      & \mod m \\
& \iff & r \cdot a^{-1} & \equiv -k              & \mod m \\
& \iff & a^{-1}         & \equiv -k \cdot r^{-1} & \mod m
\end{align*}
$$

Lưu ý rằng lập luận này không đúng nếu $m$ không phải số nguyên tố, vì việc $a^{-1}$ tồn tại không kéo theo $r^{-1}$ tồn tại trong trường hợp tổng quát. Để thấy rõ điều này, hãy thử tính $5^{-1}$ modulo $12$ bằng công thức trên. Ta mong muốn nhận được $5$, vì $5 \cdot 5 \equiv 1 \bmod 12$. Tuy nhiên, $12 = 2 \cdot 5 + 2$, cho ta $k=2$ và $r=2$, trong khi $2$ không khả nghịch theo modulo $12$.

Tuy nhiên, nếu modulo là số nguyên tố, mọi $a$ thỏa mãn $0 < a < m$ đều khả nghịch theo modulo $m$, và ta có thể viết hàm đệ quy sau (bằng C++) để tính nghịch đảo modulo của $a$ theo modulo $m$

```{.cpp file=modular_inverse_euclidean_division}
int inv(int a) {
  return a <= 1 ? a : m - (long long)(m/a) * inv(m % a) % m;
}
```

Độ phức tạp thời gian chính xác của phép đệ quy này vẫn chưa được biết. Nó nằm đâu đó giữa $O(\frac{\log m}{\log\log m})$ và $O(m^{\frac{1}{3} - \frac{2}{177} + \epsilon})$.
Xem [On the length of Pierce expansions](https://arxiv.org/abs/2211.08374).
Trong thực tế cách cài đặt này chạy nhanh, chẳng hạn với modulo $10^9 + 7$ nó luôn kết thúc trong chưa đến 50 lần gọi.

<div id="mod-inv-all-num"></div>
Áp dụng công thức này, ta cũng có thể tiền xử lý nghịch đảo modulo cho mọi số trong đoạn $[1, m-1]$ trong thời gian $O(m)$.

```{.cpp file=modular_inverse_euclidean_division_all}
inv[1] = 1;
for(int a = 2; a < m; ++a)
    inv[a] = m - (long long)(m/a) * inv[m%a] % m;
```

## Tìm nghịch đảo modulo cho một mảng các số modulo $m$ { #finding-the-modular-inverse-for-array-of-numbers-modulo-m }

Giả sử ta được cho một mảng và muốn tìm nghịch đảo modulo cho tất cả các số trong mảng (mọi số đều khả nghịch).
Thay vì tính nghịch đảo cho từng số, ta có thể nhân cả tử và mẫu của phân số với tích tiền tố (không tính chính nó) và tích hậu tố (không tính chính nó), để cuối cùng chỉ cần tính đúng một nghịch đảo duy nhất.

$$
\begin{align}
x_i^{-1} &= \frac{1}{x_i} = \frac{\overbrace{x_1 \cdot x_2 \cdots x_{i-1}}^{\text{prefix}_{i-1}} \cdot ~1~ \cdot \overbrace{x_{i+1} \cdot x_{i+2} \cdots x_n}^{\text{suffix}_{i+1}}}{x_1 \cdot x_2 \cdots x_{i-1} \cdot x_i \cdot x_{i+1} \cdot x_{i+2} \cdots x_n} \\
&= \text{prefix}_{i-1} \cdot \text{suffix}_{i+1} \cdot \left(x_1 \cdot x_2 \cdots x_n\right)^{-1}
\end{align}
$$

Trong mã nguồn, ta chỉ cần tạo một mảng tích tiền tố (không tính chính nó, bắt đầu từ phần tử đơn vị), tính nghịch đảo modulo cho tích tất cả các số, rồi nhân nó với tích tiền tố và tích hậu tố (không tính chính nó).
Tích hậu tố được tính bằng cách duyệt ngược từ cuối về đầu.

```cpp
std::vector<int> invs(const std::vector<int> &a, int m) {
    int n = a.size();
    if (n == 0) return {};
    std::vector<int> b(n);
    int v = 1;
    for (int i = 0; i != n; ++i) {
        b[i] = v;
        v = static_cast<long long>(v) * a[i] % m;
    }
    int x, y;
    extended_euclidean(v, m, x, y);
    x = (x % m + m) % m;
    for (int i = n - 1; i >= 0; --i) {
        b[i] = static_cast<long long>(x) * b[i] % m;
        x = static_cast<long long>(x) * a[i] % m;
    }
    return b;
}
```

## Bài tập luyện tập { #practice-problems }

* [UVa 11904 - One Unit Machine](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=3055)
* [Hackerrank - Longest Increasing Subsequence Arrays](https://www.hackerrank.com/contests/world-codesprint-5/challenges/longest-increasing-subsequence-arrays)
* [Codeforces 300C - Beautiful Numbers](http://codeforces.com/problemset/problem/300/C)
* [Codeforces 622F - The Sum of the k-th Powers](http://codeforces.com/problemset/problem/622/F)
* [Codeforces 717A - Festival Organization](http://codeforces.com/problemset/problem/717/A)
* [Codeforces 896D - Nephren Runs a Cinema](http://codeforces.com/problemset/problem/896/D)
