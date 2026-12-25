---
tags:
  - Translated
e_maxx_link: euler_function
---

# Hàm phi Euler { #eulers-totient-function }

Hàm phi Euler (Euler's totient function), còn gọi là **hàm phi** $\phi (n)$, đếm số lượng số nguyên từ 1 đến $n$ (tính cả 1 và $n$) nguyên tố cùng nhau với $n$. Hai số được gọi là nguyên tố cùng nhau nếu ước chung lớn nhất của chúng bằng $1$ ($1$ được coi là nguyên tố cùng nhau với mọi số).

Dưới đây là giá trị của $\phi(n)$ với một vài số nguyên dương đầu tiên:

$$\begin{array}{|c|c|c|c|c|c|c|c|c|c|c|c|c|c|c|c|c|c|c|c|c|c|}
\hline
n & 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 & 10 & 11 & 12 & 13 & 14 & 15 & 16 & 17 & 18 & 19 & 20 & 21 \\\\ \hline
\phi(n) & 1 & 1 & 2 & 2 & 4 & 2 & 6 & 4 & 6 & 4 & 10 & 4 & 12 & 6 & 8 & 8 & 16 & 6 & 18 & 8 & 12 \\\\ \hline
\end{array}$$

## Tính chất { #properties }

Các tính chất sau đây của hàm phi Euler đủ để tính nó cho mọi số:

  - Nếu $p$ là số nguyên tố, thì $\gcd(p, q) = 1$ với mọi $1 \le q < p$. Do đó ta có:
  
$$\phi (p) = p - 1.$$

  - Nếu $p$ là số nguyên tố và $k \ge 1$, thì có đúng $p^k / p$ số trong đoạn từ $1$ đến $p^k$ chia hết cho $p$.
    Điều đó cho ta:
    
$$\phi(p^k) = p^k - p^{k-1}.$$

  - Nếu $a$ và $b$ nguyên tố cùng nhau, thì:
    
    \[\phi(a b) = \phi(a) \cdot \phi(b).\]
    
    Hệ thức này không dễ thấy ngay. Nó suy ra từ [định lý thặng dư Trung Hoa](chinese-remainder-theorem.md). Định lý thặng dư Trung Hoa bảo đảm rằng với mỗi $0 \le x < a$ và mỗi $0 \le y < b$, tồn tại duy nhất một số $0 \le z < a b$ sao cho $z \equiv x \pmod{a}$ và $z \equiv y \pmod{b}$. Không khó để chứng minh rằng $z$ nguyên tố cùng nhau với $a b$ khi và chỉ khi $x$ nguyên tố cùng nhau với $a$ và $y$ nguyên tố cùng nhau với $b$. Do đó số lượng số nguyên nguyên tố cùng nhau với $a b$ bằng tích số lượng tương ứng của $a$ và $b$.

  - Nói chung, với $a$ và $b$ không nguyên tố cùng nhau, đẳng thức

    \[\phi(ab) = \phi(a) \cdot \phi(b) \cdot \dfrac{d}{\phi(d)}\]

    luôn đúng với $d = \gcd(a, b)$.

Như vậy, dùng ba tính chất đầu tiên, ta có thể tính $\phi(n)$ thông qua phân tích thừa số nguyên tố của $n$ (tách $n$ thành tích các ước nguyên tố).
Nếu $n = {p_1}^{a_1} \cdot {p_2}^{a_2} \cdots {p_k}^{a_k}$, trong đó $p_i$ là các ước nguyên tố phân biệt của $n$,

$$\begin{align}
\phi (n) &= \phi ({p_1}^{a_1}) \cdot \phi ({p_2}^{a_2}) \cdots  \phi ({p_k}^{a_k}) \\\\
&= \left({p_1}^{a_1} - {p_1}^{a_1 - 1}\right) \cdot \left({p_2}^{a_2} - {p_2}^{a_2 - 1}\right) \cdots \left({p_k}^{a_k} - {p_k}^{a_k - 1}\right) \\\\
&= p_1^{a_1} \cdot \left(1 - \frac{1}{p_1}\right) \cdot p_2^{a_2} \cdot \left(1 - \frac{1}{p_2}\right) \cdots p_k^{a_k} \cdot \left(1 - \frac{1}{p_k}\right) \\\\
&= n \cdot \left(1 - \frac{1}{p_1}\right) \cdot \left(1 - \frac{1}{p_2}\right) \cdots \left(1 - \frac{1}{p_k}\right)
\end{align}$$

## Cài đặt { #implementation }

Dưới đây là cài đặt dùng phân tích thừa số trong thời gian $O(\sqrt{n})$:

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

## Hàm phi Euler từ $1$ đến $n$ trong $O(n \log\log{n})$ { #etf_1_to_n }

Nếu ta cần giá trị hàm phi của mọi số từ $1$ đến $n$, thì việc phân tích thừa số tất cả $n$ số sẽ không hiệu quả.
Ta có thể dùng cùng ý tưởng như [sàng Eratosthenes](sieve-of-eratosthenes.md).
Cách làm vẫn dựa trên tính chất nêu trên, nhưng thay vì cập nhật kết quả tạm theo từng ước nguyên tố cho mỗi số, ta tìm tất cả các số nguyên tố rồi với mỗi số nguyên tố, cập nhật kết quả tạm của mọi số chia hết cho số nguyên tố đó.

Vì hướng tiếp cận này về cơ bản giống hệt sàng Eratosthenes, độ phức tạp cũng tương tự: $O(n \log \log n)$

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

### Tìm hàm phi từ $L$ đến $R$ bằng [sàng phân đoạn](sieve-of-eratosthenes.md#segmented-sieve) { #finding-the-totient-from-l-to-r-using-the-segmented-sieve data-toc-label="Tìm hàm phi từ L đến R bằng sàng phân đoạn" }

Nếu cần tính giá trị hàm phi của mọi số trong đoạn từ $L$ đến $R$, ta có thể dùng cách tiếp cận [sàng phân đoạn](sieve-of-eratosthenes.md#segmented-sieve).

Thuật toán trước tiên tiền xử lý tất cả các số nguyên tố đến $\sqrt{R}$ bằng [sàng tuyến tính](prime-sieve-linear.md) với thời gian và bộ nhớ $O(\sqrt{R})$. Sau đó với mỗi số trong đoạn $[L, R]$, nó áp dụng công thức $\phi$ dựa trên phân tích thừa số bằng cách duyệt qua các số nguyên tố này. Ta duy trì một mảng phần dư để theo dõi phần chưa được phân tích của mỗi số. Nếu sau khi xử lý tất cả các số nguyên tố nhỏ mà phần dư vẫn lớn hơn 1, điều đó chứng tỏ có một ước nguyên tố lớn hơn $\sqrt{R}$, và nó được xử lý ở lượt duyệt cuối. Độ phức tạp tổng thể cho việc tính trên đoạn là $O((R - L + 1) \log \log R) + \sqrt{R}$.


```cpp
const long long MAX_RANGE = 1e6 + 6;
vector<long long> primes;
long long phi[MAX_RANGE], rem[MAX_RANGE];

vector<int> linear_sieve(int n) { 
    vector<bool> composite(n + 1, 0);
    vector<int> prime;

    // 0 và 1 không phải hợp số (cũng không phải số nguyên tố)
    composite[0] = composite[1] = 1;

    for(int i = 2; i <= n; i++) {
        if(!composite[i]) prime.push_back(i);
        for(int j = 0; j < prime.size() && i * prime[j] <= n; j++) {
            composite[i * prime[j]] = true;
            if(i % prime[j] == 0) break;
        }
    }
    return prime;
}

// Để lấy giá trị phi(x) với L <= x <= R, dùng phi[x - L].
void segmented_phi(long long L, long long R) { 
    for(long long i = L; i <= R; i++) {
        rem[i - L] = i;
        phi[i - L] = i;
    }

    for(long long i : primes) {
        for(long long j = max(i * i, (L + i - 1) / i * i); j <= R; j += i) {
            phi[j - L] -= phi[j - L] / i;
            while(rem[j - L] % i == 0) rem[j - L] /= i;
        }
    }

    for(long long i = 0; i < R - L + 1; i++) {
        if(rem[i] > 1) phi[i] -= phi[i] / rem[i];
    }
}
```

## Tính chất tổng theo ước { #divsum}

Tính chất thú vị sau do Gauss thiết lập:

$$ \sum_{d|n} \phi{(d)} = n$$

Ở đây tổng lấy theo tất cả các ước dương $d$ của $n$.

Ví dụ, các ước của 10 là 1, 2, 5 và 10.
Do đó $\phi{(1)} + \phi{(2)} + \phi{(5)} + \phi{(10)} = 1 + 1 + 4 + 4 = 10$.

### Tìm hàm phi từ 1 đến $n$ bằng tính chất tổng theo ước { #finding-the-totient-from-1-to-n-using-the-divisor-sum-property data-toc-label="Tìm hàm phi từ 1 đến n bằng tính chất tổng theo ước" }

Tính chất tổng theo ước cũng cho phép ta tính hàm phi của mọi số từ 1 đến $n$.
Cài đặt này đơn giản hơn một chút so với cách trước dựa trên sàng Eratosthenes, nhưng có độ phức tạp tệ hơn một chút: $O(n \log n)$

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

## Ứng dụng trong định lý Euler { #application }

Tính chất nổi tiếng và quan trọng nhất của hàm phi Euler được phát biểu trong **định lý Euler**: 

$$a^{\phi(m)} \equiv 1 \pmod m \quad \text{nếu } a \text{ và } m \text{ nguyên tố cùng nhau.}$$

Trong trường hợp riêng khi $m$ là số nguyên tố, định lý Euler trở thành **định lý nhỏ Fermat**:

$$a^{m - 1} \equiv 1 \pmod m$$

Định lý Euler và hàm phi Euler xuất hiện khá thường xuyên trong ứng dụng thực tế; chẳng hạn cả hai đều được dùng để tính [nghịch đảo modulo](module-inverse.md).

Như một hệ quả trực tiếp, ta cũng thu được đẳng thức:

$$a^n \equiv a^{n \bmod \phi(m)} \pmod m$$

Điều này cho phép tính $x^n \bmod m$ với $n$ rất lớn, đặc biệt khi $n$ là kết quả của một phép tính khác, vì ta có thể tính $n$ dưới một modulo.

### Lý thuyết nhóm { #group-theory }
$\phi(n)$ là [bậc của nhóm nhân modulo n](https://en.wikipedia.org/wiki/Multiplicative_group_of_integers_modulo_n) $(\mathbb Z / n\mathbb Z)^\times$, tức là nhóm các phần tử khả nghịch (những phần tử có nghịch đảo nhân). Các phần tử có nghịch đảo nhân chính là những số nguyên tố cùng nhau với $n$.

[Bậc nhân](https://en.wikipedia.org/wiki/Multiplicative_order) (multiplicative order) của một phần tử $a$ theo modulo $n$, ký hiệu $\operatorname{ord}_n(a)$, là số nguyên dương $k>0$ nhỏ nhất sao cho $a^k \equiv 1 \pmod n$. $\operatorname{ord}_n(a)$ là kích thước của nhóm con sinh bởi $a$, nên theo định lý Lagrange, bậc nhân của mọi $a$ phải là ước của $\phi(n)$. Nếu bậc nhân của $a$ bằng $\phi(n)$, giá trị lớn nhất có thể, thì $a$ là một [căn nguyên thủy](primitive-root.md) và theo định nghĩa nhóm đó là nhóm cyclic. 

## Tổng quát hóa { #generalization }

Có một phiên bản ít được biết đến hơn của đẳng thức cuối cùng ở trên, cho phép tính hiệu quả $x^n \bmod m$ khi $x$ và $m$ không nguyên tố cùng nhau.
Với $x, m$ tùy ý và $n \geq \log_2 m$:

$$x^{n}\equiv x^{\phi(m)+[n \bmod \phi(m)]} \mod m$$

Chứng minh:

Gọi $p_1, \dots, p_t$ là các ước nguyên tố chung của $x$ và $m$, và $k_i$ là số mũ của chúng trong $m$.
Với chúng ta đặt $a = p_1^{k_1} \dots p_t^{k_t}$, nhờ đó $\frac{m}{a}$ nguyên tố cùng nhau với $x$.
Và gọi $k$ là số nhỏ nhất sao cho $a$ là ước của $x^k$.
Giả sử $n \ge k$, ta có thể viết:

$$\begin{align}x^n \bmod m &= \frac{x^k}{a}ax^{n-k}\bmod m \\
&= \frac{x^k}{a}\left(ax^{n-k}\bmod m\right) \bmod m \\
&= \frac{x^k}{a}\left(ax^{n-k}\bmod a \frac{m}{a}\right) \bmod m \\
&=\frac{x^k}{a} a \left(x^{n-k} \bmod \frac{m}{a}\right)\bmod m \\
&= x^k\left(x^{n-k} \bmod \frac{m}{a}\right)\bmod m
\end{align}$$

Sự tương đương giữa dòng thứ ba và dòng thứ tư suy ra từ tính chất $ab \bmod ac = a(b \bmod c)$.
Thật vậy, nếu $b = cd + r$ với $r < c$, thì $ab = acd + ar$ với $ar < ac$.

Vì $x$ và $\frac{m}{a}$ nguyên tố cùng nhau, ta có thể áp dụng định lý Euler để thu được công thức hiệu quả (vì $k$ rất nhỏ; thực tế $k \le \log_2 m$):

$$x^n \bmod m = x^k\left(x^{n-k \bmod \phi(\frac{m}{a})} \bmod \frac{m}{a}\right)\bmod m.$$

Công thức này khó áp dụng trực tiếp, nhưng ta có thể dùng nó để phân tích hành vi của $x^n \bmod m$. Ta thấy dãy lũy thừa $(x^1 \bmod m, x^2 \bmod m, x^3 \bmod m, \dots)$ sẽ đi vào một chu trình có độ dài $\phi\left(\frac{m}{a}\right)$ sau $k$ phần tử đầu tiên (hoặc ít hơn).
$\phi\left(\frac{m}{a}\right)$ là ước của $\phi(m)$ (vì $a$ và $\frac{m}{a}$ nguyên tố cùng nhau nên ta có $\phi(a) \cdot \phi\left(\frac{m}{a}\right) = \phi(m)$), do đó ta cũng có thể nói chu kỳ có độ dài $\phi(m)$.
Và vì $\phi(m) \ge \log_2 m \ge k$, ta có thể kết luận công thức mong muốn, đơn giản hơn nhiều:

$$ x^n \equiv x^{\phi(m)} x^{(n - \phi(m)) \bmod \phi(m)} \bmod m \equiv x^{\phi(m)+[n \bmod \phi(m)]} \mod m.$$

<!-- vi:them -->
> **Ghi chú của người dịch:** Bất đẳng thức $\phi(m) \ge \log_2 m$ ở dòng trên không đúng với mọi $m$ (chẳng hạn với $m = 6$, $\phi(6) = 2 < \log_2 6 \approx 2{,}585$). Tuy nhiên, $\phi(m) \ge k$ vẫn luôn đúng vì với mọi ước nguyên tố $p_i$ có số mũ $k_i \ge 1$ trong $m$, ta có $\phi(m) \ge \phi(p_i^{k_i}) = p_i^{k_i - 1}(p_i - 1) \ge 2^{k_i - 1} \ge k_i \ge k$.
<!-- /vi:them -->

## Bài tập luyện tập { #practice-problems }  

* [SPOJ #4141 "Euler Totient Function" [Difficulty: CakeWalk]](http://www.spoj.com/problems/ETF/)
* [UVA #10179 "Irreducible Basic Fractions" [Difficulty: Easy]](http://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=1120)
* [UVA #10299 "Relatives" [Difficulty: Easy]](http://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=1240)
* [UVA #11327 "Enumerating Rational Numbers" [Difficulty: Medium]](http://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2302)
* [TIMUS #1673 "Admission to Exam" [Difficulty: High]](http://acm.timus.ru/problem.aspx?space=1&num=1673)
* [UVA 10990 - Another New Function](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=1931)
* [Codechef - Golu and Sweetness](https://www.codechef.com/problems/COZIE)
* [SPOJ - LCM Sum](http://www.spoj.com/problems/LCMSUM/)
* [GYM - Simple Calculations  (F)](http://codeforces.com/gym/100975)
* [UVA 13132 - Laser Mirrors](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=5043)
* [SPOJ - GCDEX](http://www.spoj.com/problems/GCDEX/)
* [UVA 12995 - Farey Sequence](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=4878)
* [SPOJ - Totient in Permutation (easy)](http://www.spoj.com/problems/TIP1/)
* [LOJ - Mathematically Hard](http://lightoj.com/volume_showproblem.php?problem=1007)
* [SPOJ - Totient Extreme](http://www.spoj.com/problems/DCEPCA03/)
* [SPOJ - Playing with GCD](http://www.spoj.com/problems/NAJPWG/)
* [SPOJ - G Force](http://www.spoj.com/problems/DCEPC12G/)
* [SPOJ - Smallest Inverse Euler Totient Function](http://www.spoj.com/problems/INVPHI/)
* [Codeforces - Power Tower](http://codeforces.com/problemset/problem/906/D)
* [Kattis - Exponial](https://open.kattis.com/problems/exponial)
* [LeetCode - 372. Super Pow](https://leetcode.com/problems/super-pow/)
* [Codeforces - The Holmes Children](http://codeforces.com/problemset/problem/776/E)
* [Codeforces - Small GCD](https://codeforces.com/contest/1900/problem/D)
