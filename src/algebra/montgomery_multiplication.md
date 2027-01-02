---
tags:
  - Original
---

# Phép nhân Montgomery { #montgomery-multiplication }

Nhiều thuật toán trong lý thuyết số, như [kiểm tra tính nguyên tố](primality_tests.md) hay [phân tích thừa số nguyên tố](factorization.md), và trong mật mã học, như RSA, yêu cầu rất nhiều phép toán modulo một số lớn.
Một phép nhân như $x y \bmod{n}$ khá chậm khi tính bằng các thuật toán thông thường, vì nó đòi hỏi một phép chia để biết $n$ phải được trừ bao nhiêu lần khỏi tích.
Và phép chia là một phép toán rất tốn kém, đặc biệt với các số lớn.

**Phép nhân (modulo) Montgomery** là một phương pháp cho phép tính các phép nhân như vậy nhanh hơn.
Thay vì chia tích và trừ $n$ nhiều lần, nó cộng các bội của $n$ để triệt tiêu các bit thấp rồi chỉ cần loại bỏ các bit thấp.

## Biểu diễn Montgomery { #montgomery-representation }

Tuy nhiên phép nhân Montgomery không phải miễn phí.
Thuật toán chỉ hoạt động trong **không gian Montgomery**.
Và ta cần biến đổi các số của mình vào không gian đó trước khi bắt đầu nhân.

Đối với không gian này ta cần một số nguyên dương $r \ge n$ nguyên tố cùng nhau với $n$, tức $\gcd(n, r) = 1$.
Trong thực tế ta luôn chọn $r$ là $2^m$ với một số nguyên dương $m$, vì khi đó các phép nhân, chia và modulo $r$ có thể được cài đặt hiệu quả bằng phép dịch bit và các phép toán bit khác.
$n$ sẽ là số lẻ trong hầu hết mọi ứng dụng, vì không khó để phân tích thừa số một số chẵn.
Vì vậy mọi lũy thừa của $2$ đều nguyên tố cùng nhau với $n$.

Đại diện $\bar{x}$ của một số $x$ trong không gian Montgomery được định nghĩa là:

$$\bar{x} := x \cdot r \bmod n$$

Lưu ý, phép biến đổi này thực ra chính là một phép nhân mà ta muốn tối ưu hóa.
Vì vậy đây vẫn là một phép toán tốn kém.
Tuy nhiên ta chỉ cần biến đổi một số một lần vào không gian.
Ngay khi đã ở trong không gian Montgomery, ta có thể thực hiện bao nhiêu phép toán tùy ý một cách hiệu quả.
Và ở cuối ta biến đổi kết quả cuối cùng trở lại.
Vì vậy miễn là ta đang thực hiện rất nhiều phép toán modulo $n$, điều này sẽ không thành vấn đề.

Bên trong không gian Montgomery ta vẫn có thể thực hiện hầu hết các phép toán như bình thường.
Ta có thể cộng hai phần tử ($x \cdot r + y \cdot r \equiv (x + y) \cdot r \bmod n$), trừ, kiểm tra bằng nhau, và thậm chí tính ước chung lớn nhất của một số với $n$ (vì $\gcd(n, r) = 1$).
Tất cả với các thuật toán thông thường.

Tuy nhiên điều này không đúng với phép nhân.

Ta kỳ vọng kết quả là:

$$\bar{x} * \bar{y} = \overline{x \cdot y} = (x \cdot y) \cdot r \bmod n.$$

Nhưng phép nhân thông thường sẽ cho ta:

$$\bar{x} \cdot \bar{y} = (x \cdot y) \cdot r \cdot r \bmod n.$$

Do đó phép nhân trong không gian Montgomery được định nghĩa là:

$$\bar{x} * \bar{y} := \bar{x} \cdot \bar{y} \cdot r^{-1} \bmod n.$$

## Phép rút gọn Montgomery { #montgomery-reduction }

Phép nhân hai số trong không gian Montgomery đòi hỏi một cách tính hiệu quả $x \cdot r^{-1} \bmod n$.
Phép toán này được gọi là **phép rút gọn Montgomery**, và còn được biết đến với tên thuật toán **REDC**.

Vì $\gcd(n, r) = 1$, ta biết rằng tồn tại hai số $r^{-1}$ và $n^{\prime}$ với $0 < r^{-1}, n^{\prime} < n$ thỏa

$$r \cdot r^{-1} + n \cdot n^{\prime} = 1.$$

Cả $r^{-1}$ và $n^{\prime}$ đều có thể được tính bằng [thuật toán Euclid mở rộng](extended-euclid-algorithm.md).

<!-- vi:them -->
> **Ghi chú của người dịch:** Điều kiện $0 < r^{-1}, n^{\prime} < n$ của bản gốc không thể đúng, vì khi đó vế trái lớn hơn $1$. Hai số này trái dấu: chọn được $0 < r^{-1} < n$, và khi đó $n^{\prime} = (1 - r \cdot r^{-1}) / n$ thỏa $-r < n^{\prime} < 0$. Thuật toán dưới đây chỉ cần $n^{\prime} \bmod r$, chính là $n^{-1} \bmod r$.
<!-- /vi:them -->

Sử dụng đẳng thức này ta có thể viết $x \cdot r^{-1}$ dưới dạng:

$$\begin{aligned}
x \cdot r^{-1} &= x \cdot r \cdot r^{-1} / r = x \cdot (-n \cdot n^{\prime} + 1) / r \\
&= (-x \cdot n \cdot n^{\prime} + x) / r \equiv (-x \cdot n \cdot n^{\prime} + l \cdot r \cdot n + x) / r \bmod n\\
&\equiv ((-x \cdot n^{\prime} + l \cdot r) \cdot n + x) / r \bmod n
\end{aligned}$$

Các đồng dư thức đúng với mọi số nguyên $l$ tùy ý.
Điều này có nghĩa là ta có thể cộng hoặc trừ một bội tùy ý của $r$ vào $x \cdot n^{\prime}$, hay nói cách khác, ta có thể tính $q := x \cdot n^{\prime}$ modulo $r$.

Điều này cho ta thuật toán sau để tính $x \cdot r^{-1} \bmod n$:

```text
function reduce(x):
    q = (x mod r) * n' mod r
    a = (x - q * n) / r
    if a < 0:
        a += n
    return a
```

Vì $x < n \cdot n < r \cdot n$ (ngay cả khi $x$ là tích của một phép nhân) và $q \cdot n < r \cdot n$ ta biết rằng $-n < (x - q \cdot n) / r < n$.
Do đó phép modulo cuối cùng được cài đặt bằng một lần kiểm tra và một phép cộng.

Như ta thấy, ta có thể thực hiện phép rút gọn Montgomery mà không cần bất kỳ phép modulo nặng nề nào.
Nếu ta chọn $r$ là một lũy thừa của $2$, các phép modulo và chia trong thuật toán có thể được tính bằng phép che bit và dịch bit.

Một ứng dụng thứ hai của phép rút gọn Montgomery là để chuyển một số từ không gian Montgomery trở lại không gian thông thường.

## Mẹo nghịch đảo nhanh { #fast-inverse-trick }

Để tính nghịch đảo $n^{\prime} := n^{-1} \bmod r$ một cách hiệu quả, ta có thể dùng mẹo sau (được lấy cảm hứng từ phương pháp Newton):

$$a \cdot x \equiv 1 \bmod 2^k \Longrightarrow a \cdot x \cdot (2 - a \cdot x) \equiv 1 \bmod 2^{2k}$$

Điều này có thể dễ dàng chứng minh.
Nếu ta có $a \cdot x = 1 + m \cdot 2^k$, thì ta có:

$$\begin{aligned}
a \cdot x \cdot (2 - a \cdot x) &= 2 \cdot a \cdot x - (a \cdot x)^2 \\
&= 2 \cdot (1 + m \cdot 2^k) - (1 + m \cdot 2^k)^2 \\
&= 2 + 2 \cdot m \cdot 2^k - 1 - 2 \cdot m \cdot 2^k - m^2 \cdot 2^{2k} \\
&= 1 - m^2 \cdot 2^{2k} \\
&\equiv 1 \bmod 2^{2k}.
\end{aligned}$$

Điều này có nghĩa là ta có thể bắt đầu với $x = 1$ là nghịch đảo của $a$ modulo $2^1$, áp dụng mẹo vài lần và ở mỗi lần lặp ta nhân đôi số bit đúng của $x$.

## Cài đặt { #implementation }

Với trình biên dịch GCC ta vẫn có thể tính $x \cdot y \bmod n$ một cách hiệu quả khi cả ba số đều là số nguyên 64 bit, vì trình biên dịch hỗ trợ số nguyên 128 bit với các kiểu `__int128` và `__uint128`.

```cpp
long long result = (__int128)x * y % n;
```

Tuy nhiên không có kiểu cho số nguyên 256 bit.
Do đó ở đây ta sẽ trình bày một cài đặt cho phép nhân 128 bit.

<!-- vi:them -->
> **Ghi chú của người dịch:** Cài đặt dưới đây chỉ đúng khi $n < 2^{127}$. Khi $n \geq 2^{127}$, phép `x <<= 1` trong `init` và biến `i128 a` trong `reduce` bị tràn: thử với mô-đun 128 bit ngẫu nhiên, cả hai hàm đều cho kết quả sai.
<!-- /vi:them -->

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

## Biến đổi nhanh { #fast-transformation }

Phương pháp hiện tại để biến đổi một số vào không gian Montgomery khá chậm.
Có những cách nhanh hơn.

Ta có thể nhận thấy quan hệ sau:

$$\bar{x} := x \cdot r \bmod n = x \cdot r^2 / r = x * r^2$$

Biến đổi một số vào không gian chỉ là một phép nhân bên trong không gian của số đó với $r^2$.
Do đó ta có thể tiền tính $r^2 \bmod n$ và chỉ cần thực hiện một phép nhân thay vì dịch số 128 lần.

Trong đoạn mã sau ta khởi tạo `r2` với `-n % n`, tương đương với $r - n \equiv r \bmod n$, dịch nó 4 lần để được $r \cdot 2^4 \bmod n$.
Số này có thể được diễn giải là $2^4$ trong không gian Montgomery.
Nếu ta bình phương nó $5$ lần, ta được $(2^4)^{2^5} = (2^4)^{32} = 2^{128} = r$ trong không gian Montgomery, chính xác là $r^2 \bmod n$.

<!-- vi:them -->
> **Ghi chú của người dịch:** Đoạn mã dưới gọi `mul`; đó là hàm `mult` trong struct ở mục trên (lỗi gõ của bản gốc).
<!-- /vi:them -->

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
