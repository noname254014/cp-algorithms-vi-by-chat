---
tags:
  - Original
---

# Phân tích số nguyên ra thừa số { #integer-factorization }

Trong bài viết này, ta liệt kê một số thuật toán để phân tích số nguyên ra thừa số; tùy thuộc vào dữ liệu đầu vào mà mỗi thuật toán có thể chạy nhanh hoặc chậm ở các mức độ khác nhau.

Lưu ý rằng nếu số bạn muốn phân tích thực chất là số nguyên tố, hầu hết các thuật toán sẽ chạy rất chậm. Điều này đặc biệt đúng với phương pháp phân tích của Fermat, Pollard $p-1$ và Pollard rho.
Do đó, hợp lý nhất là thực hiện một [phép kiểm tra số nguyên tố](primality_tests.md) xác suất (hoặc tất định nhanh) trước khi cố phân tích số đó.

## Chia thử { #trial-division }

Đây là thuật toán cơ bản nhất để tìm phân tích thừa số nguyên tố.

Ta lần lượt chia cho từng ước có thể $d$.
Có thể nhận thấy rằng mọi ước nguyên tố của một hợp số $n$ không thể đều lớn hơn $\sqrt{n}$.
Vì vậy, ta chỉ cần thử các ước $2 \le d \le \sqrt{n}$, cho phép phân tích thừa số nguyên tố trong thời gian $O(\sqrt{n})$.
(Đây là [thời gian giả đa thức](https://en.wikipedia.org/wiki/Pseudo-polynomial_time), tức là đa thức theo giá trị đầu vào nhưng theo hàm mũ đối với số bit của đầu vào.)

Ước tìm được nhỏ nhất chắc chắn phải là số nguyên tố.
Ta chia bỏ thừa số đó ra khỏi $n$ và tiếp tục quá trình.
Nếu không tìm thấy ước nào trong đoạn $[2; \sqrt{n}]$, thì chính số còn lại phải là số nguyên tố.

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

### Phân tích bánh xe { #wheel-factorization }

Đây là một tối ưu của phương pháp chia thử.
Một khi đã biết số đó không chia hết cho 2, ta không cần kiểm tra các số chẵn khác nữa.
Điều này chỉ còn lại $50\%$ số lượng số cần kiểm tra.
Sau khi tách hết thừa số 2 để thu được một số lẻ, ta đơn giản bắt đầu từ 3 và chỉ xét các số lẻ tiếp theo.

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

Phương pháp này có thể mở rộng thêm nữa.
Nếu số đó không chia hết cho 3, ta cũng có thể bỏ qua tất cả các bội khác của 3 trong các bước tính sau.
Vậy ta chỉ cần kiểm tra các số $5, 7, 11, 13, 17, 19, 23, \dots$.
Ta nhận thấy quy luật của những số còn lại này.
Ta chỉ cần kiểm tra tất cả các số có $d \bmod 6 = 1$ và $d \bmod 6 = 5$.
Điều này giảm xuống chỉ còn $33.3\%$ số lượng số cần kiểm tra.
Ta có thể cài đặt bằng cách tách hết các thừa số nguyên tố 2 và 3 trước, sau đó bắt đầu từ 5 và chỉ duyệt các số dư $1$ và $5$ theo modulo $6$.

Dưới đây là cài đặt cho các số nguyên tố 2, 3 và 5.
Việc lưu các bước nhảy trong một mảng khá tiện lợi.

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

Nếu tiếp tục mở rộng phương pháp này để gộp thêm nhiều số nguyên tố nữa, ta có thể đạt được tỷ lệ phần trăm nhỏ hơn, nhưng danh sách bước nhảy sẽ ngày càng lớn.

### Dùng danh sách số nguyên tố tiền xử lý { #precomputed-primes }

Mở rộng phân tích bánh xe mãi mãi, ta sẽ chỉ còn lại các số nguyên tố cần kiểm tra.
Một cách tốt để thực hiện điều này là tiền xử lý tất cả các số nguyên tố đến $\sqrt{n}$ bằng [sàng Eratosthenes](sieve-of-eratosthenes.md), rồi thử từng số một.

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

## Phương pháp phân tích của Fermat { #fermats-factorization-method }

Ta có thể viết một hợp số lẻ $n = p \cdot q$ dưới dạng hiệu của hai bình phương $n = a^2 - b^2$:

$$n = \left(\frac{p + q}{2}\right)^2 - \left(\frac{p - q}{2}\right)^2$$

Phương pháp phân tích của Fermat tận dụng tính chất này bằng cách đoán số chính phương thứ nhất $a^2$, rồi kiểm tra xem phần còn lại $b^2 = a^2 - n$ có phải là số chính phương hay không.
Nếu phải, thì ta đã tìm được hai ước $a - b$ và $a + b$ của $n$.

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

Phương pháp phân tích này có thể rất nhanh nếu hiệu giữa hai thừa số $p$ và $q$ nhỏ.
Thuật toán chạy trong thời gian $O(|p - q|)$.
Tuy nhiên trên thực tế, phương pháp này ít khi được dùng. Khi hai thừa số cách xa nhau, nó chạy cực kỳ chậm.

Dù vậy, vẫn có khá nhiều cách tối ưu hướng tiếp cận này.
Bằng cách xét các bình phương $a^2$ theo modulo một số nhỏ cố định, có thể thấy một số giá trị $a$ không cần phải xét vì chúng không thể tạo ra số chính phương $a^2 - n$.


## Phương pháp Pollard $p - 1$ { #pollards-p-1-method }

Rất có khả năng một số $n$ có ít nhất một ước nguyên tố $p$ sao cho $p - 1$ là số **$\mathrm{B}$-powersmooth** với $\mathrm{B}$ nhỏ. Một số nguyên $m$ được gọi là $\mathrm{B}$-powersmooth nếu mọi lũy thừa nguyên tố là ước của $m$ đều không vượt quá $\mathrm{B}$. Phát biểu chặt chẽ: cho $\mathrm{B} \geqslant 1$ và $m$ là số nguyên dương bất kỳ. Giả sử phân tích thừa số nguyên tố của $m$ là $m = \prod {q_i}^{e_i}$, trong đó mỗi $q_i$ là số nguyên tố và $e_i \geqslant 1$. Khi đó $m$ là $\mathrm{B}$-powersmooth nếu với mọi $i$, ta có ${q_i}^{e_i} \leqslant \mathrm{B}$.
Ví dụ, phân tích thừa số nguyên tố của $4817191$ là $1303 \cdot 3697$.
Và các giá trị $1303 - 1$ và $3697 - 1$ lần lượt là $31$-powersmooth và $16$-powersmooth, vì $1303 - 1 = 2 \cdot 3 \cdot 7 \cdot 31$ và $3697 - 1 = 2^4 \cdot 3 \cdot 7 \cdot 11$.
Năm 1974, John Pollard phát minh ra một phương pháp tách các thừa số $p$ sao cho $p-1$ là $\mathrm{B}$-powersmooth ra khỏi một hợp số.

Ý tưởng xuất phát từ [định lý nhỏ Fermat](phi-function.md#application).
Giả sử một phân tích của $n$ là $n = p \cdot q$.
Định lý phát biểu rằng nếu $a$ nguyên tố cùng nhau với $p$, thì mệnh đề sau đúng:

$$a^{p - 1} \equiv 1 \pmod{p}$$

Điều này cũng có nghĩa là

$${\left(a^{(p - 1)}\right)}^k \equiv a^{k \cdot (p - 1)} \equiv 1 \pmod{p}.$$

Do đó với mọi $M$ thỏa mãn $p - 1 ~|~ M$, ta biết $a^M \equiv 1$.
Điều đó nghĩa là $a^M - 1 = p \cdot r$, và nhờ vậy $p ~|~ \gcd(a^M - 1, n)$.

Vì vậy, nếu $p - 1$ đối với một ước $p$ nào đó của $n$ là ước của $M$, ta có thể tách ra được một ước bằng [thuật toán Euclid](euclid-algorithm.md).

Rõ ràng số $M$ nhỏ nhất là bội của mọi số $\mathrm{B}$-powersmooth chính là $\text{lcm}(1,~2~,3~,4~,~\dots,~B)$.
Hoặc viết theo cách khác:

$$M = \prod_{\text{nguyên tố } q \le B} q^{\lfloor \log_q B \rfloor}$$

Lưu ý rằng nếu $p-1$ là ước của $M$ với mọi ước nguyên tố $p$ của $n$, thì $\gcd(a^M - 1, n)$ sẽ chỉ bằng $n$.
Trong trường hợp này, ta không tách được thừa số nào.
Vì thế, ta sẽ thử tính $\gcd$ nhiều lần ngay trong khi xây dựng $M$.

Một số hợp số không có ước $p$ nào sao cho $p-1$ là $\mathrm{B}$-powersmooth với $\mathrm{B}$ nhỏ.
Chẳng hạn, với hợp số $100~000~000~000~000~493 = 763~013 \cdot 131~059~365~961$, các giá trị $p-1$ lần lượt là $190~753$-powersmooth và $1~092~161~383$-powersmooth.
Ta sẽ phải chọn $B \geq 190~753$ mới phân tích được số này.

Trong cài đặt dưới đây, ta bắt đầu với $\mathrm{B} = 10$ và tăng $\mathrm{B}$ sau mỗi lần lặp.

```{.cpp file=factorization_p_minus_1}
long long pollards_p_minus_1(long long n) {
    int B = 10;
    long long g = 1;
    while (B <= 1000000 && g < n) {
        long long a = 2 + rand() %  (n - 3);
        g = gcd(a, n);
        if (g > 1)
            return g;

        // tính a^M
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

Lưu ý đây là một thuật toán xác suất.
Hệ quả là có khả năng thuật toán hoàn toàn không tìm được ước nào.

Độ phức tạp là $O(B \log B \log^2 n)$ cho mỗi lần lặp.

## Thuật toán Pollard rho { #pollards-rho-algorithm }

Thuật toán Pollard Rho là một thuật toán phân tích thừa số khác nữa của John Pollard.

Giả sử phân tích thừa số nguyên tố của một số là $n = p q$.
Thuật toán xét một dãy giả ngẫu nhiên $\{x_i\} = \{x_0,~f(x_0),~f(f(x_0)),~\dots\}$, trong đó $f$ là một hàm đa thức, thường chọn $f(x) = (x^2 + c) \bmod n$ với $c = 1$.

Ở đây, ta không quan tâm trực tiếp đến dãy $\{x_i\}$.
Ta quan tâm nhiều hơn đến dãy $\{x_i \bmod p\}$.
Vì $f$ là hàm đa thức và mọi giá trị đều nằm trong nửa khoảng $[0;~p)$, dãy này cuối cùng chắc chắn sẽ đi vào một chu trình.
**Nghịch lý ngày sinh** (birthday paradox) gợi ý rằng số phần tử kỳ vọng trước khi bắt đầu lặp lại là $O(\sqrt{p})$.
Nếu $p$ nhỏ hơn $\sqrt{n}$, nhiều khả năng sự lặp lại sẽ bắt đầu trong $O(\sqrt[4]{n})$.

Dưới đây là hình minh họa của một dãy $\{x_i \bmod p\}$ như vậy với $n = 2206637$, $p = 317$, $x_0 = 2$ và $f(x) = x^2 + 1$.
Nhìn vào hình dạng của dãy, bạn có thể thấy rất rõ vì sao thuật toán được gọi là thuật toán Pollard $\rho$.

<div style="text-align: center;">
  <img src="pollard_rho.png" alt="Minh họa thuật toán Pollard rho">
</div>

Tuy nhiên, vẫn còn một câu hỏi bỏ ngỏ.
Làm sao ta khai thác được các tính chất của dãy $\{x_i \bmod p\}$ khi thậm chí còn chưa biết số $p$?

Thực ra khá đơn giản.
Tồn tại chu trình trong dãy $\{x_i \bmod p\}_{i \le j}$ khi và chỉ khi có hai chỉ số $s, t \le j$ sao cho $x_s \equiv x_t \bmod p$.
Đẳng thức này có thể viết lại thành $x_s - x_t \equiv 0 \bmod p$, tương đương với $p ~|~ \gcd(x_s - x_t, n)$.

Do đó, nếu ta tìm được hai chỉ số $s$ và $t$ với $g = \gcd(x_s - x_t, n) > 1$, thì ta đã tìm thấy một chu trình và đồng thời một ước $g$ của $n$.
Có thể xảy ra trường hợp $g = n$.
Trong trường hợp này ta chưa tìm được ước thực sự, nên ta phải lặp lại thuật toán với tham số khác (giá trị khởi đầu $x_0$ khác, hằng số $c$ khác trong đa thức $f$).

Để tìm chu trình, ta có thể dùng bất kỳ thuật toán phát hiện chu trình phổ biến nào.

### Thuật toán tìm chu trình Floyd { #floyds-cycle-finding-algorithm }

Thuật toán này tìm chu trình bằng cách dùng hai con trỏ di chuyển trên dãy với tốc độ khác nhau.
Trong mỗi lần lặp, con trỏ thứ nhất tiến lên một phần tử, trong khi con trỏ thứ hai tiến lên hai phần tử.
Với ý tưởng này, dễ thấy rằng nếu tồn tại chu trình, đến một lúc nào đó con trỏ thứ hai sẽ chạy vòng lại và gặp con trỏ thứ nhất trong chu trình.
Nếu độ dài chu trình là $\lambda$ và $\mu$ là chỉ số đầu tiên nơi chu trình bắt đầu, thì thuật toán sẽ chạy trong thời gian $O(\lambda + \mu)$.

Thuật toán này còn được biết đến với tên [thuật toán Rùa và Thỏ](../others/tortoise_and_hare.md), dựa trên câu chuyện ngụ ngôn về cuộc đua giữa rùa (con trỏ chậm) và thỏ (con trỏ nhanh).

Thực tế có thể xác định cả hai tham số $\lambda$ và $\mu$ bằng thuật toán này (cũng trong thời gian $O(\lambda + \mu)$ và bộ nhớ $O(1)$).
Khi phát hiện được chu trình, thuật toán sẽ trả về 'True'.
Nếu dãy không có chu trình, hàm sẽ lặp vô hạn.
Tuy nhiên, với thuật toán Pollard Rho, ta có thể ngăn chặn điều này.

```text
function floyd(f, x0):
    tortoise = x0
    hare = f(x0)
    while tortoise != hare:
        tortoise = f(tortoise)
        hare = f(f(hare))
    return true
```

### Cài đặt { #implementation }

Trước hết, dưới đây là cài đặt sử dụng **thuật toán tìm chu trình Floyd**.
Thuật toán nhìn chung chạy trong thời gian $O(\sqrt[4]{n} \log(n))$.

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

Bảng sau cho thấy các giá trị của $x$ và $y$ trong quá trình chạy thuật toán với $n = 2206637$, $x_0 = 2$ và $c = 1$.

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

Cài đặt này dùng hàm `mult`, nhân hai số nguyên $\le 10^{18}$ không bị tràn số nhờ kiểu số nguyên 128 bit `__int128` của GCC.
Nếu không có GCC, bạn có thể dùng ý tưởng tương tự [lũy thừa nhị phân](binary-exp.md).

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

Ngoài ra bạn cũng có thể cài đặt [phép nhân Montgomery](montgomery_multiplication.md).

Như đã nói trước đó, nếu $n$ là hợp số và thuật toán trả về ước là $n$, bạn phải lặp lại quy trình với các tham số $x_0$ và $c$ khác.
Chẳng hạn, lựa chọn $x_0 = c = 1$ sẽ không phân tích được $25 = 5 \cdot 5$.
Thuật toán sẽ trả về $25$.
Tuy nhiên, lựa chọn $x_0 = 1$, $c = 2$ sẽ phân tích được nó.

### Thuật toán Brent { #brents-algorithm }

Brent cài đặt một phương pháp tương tự Floyd, cũng dùng hai con trỏ.
Điểm khác biệt là thay vì cho hai con trỏ tiến lên một và hai bước tương ứng, chúng được tiến lên theo các lũy thừa của hai.
Ngay khi $2^i$ lớn hơn $\lambda$ và $\mu$, ta sẽ tìm thấy chu trình.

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

Thuật toán Brent cũng chạy trong thời gian tuyến tính, nhưng nhìn chung nhanh hơn Floyd vì nó gọi hàm $f$ ít lần hơn.

### Cài đặt { #implementation_1 }

Cài đặt trực tiếp của thuật toán Brent có thể được tăng tốc bằng cách bỏ qua các hiệu $x_l - x_k$ nếu $k < \frac{3 \cdot l}{2}$.
Thêm vào đó, thay vì tính $\gcd$ ở mỗi bước, ta nhân dồn các hiệu và chỉ thực sự kiểm tra $\gcd$ sau mỗi một số bước, rồi quay lui nếu đi lố.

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

Sự kết hợp giữa chia thử cho các số nguyên tố nhỏ cùng với phiên bản Brent của thuật toán Pollard rho tạo thành một thuật toán phân tích thừa số rất mạnh.

## Bài tập luyện tập { #practice-problems }

- [SPOJ - FACT0](https://www.spoj.com/problems/FACT0/)
- [SPOJ - FACT1](https://www.spoj.com/problems/FACT1/)
- [SPOJ - FACT2](https://www.spoj.com/problems/FACT2/)
- [GCPC 15 - Divisions](https://codeforces.com/gym/100753)
