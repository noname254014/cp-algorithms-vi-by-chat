---
tags:
  - Original
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/montgomery_multiplication.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Phép nhân Montgomery

Nhiều thuật toán trong lý thuyết số, chẳng hạn [kiểm tra tính nguyên tố](primality_tests.md) hay [phân tích thừa số nguyên](factorization.md), và trong mật mã học như RSA, cần thực hiện nhiều phép toán modulo một số lớn. Phép nhân $x y \bmod{n}$ khá chậm nếu dùng các thuật toán thông thường, vì cần phép chia để biết phải trừ $n$ khỏi tích bao nhiêu lần. Phép chia lại là một thao tác rất tốn kém, đặc biệt với các số lớn.

**Phép nhân Montgomery** (hay phép nhân modulo Montgomery) là phương pháp giúp tính các tích như vậy nhanh hơn. Thay vì chia tích rồi trừ $n$ nhiều lần, phương pháp này cộng các bội của $n$ để khử các bit thấp, sau đó loại bỏ các bit thấp đó.

## Biểu diễn Montgomery

Phép nhân Montgomery không thể dùng trực tiếp trong mọi biểu diễn số. Thuật toán chỉ hoạt động trong **không gian Montgomery**; trước khi bắt đầu nhân, ta cần chuyển các số sang không gian này.

Ta cần một số nguyên dương $r \ge n$ nguyên tố cùng nhau với $n$, tức là $\gcd(n, r) = 1$. Trong thực tế, ta luôn chọn $r=2^m$ với một số nguyên dương $m$, vì khi đó phép nhân, phép chia và phép modulo $r$ có thể được cài đặt hiệu quả bằng các phép dịch và thao tác bit khác. Trong hầu hết ứng dụng, $n$ là số lẻ vì một số chẵn không khó phân tích thành thừa số. Do đó, mọi lũy thừa của $2$ đều nguyên tố cùng nhau với $n$.

Đại diện $\bar{x}$ của số $x$ trong không gian Montgomery được định nghĩa là:

$$\bar{x} := x \cdot r \bmod n$$

Lưu ý, phép biến đổi này bản thân cũng là phép nhân mà ta muốn tối ưu, nên vẫn tốn kém. Tuy nhiên, ta chỉ cần chuyển mỗi số vào không gian một lần. Khi đã ở trong không gian Montgomery, ta có thể thực hiện hiệu quả tùy ý nhiều phép toán rồi chuyển kết quả cuối cùng trở lại. Vì vậy, cách này phù hợp khi cần thực hiện nhiều phép toán modulo $n$.

Trong không gian Montgomery, hầu hết phép toán vẫn được thực hiện như bình thường. Ta có thể cộng hai phần tử ($x \cdot r + y \cdot r \equiv (x + y) \cdot r \bmod n$), trừ, so sánh bằng nhau, thậm chí tính ước chung lớn nhất của một số với $n$ (vì $\gcd(n, r) = 1$), tất cả bằng các thuật toán thông thường.

Tuy nhiên, phép nhân thì không như vậy.

Ta muốn kết quả là:

$$\bar{x} * \bar{y} = \overline{x \cdot y} = (x \cdot y) \cdot r \bmod n.$$

Nhưng phép nhân thông thường sẽ cho:

$$\bar{x} \cdot \bar{y} = (x \cdot y) \cdot r \cdot r \bmod n.$$

Do đó, phép nhân trong không gian Montgomery được định nghĩa là:

$$\bar{x} * \bar{y} := \bar{x} \cdot \bar{y} \cdot r^{-1} \bmod n.$$

## Phép giảm Montgomery

Để nhân hai số trong không gian Montgomery, ta cần tính hiệu quả $x \cdot r^{-1} \bmod n$. Thao tác này gọi là **phép giảm Montgomery**, còn được biết đến với tên thuật toán **REDC**.

Vì $\gcd(n, r) = 1$, tồn tại hai số $r^{-1}$ và $n^{\prime}$ thỏa $0 < r^{-1}, n^{\prime} < n$ và:

$$r \cdot r^{-1} + n \cdot n^{\prime} = 1.$$

Có thể tính cả $r^{-1}$ và $n^{\prime}$ bằng [thuật toán Euclid mở rộng](extended-euclid-algorithm.md).

Dùng đẳng thức trên, ta viết $x \cdot r^{-1}$ thành:

$$\begin{aligned}
x \cdot r^{-1} &= x \cdot r \cdot r^{-1} / r = x \cdot (-n \cdot n^{\prime} + 1) / r \\
&= (-x \cdot n \cdot n^{\prime} + x) / r \equiv (-x \cdot n \cdot n^{\prime} + l \cdot r \cdot n + x) / r \bmod n\\
&\equiv ((-x \cdot n^{\prime} + l \cdot r) \cdot n + x) / r \bmod n
\end{aligned}$$

Các phép đồng dư trên đúng với mọi số nguyên $l$. Điều đó có nghĩa là ta có thể cộng hoặc trừ một bội bất kỳ của $r$ vào $x \cdot n^{\prime}$; nói cách khác, ta chỉ cần tính $q := x \cdot n^{\prime}$ modulo $r$.

Từ đó, ta có thuật toán tính $x \cdot r^{-1} \bmod n$:

```text
function reduce(x):
    q = (x mod r) * n' mod r
    a = (x - q * n) / r
    if a < 0:
        a += n
    return a
```

Vì $x < n \cdot n < r \cdot n$ (ngay cả khi $x$ là tích của một phép nhân) và $q \cdot n < r \cdot n$, ta có $-n < (x - q \cdot n) / r < n$. Do đó, phép modulo cuối cùng chỉ cần một phép kiểm tra và một phép cộng.

Như vậy, ta có thể thực hiện phép giảm Montgomery mà không cần các phép modulo nặng. Nếu chọn $r$ là lũy thừa của $2$, các phép modulo và phép chia trong thuật toán có thể được tính bằng mặt nạ bit và dịch bit.

Một ứng dụng khác của phép giảm Montgomery là chuyển số từ không gian Montgomery về không gian thông thường.

## Thủ thuật tính nghịch đảo nhanh

Để tính hiệu quả nghịch đảo $n^{\prime} := n^{-1} \bmod r$, ta có thể dùng thủ thuật sau (lấy cảm hứng từ phương pháp Newton):

$$a \cdot x \equiv 1 \bmod 2^k \Longrightarrow a \cdot x \cdot (2 - a \cdot x) \equiv 1 \bmod 2^{2k}$$

Có thể chứng minh điều này dễ dàng. Nếu $a \cdot x = 1 + m \cdot 2^k$, thì:

$$\begin{aligned}
a \cdot x \cdot (2 - a \cdot x) &= 2 \cdot a \cdot x - (a \cdot x)^2 \\
&= 2 \cdot (1 + m \cdot 2^k) - (1 + m \cdot 2^k)^2 \\
&= 2 + 2 \cdot m \cdot 2^k - 1 - 2 \cdot m \cdot 2^k - m^2 \cdot 2^{2k} \\
&= 1 - m^2 \cdot 2^{2k} \\
&\equiv 1 \bmod 2^{2k}.
\end{aligned}$$

Điều đó có nghĩa là ta có thể bắt đầu với $x = 1$, là nghịch đảo của $a$ modulo $2^1$, rồi áp dụng thủ thuật vài lần. Mỗi vòng lặp sẽ nhân đôi số bit chính xác của $x$.

## Cài đặt

Dùng trình biên dịch GCC, ta vẫn có thể tính hiệu quả $x \cdot y \bmod n$ khi cả ba số đều là số nguyên 64 bit, vì trình biên dịch hỗ trợ số nguyên 128 bit với các kiểu `__int128` và `__uint128`:

```cpp
long long result = (__int128)x * y % n;
```

Tuy nhiên, không có kiểu dữ liệu cho số nguyên 256 bit. Vì vậy, dưới đây là cách cài đặt phép nhân 128 bit:

```cpp
using u64 = uint64_t;
using u128 = __uint128_t;
using i128 = __int128_t;

struct u256 {
    u128 high, low;

    static u256 mult(u128 x, u128 y) {
        u64 a = x >> 64, b = x;
        u64 c = y >> 64, d = y;
        // (a*2^64 + b) * (c*2^64 + d) =
        // (a*c) * 2^128 + (a*d + b*c)*2^64 + (b*d)
        u128 ac = (u128)a * c;
        u128 ad = (u128)a * d;
        u128 bc = (u128)b * c;
        u128 bd = (u128)b * d;
        u128 carry = (u128)(u64)ad + (u128)(u64)bc + (bd >> 64u);
        u128 high = ac + (ad >> 64u) + (bc >> 64u) + (carry >> 64u);
        u128 low = (ad << 64u) + (bc << 64u) + bd;
        return {high, low};
    }
};

struct Montgomery {
    Montgomery(u128 n) : mod(n), inv(1) {
        for (int i = 0; i < 7; i++)
            inv *= 2 - n * inv;
    }

    u128 init(u128 x) {
        x %= mod;
        for (int i = 0; i < 128; i++) {
            x <<= 1;
            if (x >= mod)
                x -= mod;
        }
        return x;
    }

    u128 reduce(u256 x) {
        u128 q = x.low * inv;
        i128 a = x.high - u256::mult(q, mod).high;
        if (a < 0)
            a += mod;
        return a;
    }

    u128 mult(u128 a, u128 b) {
        return reduce(u256::mult(a, b));
    }

    u128 mod, inv;
};
```

## Chuyển đổi nhanh

Cách chuyển số vào không gian Montgomery hiện tại khá chậm; có những cách nhanh hơn.

Ta có thể nhận thấy quan hệ sau:

$$\bar{x} := x \cdot r \bmod n = x \cdot r^2 / r = x * r^2$$

Chuyển số vào không gian Montgomery tương đương với nhân số đó trong không gian này với $r^2$. Vì vậy, ta có thể tính trước $r^2 \bmod n$ rồi thực hiện một phép nhân, thay vì dịch số 128 lần.

Trong đoạn mã sau, ta khởi tạo `r2` bằng `-n % n`, tương đương với $r - n \equiv r \bmod n$, rồi dịch trái 4 lần để nhận $r \cdot 2^4 \bmod n$. Có thể xem số này là $2^4$ trong không gian Montgomery. Bình phương nó 5 lần, ta nhận được $(2^4)^{2^5} = (2^4)^{32} = 2^{128} = r$ trong không gian Montgomery, chính là $r^2 \bmod n$.

```
struct Montgomery {
    Montgomery(u128 n) : mod(n), inv(1), r2(-n % n) {
        for (int i = 0; i < 7; i++)
            inv *= 2 - n * inv;

        for (int i = 0; i < 4; i++) {
            r2 <<= 1;
            if (r2 >= mod)
                r2 -= mod;
        }
        for (int i = 0; i < 5; i++)
            r2 = mul(r2, r2);
    }

    u128 init(u128 x) {
        return mult(x, r2);
    }

    u128 mod, inv, r2;
};
```
