---
tags:
    - Original
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/primality_tests.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Kiểm tra tính nguyên tố

Bài viết này trình bày một số thuật toán để xác định một số có phải là số nguyên tố hay không.

## Chia thử

Theo định nghĩa, số nguyên tố không có ước nào ngoài $1$ và chính nó. Số hợp số có ít nhất một ước khác, gọi ước đó là $d$. Khi đó, $\frac{n}{d}$ cũng là ước của $n$. Dễ thấy hoặc $d \le \sqrt{n}$, hoặc $\frac{n}{d} \le \sqrt{n}$; vì vậy, trong hai ước $d$ và $\frac{n}{d}$, luôn có ít nhất một ước không vượt quá $\sqrt{n}$. Ta có thể dựa vào tính chất này để kiểm tra tính nguyên tố.

Ta tìm một ước không tầm thường bằng cách kiểm tra xem có số nào từ $2$ đến $\sqrt{n}$ chia hết $n$ hay không. Nếu có, chắc chắn $n$ không phải số nguyên tố; nếu không, thì $n$ là số nguyên tố.

```cpp
bool isPrime(int x) {
    for (int d = 2; d * d <= x; d++) {
        if (x % d == 0)
            return false;
    }
    return x >= 2;
}
```

Đây là cách kiểm tra số nguyên tố đơn giản nhất. Có thể tối ưu hàm này khá nhiều, chẳng hạn chỉ kiểm tra các số lẻ trong vòng lặp vì số nguyên tố chẵn duy nhất là $2$. Nhiều phép tối ưu tương tự được mô tả trong bài về [phân tích thừa số nguyên](factorization.md).

## Kiểm tra tính nguyên tố Fermat

Đây là phép kiểm tra xác suất.

[Định lý nhỏ Fermat](http://en.wikipedia.org/wiki/Fermat%27s_little_theorem) (xem thêm [hàm phi Euler](phi-function.md)) phát biểu rằng với số nguyên tố $p$ và số nguyên $a$ nguyên tố cùng nhau với $p$, đẳng thức sau luôn đúng:

$$a^{p-1} \equiv 1 \bmod p$$

Nói chung, định lý này không đúng với số hợp số.

Ta có thể dùng tính chất đó để xây dựng phép kiểm tra tính nguyên tố. Chọn số nguyên $2 \le a \le p - 2$, rồi kiểm tra đẳng thức có đúng hay không. Nếu không, tức $a^{p-1} \not\equiv 1 \bmod p$, ta biết $p$ không thể là số nguyên tố. Khi đó, ta gọi cơ số $a$ là *chứng cứ Fermat* cho tính hợp số của $p$.

Tuy nhiên, đẳng thức vẫn có thể đúng với số hợp số. Vì vậy, nếu đẳng thức đúng, ta chưa chứng minh được số đó là nguyên tố; ta chỉ có thể nói $p$ *có lẽ là số nguyên tố*. Nếu số đó hóa ra là hợp số, ta gọi cơ số $a$ là *kẻ nói dối Fermat*.

Nếu chạy phép kiểm tra với mọi cơ số $a$, ta thực sự có thể chứng minh một số là nguyên tố. Nhưng trong thực tế, cách này không được dùng vì tốn công hơn nhiều so với [chia thử](#chia-thu). Thay vào đó, ta lặp lại phép kiểm tra nhiều lần với các giá trị $a$ được chọn ngẫu nhiên. Nếu không tìm thấy chứng cứ cho tính hợp số, nhiều khả năng số đó là số nguyên tố.

```cpp
bool probablyPrimeFermat(int n, int iter=5) {
    if (n < 4)
        return n == 2 || n == 3;

    for (int i = 0; i < iter; i++) {
        int a = 2 + rand() % (n - 3);
        if (binpower(a, n - 1, n) != 1)
            return false;
    }
    return true;
}
```

Ta dùng [lũy thừa nhị phân](binary-exp.md) để tính hiệu quả lũy thừa $a^{p-1}$.

Tuy nhiên, có một điểm bất lợi: tồn tại một số hợp số mà $a^{n-1} \equiv 1 \bmod n$ đúng với mọi $a$ nguyên tố cùng nhau với $n$. Một ví dụ là $561 = 3 \cdot 11 \cdot 17$. Những số như vậy được gọi là **số Carmichael**. Phép kiểm tra Fermat chỉ nhận ra chúng nếu ta rất may mắn chọn được cơ số $a$ sao cho $\gcd(a, n) \ne 1$.

Phép kiểm tra Fermat vẫn được dùng trong thực tế vì chạy rất nhanh và số Carmichael rất hiếm. Chẳng hạn, chỉ có 646 số như vậy nhỏ hơn $10^9$.

## Kiểm tra tính nguyên tố Miller–Rabin

Phép kiểm tra Miller–Rabin phát triển các ý tưởng từ phép kiểm tra Fermat.

Với số lẻ $n$, $n-1$ là số chẵn nên ta có thể tách tất cả các lũy thừa của $2$ ra khỏi nó. Viết:

$$n - 1 = 2^s \cdot d,~\text{with}~d~\text{odd}.$$

Ta có thể phân tích đẳng thức trong định lý nhỏ Fermat như sau:

$$\begin{array}{rl}
a^{n-1} \equiv 1 \bmod n &\Longleftrightarrow a^{2^s d} - 1 \equiv 0 \bmod n \\\\
&\Longleftrightarrow (a^{2^{s-1} d} + 1) (a^{2^{s-1} d} - 1) \equiv 0 \bmod n \\\\
&\Longleftrightarrow (a^{2^{s-1} d} + 1) (a^{2^{s-2} d} + 1) (a^{2^{s-2} d} - 1) \equiv 0 \bmod n \\\\
&\quad\vdots \\\\
&\Longleftrightarrow (a^{2^{s-1} d} + 1) (a^{2^{s-2} d} + 1) \cdots (a^{d} + 1) (a^{d} - 1) \equiv 0 \bmod n \\\\
\end{array}$$

Nếu $n$ là số nguyên tố, thì $n$ phải chia hết một trong các thừa số này. Phép kiểm tra Miller–Rabin kiểm tra chính điều đó, với điều kiện chặt hơn so với phép kiểm tra Fermat. Với cơ số $2 \le a \le n-2$, ta kiểm tra xem có đúng một trong các điều kiện sau hay không:

$$a^d \equiv 1 \bmod n$$

hoặc

$$a^{2^r d} \equiv -1 \bmod n$$

với một giá trị $0 \le r \le s - 1$ nào đó.

Nếu tìm được cơ số $a$ không thỏa mãn bất kỳ đẳng thức nào ở trên, ta đã tìm được một *chứng cứ* cho tính hợp số của $n$. Khi đó, ta chứng minh được $n$ không phải số nguyên tố.

Tương tự phép kiểm tra Fermat, hệ đẳng thức trên cũng có thể đúng với một số hợp số. Khi đó, cơ số $a$ được gọi là *kẻ nói dối mạnh*. Nếu cơ số $a$ thỏa một trong các đẳng thức, thì $n$ chỉ là *số nguyên tố mạnh có khả năng*. Tuy nhiên, không có số nào giống số Carmichael, tức là không tồn tại số hợp số mà mọi cơ số không tầm thường đều là kẻ nói dối. Thực tế, có thể chứng minh rằng nhiều nhất $\frac{1}{4}$ số cơ sở là kẻ nói dối mạnh. Vì vậy, nếu $n$ là hợp số, xác suất một cơ số ngẫu nhiên cho biết $n$ là hợp số ít nhất là $75\%$; lặp lại phép kiểm tra với các cơ số ngẫu nhiên sẽ làm xác suất sai nhỏ tùy ý.

Trong một khoảng hữu hạn, ta có thể loại bỏ tính ngẫu nhiên: một tập nhỏ các cơ số cố định, tìm được bằng vét cạn, sẽ xác định dứt khoát mọi số trong khoảng đó. Miller chứng minh rằng kiểm tra mọi cơ số $a \le O((\ln n)^2)$ làm phép thử trở thành xác định; Bach đưa ra cận cụ thể $a \le 2\ln(n)^2$. Đó vẫn là nhiều cơ số, nên đã có nhiều tính toán nhằm tìm các tập nhỏ hơn. Với số nguyên 64 bit, bảy cơ số sau là đủ: 2, 325, 9375, 28178, 450775, 9780504 và 1795265022.

Dưới đây là cách cài đặt cho số nguyên 64 bit:

```cpp
using u64 = uint64_t;
using u128 = __uint128_t;

u64 binpower(u64 base, u64 e, u64 mod) {
    u64 result = 1;
    base %= mod;
    while (e) {
        if (e & 1)
            result = (u128)result * base % mod;
        base = (u128)base * base % mod;
        e >>= 1;
    }
    return result;
}

bool check_composite(u64 n, u64 a, u64 d, int s) {
    a %= n;
    if (a == 0) // n divides the base, so this base can say nothing about n
        return false;
    u64 x = binpower(a, d, n);
    if (x == 1 || x == n - 1)
        return false;
    for (int r = 1; r < s; r++) {
        x = (u128)x * x % n;
        if (x == n - 1)
            return false;
    }
    return true;
};

bool MillerRabin(u64 n) { // returns true if n is prime, else returns false.
    if (n < 2)
        return false;

    int s = 0;
    u64 d = n - 1;
    while ((d & 1) == 0) {
        d >>= 1;
        s++;
    }

    for (u64 a : {2, 325, 9375, 28178, 450775, 9780504, 1795265022})
        if (check_composite(n, a, d, s))
            return false;
    return true;
}
```

Ngoại trừ $2$, cả bảy cơ số đều không phải số nguyên tố. Vì vậy, một cơ số có thể là bội của chính số $n$ đang kiểm tra; chẳng hạn, $5$ chia hết $9375$ và $13$ chia hết $325$. Khi đó, cơ số sẽ đồng dư với $0$ và không cung cấp thông tin về $n$, nên `check_composite` bỏ qua nó và để các cơ số còn lại quyết định.

Chủ ý là chỉ bỏ qua trường hợp hẹp này, chứ không bỏ qua mọi số dư bằng $0$. Nếu $n$ không chia hết $a$ nhưng lại chia hết $a^d$, thì $n$ không thể là số nguyên tố, vì số nguyên tố chia hết $a^d$ phải chia hết $a$. Trong trường hợp đó, số dư $0$ là chứng minh tính hợp số chứ không phải thiếu thông tin, và hàm sẽ báo kết quả tương ứng. Chỉ nhánh đầu tiên loại bỏ thông tin; vì vậy, `check_composite` vẫn đúng nếu dùng các cơ số ngẫu nhiên thay vì tập cơ số cố định này.

Dùng 12 số nguyên tố đầu tiên làm cơ số — 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31 và 37 — cũng đủ cho số nguyên 64 bit, nhưng cần thêm năm vòng kiểm tra. Với số nguyên 32 bit, bốn cơ số nguyên tố đầu tiên 2, 3, 5 và 7 là đủ; số hợp số nhỏ nhất vượt qua được các phép kiểm tra này là $3\,215\,031\,751 = 151 \cdot 751 \cdot 28351$.

Có thể giảm thêm số vòng kiểm tra bằng cách chọn cơ số từ một bảng nhỏ được đánh chỉ số theo giá trị băm của $n$; nhờ đó, mọi số 64 bit chỉ cần ba phép thử. Xem [`cp-algo/number_theory/primality.hpp`](https://lib.cp-algorithms.com/cp-algo/number_theory/primality.hpp.html): thư viện mặc định dùng bảy cơ số nêu trên và chuyển sang các bảng băm khi có sẵn; với số nhỏ hơn $2^{32}$, phương án dự phòng dùng các cơ số cổ điển 2, 7 và 61. Các bảng này do [Bradley Berg](https://www.techneon.com/) xây dựng, phát triển từ phép thử 32 bit trước đó của Steve Worley.

## Bài tập thực hành

- [SPOJ - Prime or Not](https://www.spoj.com/problems/PON/)
- [Project euler - Investigating a Prime Pattern](https://projecteuler.net/problem=146)
