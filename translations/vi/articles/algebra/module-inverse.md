---
tags:
  - Translated
e_maxx_link: reverse_element
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/module-inverse.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Nghịch đảo nhân modulo

## Định nghĩa

[Nghịch đảo nhân modulo](http://en.wikipedia.org/wiki/Modular_multiplicative_inverse) của số nguyên $a$ là số nguyên $x$ sao cho $a \cdot x$ đồng dư với $1$ theo modulo $m$. Viết dưới dạng công thức:

$$a \cdot x \equiv 1 \mod m.$$

Ta cũng ký hiệu $x$ đơn giản là $a^{-1}$.

Nghịch đảo modulo không phải lúc nào cũng tồn tại. Chẳng hạn, với $m = 4$, $a = 2$, kiểm tra mọi giá trị modulo $m$ sẽ cho thấy không có $a^{-1}$ nào thỏa mãn phương trình trên. Có thể chứng minh rằng nghịch đảo modulo tồn tại khi và chỉ khi $a$ và $m$ nguyên tố cùng nhau, tức là $\gcd(a, m) = 1$.

Trong bài này, ta trình bày hai phương pháp tìm nghịch đảo modulo khi nó tồn tại, cùng một phương pháp tính nghịch đảo cho mọi số trong thời gian tuyến tính.

## Tìm nghịch đảo modulo bằng thuật toán Euclid mở rộng

Xét phương trình sau với hai ẩn $x$ và $y$:

$$a \cdot x + m \cdot y = 1$$

Đây là [phương trình Diophantine tuyến tính hai ẩn](linear-diophantine-equation.md). Như trình bày trong bài được liên kết, khi $\gcd(a, m) = 1$, phương trình có nghiệm và có thể tìm nghiệm bằng [thuật toán Euclid mở rộng](extended-euclid-algorithm.md). Lưu ý, $\gcd(a, m) = 1$ cũng chính là điều kiện để nghịch đảo modulo tồn tại.

Lấy hai vế modulo $m$ để loại bỏ số hạng $m \cdot y$, ta được:

$$a \cdot x \equiv 1 \mod m$$

Vậy nghịch đảo modulo của $a$ chính là $x$.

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

Hãy chú ý cách chuẩn hóa `x`. Giá trị `x` do thuật toán Euclid mở rộng trả về có thể âm, nên `x % m` cũng có thể âm. Vì vậy, trước tiên ta cộng thêm `m` để đưa giá trị về không âm.

<div id="fermat-euler"></div>
## Tìm nghịch đảo modulo bằng lũy thừa nhị phân

Một phương pháp khác là dùng định lý Euler, theo đó đồng dư sau đúng nếu $a$ và $m$ nguyên tố cùng nhau:

$$a^{\phi (m)} \equiv 1 \mod m$$

Ở đây, $\phi$ là [hàm phi Euler](phi-function.md). Như đã nêu, điều kiện $a$ và $m$ nguyên tố cùng nhau cũng là điều kiện để nghịch đảo modulo tồn tại.

Nếu $m$ là số nguyên tố, công thức trên trở thành [định lý nhỏ Fermat](http://en.wikipedia.org/wiki/Fermat%27s_little_theorem):

$$a^{m - 1} \equiv 1 \mod m$$

Nhân hai vế của các đồng dư trên với $a^{-1}$, ta có:

* Với modulo $m$ bất kỳ (nhưng phải nguyên tố cùng nhau với $a$): $a ^ {\phi (m) - 1} \equiv a ^{-1} \mod m$
* Với modulo nguyên tố $m$: $a ^ {m - 2} \equiv a ^ {-1} \mod m$

Từ đó, ta có thể dễ dàng tìm nghịch đảo modulo bằng [thuật toán lũy thừa nhị phân](binary-exp.md), với thời gian chạy $O(\log m)$.

Phương pháp này dễ hiểu hơn phương pháp ở phần trước. Tuy nhiên, nếu $m$ không phải số nguyên tố, ta cần tính hàm phi Euler, việc này đòi hỏi phân tích $m$ thành thừa số và có thể rất khó. Nếu đã biết phân tích thừa số nguyên tố của $m$, phương pháp này có độ phức tạp $O(\log m)$.

<div id="finding-the-modular-inverse-using-euclidean-division"></div>
## Tìm nghịch đảo modulo nguyên tố bằng phép chia Euclid

Cho modulo nguyên tố $m > a$ (hoặc có thể lấy modulo để đưa $a$ về giá trị nhỏ hơn trong một bước). Theo [phép chia Euclid](https://en.wikipedia.org/wiki/Euclidean_division), ta có:

$$m = k \cdot a + r$$

trong đó $k = \left\lfloor \frac{m}{a} \right\rfloor$ và $r = m \bmod a$. Khi đó:

$$
\begin{align*}
& \implies & 0          & \equiv k \cdot a + r   & \mod m \\
& \iff & r              & \equiv -k \cdot a      & \mod m \\
& \iff & r \cdot a^{-1} & \equiv -k              & \mod m \\
& \iff & a^{-1}         & \equiv -k \cdot r^{-1} & \mod m
\end{align*}
$$

Lập luận này không đúng nếu $m$ không nguyên tố, vì trong trường hợp tổng quát, sự tồn tại của $a^{-1}$ không kéo theo sự tồn tại của $r^{-1}$. Để thấy điều đó, hãy thử tính $5^{-1}$ modulo $12$ bằng công thức trên. Ta mong muốn nhận được $5$, vì $5 \cdot 5 \equiv 1 \bmod 12$. Tuy nhiên, $12 = 2 \cdot 5 + 2$, nên $k=2$ và $r=2$, mà $2$ không khả nghịch modulo $12$.

Ngược lại, nếu modulo là số nguyên tố, mọi $a$ thỏa $0 < a < m$ đều khả nghịch modulo $m$. Khi đó, ta có thể dùng hàm đệ quy C++ sau để tính nghịch đảo của $a$ theo modulo $m$:

```{.cpp file=modular_inverse_euclidean_division}
int inv(int a) {
  return a <= 1 ? a : m - (long long)(m/a) * inv(m % a) % m;
}
```

Độ phức tạp thời gian chính xác của đệ quy này chưa được biết. Nó nằm đâu đó trong khoảng từ $O(\frac{\log m}{\log\log m})$ đến $O(m^{\frac{1}{3} - \frac{2}{177} + \epsilon})$. Xem bài nghiên cứu [On the length of Pierce expansions](https://arxiv.org/abs/2211.08374). Trên thực tế, cách cài đặt này chạy nhanh; chẳng hạn, với modulo $10^9 + 7$, hàm luôn kết thúc trong chưa đến 50 lần lặp.

<div id="mod-inv-all-num"></div>
Áp dụng công thức này, ta cũng có thể tính trước nghịch đảo modulo của mọi số trong đoạn $[1, m-1]$ trong thời gian $O(m)$:

```{.cpp file=modular_inverse_euclidean_division_all}
inv[1] = 1;
for(int a = 2; a < m; ++a)
    inv[a] = m - (long long)(m/a) * inv[m%a] % m;
```

## Tìm nghịch đảo modulo cho một mảng số

Giả sử ta có một mảng và muốn tìm nghịch đảo modulo của mọi phần tử (tất cả đều khả nghịch). Thay vì tính nghịch đảo riêng cho từng số, ta có thể nhân cả tử và mẫu với tích tiền tố (không gồm chính phần tử đó) và tích hậu tố (cũng không gồm phần tử đó). Nhờ vậy, chỉ cần tính một nghịch đảo:

$$
\begin{align}
x_i^{-1} &= \frac{1}{x_i} = \frac{\overbrace{x_1 \cdot x_2 \cdots x_{i-1}}^{\text{prefix}_{i-1}} \cdot ~1~ \cdot \overbrace{x_{i+1} \cdot x_{i+2} \cdots x_n}^{\text{suffix}_{i+1}}}{x_1 \cdot x_2 \cdots x_{i-1} \cdot x_i \cdot x_{i+1} \cdot x_{i+2} \cdots x_n} \\
&= \text{prefix}_{i-1} \cdot \text{suffix}_{i+1} \cdot \left(x_1 \cdot x_2 \cdots x_n\right)^{-1}
\end{align}
$$

Trong chương trình, ta có thể tạo mảng tích tiền tố (không gồm chính phần tử đó, khởi đầu bằng phần tử đơn vị), tính nghịch đảo modulo của tích tất cả các số, rồi nhân với tích tiền tố và tích hậu tố tương ứng. Tích hậu tố được tính bằng cách duyệt từ cuối mảng về đầu.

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

## Bài tập thực hành

* [UVa 11904 - One Unit Machine](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=3055)
* [Hackerrank - Longest Increasing Subsequence Arrays](https://www.hackerrank.com/contests/world-codesprint-5/challenges/longest-increasing-subsequence-arrays)
* [Codeforces 300C - Beautiful Numbers](http://codeforces.com/problemset/problem/300/C)
* [Codeforces 622F - The Sum of the k-th Powers](http://codeforces.com/problemset/problem/622/F)
* [Codeforces 717A - Festival Organization](http://codeforces.com/problemset/problem/717/A)
* [Codeforces 896D - Nephren Runs a Cinema](http://codeforces.com/problemset/problem/896/D)
