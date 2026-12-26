---
tags:
  - Original
---

# Kiểm tra tính nguyên tố (Primality tests) {: #primality-tests}

Bài viết trình bày các phương pháp xác định một số nguyên có phải là số nguyên tố hay không. Các phương pháp được chia thành kiểm tra chính xác bằng phép chia và các kiểm tra xác suất như Fermat, Miller–Rabin.

## Phép chia thử (Trial division) {: #trial-division}

Theo định nghĩa, số nguyên tố chỉ có hai ước dương là $1$ và chính nó. Nếu $n$ là hợp số, tồn tại một ước không tầm thường $d$; khi đó $n/d$ cũng là ước của $n$. Ít nhất một trong hai ước này không lớn hơn $\sqrt n$. Vì vậy, chỉ cần kiểm tra các số nguyên từ $2$ đến $\sqrt n$.

```cpp
bool isPrime(int x) {
    for (int d = 2; d * d <= x; d++) {
        if (x % d == 0)
            return false;
    }
    return x >= 2;
}
```

Đây là cách kiểm tra đơn giản nhất. Có thể tối ưu bằng cách chỉ xét các số lẻ sau khi kiểm tra riêng số 2. Các tối ưu hóa tương tự được trình bày trong bài [Phân tích thừa số nguyên](factorization.md).

## Kiểm tra Fermat (Fermat primality test) {: #fermat-primality-test}

Đây là một phép kiểm tra xác suất dựa trên định lý Fermat nhỏ. Với số nguyên tố $p$ và số nguyên $a$ nguyên tố cùng nhau với $p$, ta có:

$$a^{p-1} \equiv 1 \pmod p$$

Nếu đẳng thức không đúng, $p$ chắc chắn là hợp số; khi đó $a$ được gọi là **nhân chứng Fermat** (*Fermat witness*). Tuy nhiên, chiều ngược lại không luôn đúng: một số hợp số vẫn có thể thỏa mãn đẳng thức với một số cơ số $a$. Khi đó, $a$ được gọi là **Fermat liar** và ta chỉ kết luận rằng số đang xét *có khả năng là số nguyên tố*.

Ta có thể lặp phép thử với nhiều cơ số được chọn ngẫu nhiên. Nếu không tìm được nhân chứng, xác suất số đó là nguyên tố sẽ tăng lên, nhưng kiểm tra Fermat vẫn có điểm yếu đáng kể: các **số Carmichael** thỏa mãn $a^{n-1}\equiv 1\pmod n$ với mọi $a$ nguyên tố cùng nhau với $n$. Ví dụ $561=3\cdot11\cdot17$. Do đó, kiểm tra Fermat có thể nhầm một số hợp số đặc biệt thành số nguyên tố.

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

Hàm `binpower` có thể được cài đặt bằng [lũy thừa nhị phân](binary-exp.md) để tính lũy thừa modulo hiệu quả.

## Kiểm tra Miller–Rabin (Miller-Rabin primality test) {: #miller-rabin-primality-test}

Miller–Rabin cải thiện ý tưởng của kiểm tra Fermat. Với số lẻ $n$, ta viết:

$$n-1=2^s\cdot d,\qquad d\text{ là số lẻ}.$$

Từ định lý Fermat nhỏ, ta phân tích:

$$\begin{array}{rl}
a^{n-1} \equiv 1 \pmod n &\Longleftrightarrow a^{2^s d}-1 \equiv 0 \pmod n \\
&\Longleftrightarrow (a^{2^{s-1}d}+1)(a^{2^{s-1}d}-1) \equiv 0 \pmod n \\
&\Longleftrightarrow (a^{2^{s-1}d}+1)(a^{2^{s-2}d}+1)(a^{2^{s-2}d}-1) \equiv 0 \pmod n \\
&\quad\vdots \\
&\Longleftrightarrow (a^{2^{s-1}d}+1)(a^{2^{s-2}d}+1)\cdots(a^d+1)(a^d-1) \equiv 0 \pmod n.
\end{array}$$

Với số nguyên tố $n$, một trong các thừa số ở trên phải đồng dư 0 modulo $n$. Vì vậy, với mỗi cơ số $2\le a\le n-2$, ta kiểm tra xem có xảy ra một trong hai trường hợp sau hay không:

$$a^d\equiv 1\pmod n$$

hoặc

$$a^{2^r d}\equiv -1\pmod n$$

với một $r$ thỏa $0\le r\le s-1$.

Nếu không trường hợp nào đúng, $a$ là một **nhân chứng** chứng minh $n$ là hợp số. Nếu có ít nhất một trường hợp đúng, $n$ chỉ được xem là **số nguyên tố có khả năng** (*strong probable prime*) đối với cơ số $a$; một hợp số đôi khi vẫn vượt qua phép thử. Tuy nhiên, với một hợp số, nhiều nhất một phần tư số cơ sở có thể là *strong liar*. Do đó, mỗi lần thử độc lập với cơ số ngẫu nhiên giúp giảm mạnh xác suất kết luận nhầm.

Dưới đây là cài đặt cho số nguyên không dấu 64 bit. Phép nhân dùng `__uint128_t` để tránh tràn khi tính modulo:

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

bool MillerRabin(u64 n, int iter=5) { // returns true if n is probably prime, else returns false.
    if (n < 4)
        return n == 2 || n == 3;

    int s = 0;
    u64 d = n - 1;
    while ((d & 1) == 0) {
        d >>= 1;
        s++;
    }

    for (int i = 0; i < iter; i++) {
        int a = 2 + rand() % (n - 3);
        if (check_composite(n, a, d, s))
            return false;
    }
    return true;
}
```

Trong thực tế, nên thử chia trước cho một số nguyên tố nhỏ để loại nhanh nhiều hợp số. Phần lớn hợp số có ít nhất một ước nguyên tố nhỏ.

### Phiên bản đơn định (Deterministic version) {: #deterministic-version}

Miller–Rabin có thể trở thành phép kiểm tra đơn định khi dùng một tập cơ số được chứng minh là đủ cho miền đầu vào giới hạn. Với số nguyên 32 bit, bốn cơ số nguyên tố đầu tiên $2,3,5,7$ là đủ. Với số nguyên 64 bit, có thể dùng 12 cơ số nguyên tố đầu tiên: $2,3,5,7,11,13,17,19,23,29,31,37$.

```cpp
bool MillerRabin(u64 n) { // returns true if n is prime, else returns false.
    if (n < 2)
        return false;

    int r = 0;
    u64 d = n - 1;
    while ((d & 1) == 0) {
        d >>= 1;
        r++;
    }

    for (int a : {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37}) {
        if (n == a)
            return true;
        if (check_composite(n, a, d, r))
            return false;
    }
    return true;
}
```

Một tập 7 cơ số khác cũng đủ cho số nguyên 64 bit: $2,325,9375,28178,450775,9780504,1795265022$. Vì một số cơ số không phải số nguyên tố, cần xử lý thêm các ước nguyên tố của chúng: $2,3,5,13,19,73,193,407521,299210837$.

## Bài tập luyện tập {: #practice-problems}

- [SPOJ - Prime or Not](https://www.spoj.com/problems/PON/)
- [Project Euler - Investigating a Prime Pattern](https://projecteuler.net/problem=146)
