---
tags:
  - Original
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/factorization.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Phân tích thừa số nguyên

Bài viết này trình bày một số thuật toán phân tích thừa số nguyên. Tốc độ của từng thuật toán có thể khác nhau đáng kể tùy theo dữ liệu đầu vào.

Lưu ý, nếu số cần phân tích thực ra là số nguyên tố thì hầu hết các thuật toán sẽ chạy rất chậm. Điều này đặc biệt đúng với thuật toán phân tích của Fermat, Pollard $p-1$ và Pollard rho.
Vì vậy, hợp lý nhất là thực hiện [kiểm tra tính nguyên tố](primality_tests.md) xác suất hoặc tất định nhanh trước khi phân tích thừa số.

## Chia thử

Đây là thuật toán cơ bản nhất để phân tích một số thành thừa số nguyên tố.

Ta lần lượt chia cho từng ước khả dĩ $d$.
Có thể thấy rằng một số hợp số $n$ không thể có tất cả các thừa số nguyên tố lớn hơn $\sqrt{n}$.
Vì vậy, chỉ cần thử các ước $2 \le d \le \sqrt{n}$, cho phép phân tích thừa số nguyên tố trong $O(\sqrt{n})$.
(Đây là thời gian [giả đa thức](https://en.wikipedia.org/wiki/Pseudo-polynomial_time), tức đa thức theo giá trị đầu vào nhưng tăng theo hàm mũ theo số bit của đầu vào.)

Ước nhỏ nhất phải là số nguyên tố.
Ta loại thừa số vừa tìm được rồi tiếp tục.
Nếu không tìm thấy ước nào trong đoạn $[2; \sqrt{n}]$, thì bản thân số đó phải là số nguyên tố.

```{.cpp file=factorization_trial_division1}
vector<long long> trial_division1(long long n) {
    vector<long long> factorization;
    for (long long d = 2; d * d <= n; d++) {
        while (n % d == 0) {
            factorization.push_back(d);
            n /= d;
        }
    }
    if (n > 1)
        factorization.push_back(n);
    return factorization;
}
```

### Phân tích bằng bánh xe

Đây là một tối ưu của phương pháp chia thử.
Khi đã biết số không chia hết cho $2$, ta không cần kiểm tra các số chẵn khác.
Như vậy, chỉ còn phải kiểm tra $50\%$ các số.
Sau khi tách hết thừa số $2$, số còn lại là số lẻ; ta có thể bắt đầu từ $3$ rồi chỉ xét các số lẻ tiếp theo.

```{.cpp file=factorization_trial_division2}
vector<long long> trial_division2(long long n) {
    vector<long long> factorization;
    while (n % 2 == 0) {
        factorization.push_back(2);
        n /= 2;
    }
    for (long long d = 3; d * d <= n; d += 2) {
        while (n % d == 0) {
            factorization.push_back(d);
            n /= d;
        }
    }
    if (n > 1)
        factorization.push_back(n);
    return factorization;
}
```

Có thể mở rộng phương pháp này thêm.
Nếu số không chia hết cho $3$, ta cũng có thể bỏ qua mọi bội khác của $3$ trong các bước sau.
Do đó, chỉ cần xét các số $5, 7, 11, 13, 17, 19, 23, \dots$.
Các số còn lại có quy luật: ta chỉ cần kiểm tra những số có $d \bmod 6 = 1$ hoặc $d \bmod 6 = 5$.
Như vậy, chỉ còn phải xét $33.3\%$ số nguyên.
Có thể cài đặt bằng cách tách trước các thừa số $2$ và $3$, sau đó bắt đầu từ $5$ và chỉ xét các số dư $1$ và $5$ modulo $6$.

Dưới đây là cách cài đặt với các số nguyên tố $2$, $3$ và $5$.
Ta có thể lưu các bước nhảy cần bỏ qua trong một mảng:

```{.cpp file=factorization_trial_division3}
vector<long long> trial_division3(long long n) {
    vector<long long> factorization;
    for (int d : {2, 3, 5}) {
        while (n % d == 0) {
            factorization.push_back(d);
            n /= d;
        }
    }
    static array<int, 8> increments = {4, 2, 4, 2, 4, 6, 2, 6};
    int i = 0;
    for (long long d = 7; d * d <= n; d += increments[i++]) {
        while (n % d == 0) {
            factorization.push_back(d);
            n /= d;
        }
        if (i == 8)
            i = 0;
    }
    if (n > 1)
        factorization.push_back(n);
    return factorization;
}
```

Nếu tiếp tục mở rộng phương pháp này để xét thêm số nguyên tố, tỷ lệ số cần kiểm tra có thể giảm hơn nữa, nhưng danh sách bước nhảy sẽ lớn hơn.

### Số nguyên tố tính trước

Nếu tiếp tục mở rộng phương pháp bánh xe vô hạn, các số còn lại cần kiểm tra sẽ chỉ là số nguyên tố.
Một cách tốt là tính trước các số nguyên tố bằng [sàng Eratosthenes](sieve-of-eratosthenes.md) đến $\sqrt{n}$ rồi lần lượt thử chúng.

```{.cpp file=factorization_trial_division4}
vector<long long> primes;

vector<long long> trial_division4(long long n) {
    vector<long long> factorization;
    for (long long d : primes) {
        if (d * d > n)
            break;
        while (n % d == 0) {
            factorization.push_back(d);
            n /= d;
        }
    }
    if (n > 1)
        factorization.push_back(n);
    return factorization;
}
```

## Phương pháp phân tích của Fermat

Ta có thể viết số hợp lẻ $n = p \cdot q$ dưới dạng hiệu hai bình phương $n = a^2 - b^2$:

$$n = \left(\frac{p + q}{2}\right)^2 - \left(\frac{p - q}{2}\right)^2$$

Phương pháp phân tích của Fermat tận dụng điều này bằng cách đoán bình phương đầu tiên $a^2$ rồi kiểm tra xem phần còn lại, $b^2 = a^2 - n$, cũng có phải số chính phương hay không.
Nếu có, ta đã tìm được các thừa số $a - b$ và $a + b$ của $n$.

```cpp
int fermat(int n) {
    int a = ceil(sqrt(n));
    int b2 = a*a - n;
    int b = round(sqrt(b2));
    while (b * b != b2) {
        a = a + 1;
        b2 = a*a - n;
        b = round(sqrt(b2));
    }
    return a - b;
}
```

Phương pháp này có thể rất nhanh nếu hiệu giữa hai thừa số $p$ và $q$ nhỏ.
Thuật toán chạy trong $O(|p - q|)$.
Tuy nhiên, trên thực tế phương pháp này ít được dùng; khi hai thừa số cách xa nhau hơn, nó cực kỳ chậm.

Dù vậy, phương pháp này còn có nhiều cách tối ưu.
Xét các bình phương $a^2$ theo modulo một số nhỏ cố định, ta có thể nhận ra một số giá trị $a$ không cần kiểm tra vì $a^2 - n$ không thể là số chính phương.

## Phương pháp Pollard $p - 1$ { data-toc-label="Pollard's <script type='math/tex'>p - 1</script> method" }

Nhiều khả năng số $n$ có ít nhất một thừa số nguyên tố $p$ sao cho $p - 1$ là số **$B$-lũy thừa trơn** với $B$ nhỏ. Số nguyên $m$ được gọi là $B$-lũy thừa trơn nếu mọi lũy thừa nguyên tố chia hết $m$ đều không vượt quá $B$. Chính xác hơn, cho $B \geqslant 1$ và số nguyên dương $m$. Giả sử phân tích thừa số nguyên tố của $m$ là $m = \prod {q_i}^{e_i}$, trong đó mỗi $q_i$ là số nguyên tố và $e_i \geqslant 1$. Khi đó, $m$ là $B$-lũy thừa trơn nếu ${q_i}^{e_i} \leqslant B$ với mọi $i$.
Ví dụ, phân tích thừa số nguyên tố của $4817191$ là $1303 \cdot 3697$.
Các số $1303 - 1$ và $3697 - 1$ lần lượt là $31$-lũy thừa trơn và $16$-lũy thừa trơn, vì $1303 - 1 = 2 \cdot 3 \cdot 7 \cdot 31$ và $3697 - 1 = 2^4 \cdot 3 \cdot 7 \cdot 11$.
Năm 1974, John Pollard đưa ra phương pháp tìm các thừa số $p$ sao cho $p-1$ là $B$-lũy thừa trơn của một số hợp.

Ý tưởng dựa trên [định lý nhỏ Fermat](phi-function.md#application).
Giả sử phân tích của $n$ là $n = p \cdot q$.
Định lý cho biết nếu $a$ nguyên tố cùng nhau với $p$, thì

$$a^{p - 1} \equiv 1 \pmod{p}$$

Điều này cũng có nghĩa

$${\left(a^{(p - 1)}\right)}^k \equiv a^{k \cdot (p - 1)} \equiv 1 \pmod{p}.$$

Vì vậy, với mọi $M$ chia hết cho $p - 1$, ta biết $a^M \equiv 1$.
Suy ra $a^M - 1 = p \cdot r$, do đó $p ~|~ \gcd(a^M - 1, n)$.

Vậy nếu $p - 1$ của một thừa số $p$ của $n$ chia hết $M$, ta có thể lấy ra một thừa số bằng [thuật toán Euclid](euclid-algorithm.md).

Hiển nhiên, giá trị $M$ nhỏ nhất là bội của mọi số $B$-lũy thừa trơn chính là $\text{lcm}(1,~2~,3~,4~,~\dots,~B)$.
Hoặc có thể viết:

$$M = \prod_{\text{prime } q \le B} q^{\lfloor \log_q B \rfloor}$$

Lưu ý, nếu $p-1$ chia hết $M$ với mọi thừa số nguyên tố $p$ của $n$, thì $\gcd(a^M - 1, n)$ chỉ bằng $n$.
Trong trường hợp này ta không thu được thừa số nào.
Vì vậy, ta sẽ tính $\gcd$ nhiều lần trong lúc xây dựng $M$.

Một số hợp có thừa số $p$ sao cho $p-1$ không phải $B$-lũy thừa trơn với $B$ nhỏ.
Ví dụ, với số hợp $100~000~000~000~000~493 = 763~013 \cdot 131~059~365~961$, các giá trị $p-1$ lần lượt là $190~753$-lũy thừa trơn và $1~092~161~383$-lũy thừa trơn.
Ta phải chọn $B \geq 190~753$ để phân tích số này.

Trong cách cài đặt dưới đây, ta bắt đầu với $\mathrm{B} = 10$ rồi tăng $B$ sau mỗi vòng lặp.

```{.cpp file=factorization_p_minus_1}
long long pollards_p_minus_1(long long n) {
    int B = 10;
    long long g = 1;
    while (B <= 1000000 && g < n) {
        long long a = 2 + rand() %  (n - 3);
        g = gcd(a, n);
        if (g > 1)
            return g;

        // compute a^M
        for (int p : primes) {
            if (p >= B)
                continue;
            long long p_power = 1;
            while (p_power * p <= B)
                p_power *= p;
            a = power(a, p_power, n);

            g = gcd(a - 1, n);
            if (g > 1 && g < n)
                return g;
        }
        B *= 2;
    }
    return 1;
}

```

Lưu ý đây là thuật toán xác suất.
Vì vậy, thuật toán có thể không tìm được thừa số nào.

Độ phức tạp mỗi vòng lặp là $O(B \log B \log^2 n)$.

## Thuật toán Pollard rho

Thuật toán Pollard rho là một thuật toán phân tích thừa số khác của John Pollard.

Giả sử phân tích thừa số nguyên tố của số $n$ là $n = p q$.
Thuật toán xét một dãy giả ngẫu nhiên $\{x_i\} = \{x_0,~f(x_0),~f(f(x_0)),~\dots\}$, trong đó $f$ là hàm đa thức; thường chọn $f(x) = (x^2 + c) \bmod n$ với $c = 1$.

Trong trường hợp này, ta không quan tâm đến dãy $\{x_i\}$ mà quan tâm hơn đến dãy $\{x_i \bmod p\}$.
Vì $f$ là hàm đa thức và mọi giá trị đều thuộc đoạn $[0;~p)$, dãy này cuối cùng sẽ lặp theo chu kỳ.
**Nghịch lý ngày sinh** cho biết số phần tử kỳ vọng trước khi bắt đầu lặp là $O(\sqrt{p})$.
Nếu $p$ nhỏ hơn $\sqrt{n}$, chu kỳ có khả năng bắt đầu sau $O(\sqrt[4]{n})$ bước.

Hình dưới đây minh họa một dãy $\{x_i \bmod p\}$ với $n = 2206637$, $p = 317$, $x_0 = 2$ và $f(x) = x^2 + 1$.
Dạng của dãy cho thấy rõ vì sao thuật toán có tên Pollard $\rho$.

<div style="text-align: center;">
  <img src="pollard_rho.png" alt="Minh họa Pollard rho">
</div>

Tuy vậy, vẫn còn một câu hỏi: làm sao tận dụng các tính chất của dãy $\{x_i \bmod p\}$ khi chưa biết chính số $p$?

Điều này khá đơn giản.
Dãy $\{x_i \bmod p\}_{i \le j}$ có chu kỳ khi và chỉ khi tồn tại hai chỉ số $s, t \le j$ sao cho $x_s \equiv x_t \bmod p$.
Có thể viết lại thành $x_s - x_t \equiv 0 \bmod p$, tương đương với $p ~|~ \gcd(x_s - x_t, n)$.

Vì vậy, nếu tìm được hai chỉ số $s$ và $t$ sao cho $g = \gcd(x_s - x_t, n) > 1$, ta đã tìm được chu kỳ và một thừa số $g$ của $n$.
Có thể xảy ra trường hợp $g = n$.
Khi đó ta chưa tìm được thừa số thực sự, nên phải chạy lại thuật toán với tham số khác (giá trị bắt đầu $x_0$ khác hoặc hằng số $c$ khác trong hàm đa thức $f$).

Có thể dùng bất kỳ thuật toán phát hiện chu kỳ phổ biến nào để tìm chu kỳ.

### Thuật toán Floyd tìm chu kỳ

Thuật toán này tìm chu kỳ bằng hai con trỏ di chuyển trên dãy với tốc độ khác nhau.
Trong mỗi vòng lặp, con trỏ thứ nhất tiến một phần tử, còn con trỏ thứ hai tiến qua hai phần tử.
Nếu có chu kỳ, cuối cùng con trỏ thứ hai sẽ gặp con trỏ thứ nhất trong vòng lặp.
Nếu độ dài chu kỳ là $\lambda$ và $\mu$ là chỉ số đầu tiên bắt đầu chu kỳ, thuật toán chạy trong $O(\lambda + \mu)$.

Thuật toán này còn được gọi là [thuật toán Rùa và Thỏ](../others/tortoise_and_hare.md), dựa trên câu chuyện rùa (con trỏ chậm) và thỏ (con trỏ nhanh) đua với nhau.

Có thể dùng thuật toán này để xác định $\lambda$ và $\mu$ (cũng trong $O(\lambda + \mu)$ thời gian và $O(1)$ bộ nhớ).
Khi phát hiện chu kỳ, thuật toán trả về `True`.
Nếu dãy không có chu kỳ, hàm sẽ lặp vô hạn.
Tuy nhiên, trong thuật toán Pollard rho có thể ngăn trường hợp này xảy ra.

```text
function floyd(f, x0):
    tortoise = x0
    hare = f(x0)
    while tortoise != hare:
        tortoise = f(tortoise)
        hare = f(f(hare))
    return true
```

### Cài đặt

Trước tiên là cách cài đặt dùng **thuật toán Floyd tìm chu kỳ**.
Thông thường, thuật toán chạy trong $O(\sqrt[4]{n} \log(n))$.

```{.cpp file=pollard_rho}
long long mult(long long a, long long b, long long mod) {
    return (__int128)a * b % mod;
}

long long f(long long x, long long c, long long mod) {
    return (mult(x, x, mod) + c) % mod;
}

long long rho(long long n, long long x0=2, long long c=1) {
    long long x = x0;
    long long y = x0;
    long long g = 1;
    while (g == 1) {
        x = f(x, c, n);
        y = f(y, c, n);
        y = f(y, c, n);
        g = gcd(abs(x - y), n);
    }
    return g;
}
```

Bảng dưới đây cho biết các giá trị của $x$ và $y$ trong thuật toán với $n = 2206637$, $x_0 = 2$ và $c = 1$.

$$
\newcommand\T{\Rule{0pt}{1em}{.3em}}
\begin{array}{|l|l|l|l|l|l|}
\hline
i & x_i \bmod n & x_{2i} \bmod n & x_i \bmod 317 & x_{2i} \bmod 317 & \gcd(x_i - x_{2i}, n) \\
\hline
0   & 2       & 2       & 2       & 2       & -   \\
1   & 5       & 26      & 5       & 26      & 1   \\
2   & 26      & 458330  & 26      & 265     & 1   \\
3   & 677     & 1671573 & 43      & 32      & 1   \\
4   & 458330  & 641379  & 265     & 88      & 1   \\
5   & 1166412 & 351937  & 169     & 67      & 1   \\
6   & 1671573 & 1264682 & 32      & 169     & 1   \\
7   & 2193080 & 2088470 & 74      & 74      & 317 \\
\hline
\end{array}$$

Cách cài đặt dùng hàm `mult` để nhân hai số nguyên $\le 10^{18}$ mà không tràn số, bằng kiểu `__int128` 128 bit của GCC.
Nếu không có GCC, có thể dùng ý tưởng tương tự như [lũy thừa nhị phân](binary-exp.md).

```{.cpp file=pollard_rho_mult2}
long long mult(long long a, long long b, long long mod) {
    long long result = 0;
    while (b) {
        if (b & 1)
            result = (result + a) % mod;
        a = (a + a) % mod;
        b >>= 1;
    }
    return result;
}
```

Ngoài ra, cũng có thể cài đặt [phép nhân Montgomery](montgomery_multiplication.md).

Như đã nói, nếu $n$ là hợp số và thuật toán trả về chính $n$ làm thừa số thì phải chạy lại với các tham số $x_0$ và $c$ khác.
Ví dụ, lựa chọn $x_0 = c = 1$ không phân tích được $25 = 5 \cdot 5$; thuật toán sẽ trả về $25$.
Tuy nhiên, chọn $x_0 = 1$, $c = 2$ thì sẽ phân tích được số này.

### Thuật toán Brent

Brent đề xuất một phương pháp tương tự Floyd, cũng sử dụng hai con trỏ.
Điểm khác là thay vì lần lượt tiến con trỏ một và hai bước, ta tăng khoảng cách dịch chuyển theo các lũy thừa của $2$.
Khi $2^i$ lớn hơn $\lambda$ và $\mu$, ta sẽ tìm được chu kỳ.

```text
function brent(f, x0):
    tortoise = x0
    hare = f(x0)
    l = 1
    while tortoise != hare:
        tortoise = hare
        repeat l times:
            hare = f(hare)
            if tortoise == hare:
                return true
        l *= 2
    return true
```

Thuật toán Brent cũng chạy tuyến tính, nhưng thường nhanh hơn Floyd vì cần ít lần tính hàm $f$ hơn.

### Cài đặt

Có thể tăng tốc cách cài đặt trực tiếp thuật toán Brent bằng cách bỏ qua các số hạng $x_l - x_k$ khi $k < \frac{3 \cdot l}{2}$.
Ngoài ra, thay vì tính $\gcd$ ở mỗi bước, ta nhân các số hạng với nhau rồi chỉ kiểm tra $\gcd$ sau vài bước; nếu vượt quá thì quay lui.

```{.cpp file=pollard_rho_brent}
long long brent(long long n, long long x0=2, long long c=1) {
    long long x = x0;
    long long g = 1;
    long long q = 1;
    long long xs, y;

    int m = 128;
    int l = 1;
    while (g == 1) {
        y = x;
        for (int i = 1; i < l; i++)
            x = f(x, c, n);
        int k = 0;
        while (k < l && g == 1) {
            xs = x;
            for (int i = 0; i < m && i < l - k; i++) {
                x = f(x, c, n);
                q = mult(q, abs(y - x), n);
            }
            g = gcd(q, n);
            k += m;
        }
        l *= 2;
    }
    if (g == n) {
        do {
            xs = f(xs, c, n);
            g = gcd(abs(xs - y), n);
        } while (g == 1);
    }
    return g;
}
```

Kết hợp phép chia thử với các số nguyên tố nhỏ và phiên bản thuật toán Pollard rho của Brent sẽ tạo thành một thuật toán phân tích thừa số rất mạnh.

## Bài tập

- [SPOJ - FACT0](https://www.spoj.com/problems/FACT0/)
- [SPOJ - FACT1](https://www.spoj.com/problems/FACT1/)
- [SPOJ - FACT2](https://www.spoj.com/problems/FACT2/)
- [GCPC 15 - Divisions](https://codeforces.com/gym/100753)
