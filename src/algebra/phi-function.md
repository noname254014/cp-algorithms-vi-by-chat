---
tags:
  - Translated
e_maxx_link: euler_function
---

# Hàm phi Euler (Euler's totient function) {: #euler-totient-function}

**Hàm phi Euler** $\phi(n)$ đếm số nguyên dương trong đoạn $[1,n]$ nguyên tố cùng nhau với $n$. Hai số được gọi là nguyên tố cùng nhau nếu ước chung lớn nhất của chúng bằng 1.

Một vài giá trị đầu tiên:

$$\begin{array}{|c|c|c|c|c|c|c|c|c|c|c|}
\hline
n & 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 & 10 \\ \hline
\phi(n) & 1 & 1 & 2 & 2 & 4 & 2 & 6 & 4 & 6 & 4 \\ \hline
\end{array}$$

## Các tính chất (Properties) {: #properties}

Các tính chất quan trọng:

- Nếu $p$ là số nguyên tố, mọi số từ 1 đến $p-1$ đều nguyên tố cùng nhau với $p$, nên $\phi(p)=p-1$.
- Với $p$ nguyên tố và $k\ge1$, trong các số từ 1 đến $p^k$ có đúng $p^{k-1}$ số chia hết cho $p$. Vì thế $\phi(p^k)=p^k-p^{k-1}$.
- Nếu $a,b$ nguyên tố cùng nhau thì $\phi(ab)=\phi(a)\phi(b)$. Tính chất này có thể suy ra từ [Định lý thặng dư Trung Hoa](chinese-remainder-theorem.md).
- Tổng quát hơn, với $d=\gcd(a,b)$:

$$\phi(ab)=\phi(a)\phi(b)\frac{d}{\phi(d)}.$$

Từ các tính chất trên, nếu phân tích thừa số nguyên tố của $n$ là $n=p_1^{a_1}p_2^{a_2}\cdots p_k^{a_k}$, ta thu được:

$$\begin{align}
\phi(n)&=\phi(p_1^{a_1})\phi(p_2^{a_2})\cdots\phi(p_k^{a_k})\\
&=p_1^{a_1}\left(1-\frac1{p_1}\right)\cdots p_k^{a_k}\left(1-\frac1{p_k}\right)\\
&=n\prod_{i=1}^{k}\left(1-\frac1{p_i}\right).
\end{align}$$

Lưu ý rằng tích chỉ chạy qua các thừa số nguyên tố **phân biệt** của $n$.

## Cài đặt cho một số (Implementation) {: #implementation}

Phân tích thừa số bằng phép thử chia cho ta thuật toán $O(\sqrt n)$:

```cpp
int phi(int n) {
    int result = n;
    for (int i = 2; i * i <= n; i++) {
        if (n % i == 0) {
            while (n % i == 0)
                n /= i;
            result -= result / i;
        }
    }
    if (n > 1)
        result -= result / n;
    return result;
}
```

Mỗi khi tìm thấy một thừa số nguyên tố $p$, ta chỉ cần cập nhật `result -= result / p` một lần, bất kể số mũ của $p$ là bao nhiêu.

## Tính $\phi(1),\ldots,\phi(n)$ bằng sàng (Totient sieve) {: #etf_1_to_n}

Nếu cần tính hàm phi cho mọi số từ 1 đến $n$, việc phân tích riêng từng số là không hiệu quả. Ta có thể sử dụng ý tưởng của [Sàng Eratosthenes](sieve-of-eratosthenes.md): khởi tạo $\phi(i)=i$, sau đó với mỗi số nguyên tố $p$, cập nhật tất cả bội của $p$ bằng công thức $\phi(j)\leftarrow\phi(j)-\phi(j)/p$.

Độ phức tạp là $O(n\log\log n)$.

```cpp
void phi_1_to_n(int n) {
    vector<int> phi(n + 1);
    for (int i = 0; i <= n; i++)
        phi[i] = i;

    for (int i = 2; i <= n; i++) {
        if (phi[i] == i) {
            for (int j = i; j <= n; j += i)
                phi[j] -= phi[j] / i;
        }
    }
}
```

## Tính trên một đoạn bằng sàng phân đoạn (Segmented totient sieve) {: #finding-the-totient-from-l-to-r-using-the-segmented-sieve}

Để tính $\phi(x)$ cho mọi $x\in[L,R]$ khi $R$ lớn nhưng đoạn ngắn, có thể dùng [sàng phân đoạn](sieve-of-eratosthenes.md#segmented-sieve). Trước hết, tạo danh sách các số nguyên tố đến $\sqrt R$. Với mỗi số trong đoạn, khởi tạo `rem[x-L] = x` và `phi[x-L] = x`; sau đó loại lần lượt từng thừa số nguyên tố và cập nhật kết quả theo công thức Euler. Nếu phần dư cuối cùng lớn hơn 1, nó là một thừa số nguyên tố còn lại và cần được xử lý thêm.

## Tính chất tổng ước số (Divisor sum property) {: #divsum}

Một đẳng thức nổi tiếng của Gauss là:

$$\sum_{d\mid n}\phi(d)=n,$$

trong đó tổng chạy qua tất cả các ước dương $d$ của $n$. Ví dụ, các ước của 10 là 1, 2, 5, 10 và $\phi(1)+\phi(2)+\phi(5)+\phi(10)=1+1+4+4=10$.

Đẳng thức này cũng cho phép tính tất cả giá trị phi đến $n$ trong $O(n\log n)$:

```cpp
void phi_1_to_n(int n) {
    vector<int> phi(n + 1);
    phi[0] = 0;
    phi[1] = 1;
    for (int i = 2; i <= n; i++)
        phi[i] = i - 1;

    for (int i = 2; i <= n; i++)
        for (int j = 2 * i; j <= n; j += i)
              phi[j] -= phi[i];
}
```

## Ứng dụng trong định lý Euler (Application in Euler's theorem) {: #application}

Định lý Euler phát biểu rằng nếu $a$ và $m$ nguyên tố cùng nhau thì:

$$a^{\phi(m)}\equiv1\pmod m.$$

Khi $m$ là số nguyên tố, công thức trở thành định lý Fermat nhỏ:

$$a^{m-1}\equiv1\pmod m.$$

Định lý Euler thường được dùng để tính [nghịch đảo nhân modulo](module-inverse.md) và rút gọn số mũ trong các bài toán lũy thừa modulo.

### Góc nhìn lý thuyết nhóm (Group theory) {: #group-theory}

$\phi(n)$ chính là số phần tử của nhóm nhân modulo $n$, ký hiệu $(\mathbb Z/n\mathbb Z)^\times$. Đây là các lớp dư có nghịch đảo nhân, tương ứng với những số nguyên tố cùng nhau với $n$. Cấp nhân của một phần tử $a$ là số nguyên dương nhỏ nhất $k$ sao cho $a^k\equiv1\pmod n$; theo định lý Lagrange, cấp này chia hết $\phi(n)$. Nếu cấp bằng $\phi(n)$, phần tử đó là một [căn nguyên thủy](primitive-root.md).

## Bài tập luyện tập (Practice problems) {: #practice-problems}

- [SPOJ - Euler Totient Function](https://www.spoj.com/problems/ETF/)
- [UVA - Irreducible Basic Fractions](https://onlinejudge.org/external/101/10179.pdf)
- [SPOJ - LCM Sum](https://www.spoj.com/problems/LCMSUM/)
- [Codeforces - Power Tower](https://codeforces.com/problemset/problem/906/D)
- [LeetCode - Super Pow](https://leetcode.com/problems/super-pow/)
