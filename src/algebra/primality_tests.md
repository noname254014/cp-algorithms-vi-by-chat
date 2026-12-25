---
tags:
    - Original
---

# Kiểm tra số nguyên tố { #primality-tests }

Bài viết này mô tả một số thuật toán dùng để xác định một số có phải là số nguyên tố hay không.

## Chia thử { #trial-division }

Theo định nghĩa, một số nguyên tố không có ước nào khác ngoài $1$ và chính nó.
Một hợp số có ít nhất một ước khác, tạm gọi là $d$.
Tự nhiên, $\frac{n}{d}$ cũng là một ước của $n$.
Dễ thấy rằng hoặc $d \le \sqrt{n}$, hoặc $\frac{n}{d} \le \sqrt{n}$, do đó ít nhất một trong hai ước $d$ và $\frac{n}{d}$ thỏa mãn $\le \sqrt{n}$.
Ta có thể dùng nhận xét này để kiểm tra tính nguyên tố.

Ta thử tìm một ước không tầm thường bằng cách kiểm tra xem có số nào trong đoạn từ $2$ đến $\sqrt{n}$ là ước của $n$ hay không.
Nếu tồn tại ước như vậy thì $n$ chắc chắn không phải số nguyên tố; ngược lại thì $n$ là số nguyên tố.

```cpp
bool isPrime(int x) {
    for (int d = 2; d * d <= x; d++) {
        if (x % d == 0)
            return false;
    }
    return x >= 2;
}
```

Đây là dạng đơn giản nhất của kiểm tra số nguyên tố.
Bạn có thể tối ưu hàm này khá nhiều, chẳng hạn chỉ kiểm tra các số lẻ trong vòng lặp, vì số nguyên tố chẵn duy nhất là 2.
Nhiều tối ưu như thế được mô tả trong bài viết về [phân tích số nguyên ra thừa số](factorization.md).

## Kiểm tra tính nguyên tố Fermat { #fermat-primality-test }

Đây là một phép kiểm tra xác suất (probabilistic test).

Định lý nhỏ Fermat (xem thêm [hàm phi Euler](phi-function.md)) phát biểu rằng với số nguyên tố $p$ và số nguyên $a$ nguyên tố cùng nhau với $p$, đẳng thức sau luôn đúng:

$$a^{p-1} \equiv 1 \bmod p$$

Nói chung, định lý này không đúng với hợp số.

Ta có thể dùng điều này để xây dựng một phép kiểm tra tính nguyên tố.
Ta chọn một số nguyên $2 \le a \le p - 2$, và kiểm tra xem đẳng thức trên có thỏa mãn hay không.
Nếu không thỏa mãn, tức là $a^{p-1} \not\equiv 1 \bmod p$, ta biết $p$ không thể là số nguyên tố.
Trong trường hợp này, ta gọi cơ số $a$ là một *nhân chứng Fermat* (Fermat witness) cho tính hợp số của $p$.

Tuy nhiên, đẳng thức vẫn có thể thỏa mãn đối với một hợp số.
Vì vậy nếu đẳng thức đúng, ta vẫn chưa có bằng chứng cho tính nguyên tố.
Ta chỉ có thể nói rằng $p$ *có thể là số nguyên tố* (probably prime).
Nếu thực chất số đó là hợp số, ta gọi cơ số $a$ là một *kẻ nói dối Fermat* (Fermat liar).

Bằng cách chạy phép kiểm tra với mọi cơ số $a$ có thể, ta thực sự có thể chứng minh được một số là nguyên tố.
Tuy nhiên trong thực tế người ta không làm thế, vì việc này tốn nhiều công sức hơn cả *chia thử*.
Thay vào đó, phép kiểm tra được lặp lại nhiều lần với các lựa chọn ngẫu nhiên của $a$.
Nếu không tìm thấy nhân chứng nào cho tính hợp số, rất có khả năng số đó thực sự là số nguyên tố.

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

Ta sử dụng [lũy thừa nhị phân](binary-exp.md) để tính nhanh lũy thừa $a^{p-1}$.

Dù vậy, có một tin không vui:
tồn tại một số hợp số mà $a^{n-1} \equiv 1 \bmod n$ đúng với mọi $a$ nguyên tố cùng nhau với $n$, chẳng hạn số $561 = 3 \cdot 11 \cdot 17$.
Những số như vậy được gọi là *số Carmichael* (Carmichael numbers).
Phép kiểm tra tính nguyên tố Fermat chỉ có thể phát hiện ra chúng nếu ta cực kỳ may mắn chọn trúng cơ số $a$ sao cho $\gcd(a, n) \ne 1$.

Phép kiểm tra Fermat vẫn được dùng trong thực tế vì nó rất nhanh và số Carmichael rất hiếm.
Ví dụ, chỉ có 646 số như vậy nhỏ hơn $10^9$.

## Kiểm tra tính nguyên tố Miller-Rabin { #miller-rabin-primality-test }

Phép kiểm tra Miller-Rabin mở rộng ý tưởng từ phép kiểm tra Fermat.

Với một số lẻ $n$, $n-1$ là số chẵn và ta có thể tách toàn bộ lũy thừa của 2 ra ngoài.
Ta có thể viết:

$$n - 1 = 2^s \cdot d,~\text{với}~d~\text{lẻ}.$$

Điều này cho phép ta phân tích phương trình của định lý nhỏ Fermat thành nhân tử:

$$\begin{array}{rl}
a^{n-1} \equiv 1 \bmod n &\Longleftrightarrow a^{2^s d} - 1 \equiv 0 \bmod n \\\\
&\Longleftrightarrow (a^{2^{s-1} d} + 1) (a^{2^{s-1} d} - 1) \equiv 0 \bmod n \\\\
&\Longleftrightarrow (a^{2^{s-1} d} + 1) (a^{2^{s-2} d} + 1) (a^{2^{s-2} d} - 1) \equiv 0 \bmod n \\\\
&\quad\vdots \\\\
&\Longleftrightarrow (a^{2^{s-1} d} + 1) (a^{2^{s-2} d} + 1) \cdots (a^{d} + 1) (a^{d} - 1) \equiv 0 \bmod n \\\\
\end{array}$$

Nếu $n$ là số nguyên tố, thì $n$ bắt buộc phải là ước của một trong các thừa số này.
Và trong phép kiểm tra Miller-Rabin, ta kiểm tra chính xác phát biểu đó, vốn là phiên bản chặt hơn so với phát biểu của phép kiểm tra Fermat.
Với một cơ số $2 \le a \le n-2$, ta kiểm tra xem hoặc

$$a^d \equiv 1 \bmod n$$

đúng, hoặc

$$a^{2^r d} \equiv -1 \bmod n$$

đúng với một giá trị $0 \le r \le s - 1$ nào đó.

Nếu ta tìm được cơ số $a$ không thỏa mãn bất kỳ đẳng thức nào ở trên, thì ta đã tìm thấy một *nhân chứng* (witness) cho tính hợp số của $n$.
Trong trường hợp này, ta đã chứng minh được $n$ không phải là số nguyên tố.

Tương tự phép kiểm tra Fermat, hệ các điều kiện trên vẫn có thể thỏa mãn đối với một hợp số.
Trong trường hợp đó, cơ số $a$ được gọi là một *kẻ nói dối mạnh* (strong liar).
Nếu cơ số $a$ thỏa mãn (một trong) các đẳng thức trên, $n$ chỉ là *số có thể nguyên tố mạnh* (strong probable prime).
Tuy nhiên, không tồn tại những số giống số Carmichael, nơi mọi cơ số không tầm thường đều nói dối.
Trên thực tế, có thể chứng minh rằng tối đa $\frac{1}{4}$ số cơ số có thể là kẻ nói dối mạnh.
Nếu $n$ là hợp số, ta có xác suất $\ge 75\%$ một cơ số ngẫu nhiên sẽ chỉ ra rằng nó là hợp số, vì vậy lặp lại phép kiểm tra với các cơ số ngẫu nhiên sẽ làm xác suất sai nhỏ bao nhiêu tùy ý.

Trên một miền giá trị bị chặn, ta có thể bỏ hẳn tính ngẫu nhiên: một tập nhỏ các cơ số cố định, tìm được bằng tìm kiếm vét cạn, sẽ quyết định dứt điểm mọi số trong miền đó.
Miller đã chỉ ra rằng kiểm tra mọi cơ số $\le O((\ln n)^2)$ khiến phép kiểm tra trở nên tất định, và Bach đã đưa ra cận cụ thể $a \le 2\ln(n)^2$.
Đó vẫn là khá nhiều cơ số, nên người ta đã bỏ nhiều công sức tính toán để tìm các tập nhỏ hơn.
Đối với số nguyên 64 bit, chỉ cần bảy cơ số là đủ: 2, 325, 9375, 28178, 450775, 9780504 và 1795265022.

<!-- vi:them -->
> **Ghi chú của người dịch:** Định lý của Miller và cận cụ thể $a \le 2(\ln n)^2$ của Bach phụ thuộc vào giả thuyết Riemann mở rộng (Generalized Riemann Hypothesis — GRH). Đối với tập cơ số cố định trong một miền bị chặn (như 7 cơ số cho số nguyên 64 bit bên dưới), tính tất định đã được kiểm chứng trực tiếp không phụ thuộc GRH.
<!-- /vi:them -->

Dưới đây là cài đặt cho số nguyên 64 bit.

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
    if (a == 0) // cơ số chia hết cho n, nên cơ số này không nói lên điều gì về n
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

bool MillerRabin(u64 n) { // trả về true nếu n là số nguyên tố, ngược lại false.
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

Ngoài $2$, không có cơ số nào trong bảy cơ số trên là số nguyên tố, vì vậy một cơ số có thể là bội của chính $n$ mà ta đang kiểm tra, chẳng hạn $5$ là ước của $9375$ và $13$ là ước của $325$.
Một cơ số như vậy rút gọn về $0$ và không nói lên điều gì về $n$, nên `check_composite` bỏ qua nó và để các cơ số còn lại quyết định.

Điều kiện này hẹp hơn việc bỏ qua mọi số dư bằng không, và đó là chủ đích.
Nếu $n$ không là ước của $a$ nhưng lại là ước của $a^d$, thì $n$ không thể là số nguyên tố, vì một số nguyên tố là ước của $a^d$ bắt buộc phải là ước của $a$.
Trong trường hợp đó, số không là một bằng chứng của tính hợp số chứ không phải sự thiếu thông tin, và hàm sẽ báo đúng như vậy.
Chỉ có nhánh đầu tiên bỏ qua thông tin, và đó cũng là lý do chính hàm `check_composite` này vẫn đúng nếu bạn truyền vào các cơ số ngẫu nhiên thay vì tập cố định ở trên.

Dùng 12 số nguyên tố đầu tiên làm cơ số — 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31 và 37 — cũng đúng cho số nguyên 64 bit, với cái giá là thêm năm vòng kiểm tra.
Với số nguyên 32 bit, chỉ cần bốn cơ số nguyên tố đầu tiên là 2, 3, 5 và 7 là đủ; hợp số nhỏ nhất vượt qua chúng là $3\,215\,031\,751 = 151 \cdot 751 \cdot 28351$.

Số vòng kiểm tra có thể giảm thêm nữa bằng cách chọn các cơ số từ một bảng nhỏ đánh chỉ số bằng một giá trị băm của $n$, giúp đưa mọi số 64 bit xuống chỉ còn ba phép kiểm tra.
Xem [`cp-algo/number_theory/primality.hpp`](https://lib.cp-algorithms.com/cp-algo/number_theory/primality.hpp.html), tệp này mặc định dùng bảy cơ số ở trên và chuyển sang các bảng băm khi có sẵn, đồng thời dùng bộ cơ số cổ điển 2, 7 và 61 cho các số nhỏ hơn $2^{32}$.
Chính các bảng đó do [Bradley Berg](https://www.techneon.com/) xây dựng, mở rộng từ phép kiểm tra 32 bit trước đó của Steve Worley.

## Bài tập luyện tập { #practice-problems }

- [SPOJ - Prime or Not](https://www.spoj.com/problems/PON/)
- [Project euler - Investigating a Prime Pattern](https://projecteuler.net/problem=146)
