---
tags:
  - Original
---

# Lũy thừa nhị phân bằng phân tích { #binary-exponentiation-by-factoring }

Xét bài toán tính $ax^y \pmod{2^d}$, với các số nguyên $a$, $x$, $y$ và $d \geq 3$, trong đó $x$ là số lẻ.

Thuật toán dưới đây cho phép giải bài toán này với $O(d)$ phép cộng và phép toán bit, cùng một phép nhân duy nhất với $y$.

Do cấu trúc của nhóm nhân modulo $2^d$, mọi số $x$ sao cho $x \equiv 1 \pmod 4$ có thể được biểu diễn dưới dạng

$$
x \equiv b^{L(x)} \pmod{2^d},
$$

trong đó $b \equiv 5 \pmod 8$. Không mất tính tổng quát, ta giả sử $x \equiv 1 \pmod 4$, vì ta có thể đưa $x \equiv 3 \pmod 4$ về $x \equiv 1 \pmod 4$ bằng cách thay $x \mapsto -x$ và $a \mapsto (-1)^{y} a$. Theo cách này, $ax^y$ được biểu diễn thành

$$
a x^y \equiv a b^{yL(x)} \pmod{2^d}.
$$

Ý tưởng chính của thuật toán là đơn giản hóa việc tính $L(x)$ và $b^{y L(x)}$ nhờ việc ta làm việc modulo $2^d$. Vì những lý do sẽ rõ sau, ta sẽ làm việc với $4L(x)$ thay vì $L(x)$, nhưng lấy modulo $2^d$ thay vì $2^{d-2}$.

Trong bài này, ta sẽ trình bày cài đặt cho số nguyên $32$ bit. Gọi

* `mbin_log_32(r, x)` là hàm tính $r+4L(x) \pmod{2^d}$;
* `mbin_exp_32(r, x)` là hàm tính $r b^{\frac{x}{4}} \pmod{2^d}$;
* `mbin_power_odd_32(a, x, y)` là hàm tính $ax^y \pmod{2^d}$.

Khi đó `mbin_power_odd_32` được cài đặt như sau:

```cpp
uint32_t mbin_power_odd_32(uint32_t rem, uint32_t base, uint32_t exp) {
    if (base & 2) {
        /* divider is considered negative */
        base = -base;
        /* check if result should be negative */
        if (exp & 1) {
            rem = -rem;
        }
    }
    return (mbin_exp_32(rem, mbin_log_32(0, base) * exp));
}
```

## Tính 4L(x) từ x { #computing-4lx-from-x }

Gọi $x$ là số lẻ sao cho $x \equiv 1 \pmod 4$. Nó có thể được biểu diễn thành

$$
x \equiv (2^{a_1}+1)\dots(2^{a_k}+1) \pmod{2^d},
$$

trong đó $1 < a_1 < \dots < a_k < d$. Ở đây $L(\cdot)$ được định nghĩa rõ cho mỗi thừa số, vì chúng bằng $1$ modulo $4$. Do đó,

$$
4L(x) \equiv 4L(2^{a_1}+1)+\dots+4L(2^{a_k}+1) \pmod{2^{d}}.
$$

Vậy nếu ta tiền tính $t_k = 4L(2^n+1)$ cho mọi $1 < k < d$, ta sẽ có thể tính $4L(x)$ cho bất kỳ số $x$ nào.

Với số nguyên $32$ bit, ta có thể dùng bảng sau:

```cpp
const uint32_t mbin_log_32_table[32] = {
    0x00000000, 0x00000000, 0xd3cfd984, 0x9ee62e18,
    0xe83d9070, 0xb59e81e0, 0xa17407c0, 0xce601f80,
    0xf4807f00, 0xe701fe00, 0xbe07fc00, 0xfc1ff800,
    0xf87ff000, 0xf1ffe000, 0xe7ffc000, 0xdfff8000,
    0xffff0000, 0xfffe0000, 0xfffc0000, 0xfff80000,
    0xfff00000, 0xffe00000, 0xffc00000, 0xff800000,
    0xff000000, 0xfe000000, 0xfc000000, 0xf8000000,
    0xf0000000, 0xe0000000, 0xc0000000, 0x80000000,
};
```

Trên thực tế, người ta dùng cách tiếp cận hơi khác so với mô tả trên. Thay vì tìm phân tích cho $x$, ta sẽ lần lượt nhân $x$ với $2^n+1$ cho đến khi biến nó thành $1$ modulo $2^d$. Bằng cách này, ta tìm được biểu diễn của $x^{-1}$, tức là

$$
x (2^{a_1}+1)\dots(2^{a_k}+1) \equiv 1 \pmod {2^d}.
$$

Để làm điều này, ta duyệt qua $n$ sao cho $1 < n < d$. Nếu $x$ hiện tại có bit thứ $n$ được bật, ta nhân $x$ với $2^n+1$, việc này thuận tiện trong C++ bằng `x = x + (x << n)`. Phép này không thay đổi các bit thấp hơn $n$, nhưng sẽ tắt bit thứ $n$, vì $x$ là số lẻ.

Với tất cả những điều trên, hàm `mbin_log_32(r, x)` được cài đặt như sau:

```cpp
uint32_t mbin_log_32(uint32_t r, uint32_t x) {
    uint8_t n;

    for (n = 2; n < 32; n++) {
        if (x & (1 << n)) {
            x = x + (x << n);
            r -= mbin_log_32_table[n];
        }
    }

    return r;
}
```

Lưu ý rằng $4L(x) = -4L(x^{-1})$, nên thay vì cộng $4L(2^n+1)$, ta trừ nó khỏi $r$, với $r$ ban đầu bằng $0$.

## Tính x từ 4L(x) { #computing-x-from-4lx }

Lưu ý rằng với $k \geq 1$ ta có

$$
(a 2^{k}+1)^2 = a^2 2^{2k} +a 2^{k+1}+1 = b2^{k+1}+1,
$$

từ đó (bằng bình phương lặp) ta suy ra

$$
(2^a+1)^{2^b} \equiv 1 \pmod{2^{a+b}}.
$$

Áp dụng kết quả này cho $a=2^n+1$ và $b=d-k$ ta suy ra rằng bậc nhân của $2^n+1$ là ước của $2^{d-n}$.

<!-- vi:them -->
> **Ghi chú của người dịch:** Đúng ra là $a=n$ và $b=d-n$.
<!-- /vi:them -->

Điều này lại có nghĩa là $L(2^n+1)$ phải chia hết cho $2^{n}$, vì bậc của $b$ là $2^{d-2}$ và bậc của $b^y$ là $2^{d-2-v}$, trong đó $2^v$ là lũy thừa cao nhất của $2$ chia hết $y$, nên ta cần

$$
2^{d-k} \equiv 0 \pmod{2^{d-2-v}},
$$

do đó $v$ phải lớn hơn hoặc bằng $k-2$. Điều này hơi khó chịu và để giảm nhẹ, ta đã nói ở đầu rằng ta nhân $L(x)$ với $4$. Bây giờ nếu biết $4L(x)$, ta có thể phân tích duy nhất nó thành tổng các $4L(2^n+1)$ bằng cách lần lượt kiểm tra các bit trong $4L(x)$. Nếu bit thứ $n$ được bật thành $1$, ta sẽ nhân kết quả với $2^n+1$ và giảm $4L(x)$ hiện tại đi $4L(2^n+1)$.

<!-- vi:them -->
> **Ghi chú của người dịch:** Trong đoạn này, $d-k$ và $k-2$ đúng ra là $d-n$ và $n-2$. Điều thực sự đúng là $4L(2^n+1)$ chia hết cho $2^n$, còn $L(2^n+1)$ chỉ chia hết cho $2^{n-2}$ (ví dụ $L(5)$ là số lẻ).
<!-- /vi:them -->

Vậy `mbin_exp_32` được cài đặt như sau:

```cpp
uint32_t mbin_exp_32(uint32_t r, uint32_t x) {
    uint8_t n;

    for (n = 2; n < 32; n++) {
        if (x & (1 << n)) {
            r = r + (r << n);
            x -= mbin_log_32_table[n];
        }
    }

    return r;
}
```

## Tối ưu thêm { #further-optimizations }

Có thể giảm một nửa số vòng lặp nếu chú ý rằng $4L(2^{d-1}+1)=2^{d-1}$ và với $2k \geq d$ ta có

$$
(2^n+1)^2 \equiv 2^{2n} + 2^{n+1}+1 \equiv 2^{n+1}+1 \pmod{2^d},
$$

điều này cho phép suy ra $4L(2^n+1)=2^n$ khi $2n \geq d$. Vậy ta có thể đơn giản hóa thuật toán bằng cách chỉ đi đến $\frac{d}{2}$ rồi dùng tính chất trên để tính phần còn lại bằng các phép toán bit:

<!-- vi:them -->
> **Ghi chú của người dịch:** Điều kiện ở đầu đoạn phải là $2n \geq d$ chứ không phải $2k \geq d$. Với bảng hằng số ở trên thì $4L(2^n+1) \equiv -2^n \pmod{2^d}$, trái dấu với câu trên. Mã bên dưới dùng đúng dấu.
<!-- /vi:them -->

```cpp
uint32_t mbin_log_32(uint32_t r, uint32_t x) {
    uint8_t n;

    for (n = 2; n != 16; n++) {
        if (x & (1 << n)) {
            x = x + (x << n);
            r -= mbin_log_32_table[n];
        }
    }

    r -= (x & 0xFFFF0000);

    return r;
}

uint32_t mbin_exp_32(uint32_t r, uint32_t x) {
    uint8_t n;

    for (n = 2; n != 16; n++) {
        if (x & (1 << n)) {
            r = r + (r << n);
            x -= mbin_log_32_table[n];
        }
    }

    r *= 1 - (x & 0xFFFF0000);

    return r;
}
```

## Tính bảng logarit { #computing-logarithm-table }

Để tính bảng log, ta có thể sửa đổi [thuật toán Pohlig–Hellman](https://en.wikipedia.org/wiki/Pohlig–Hellman_algorithm) cho trường hợp modulo là lũy thừa của $2$.

Nhiệm vụ chính của ta ở đây là tính $x$ sao cho $g^x \equiv y \pmod{2^d}$, trong đó $g=5$ và $y$ là số dạng $2^n+1$.

Bình phương cả hai vế $k$ lần ta đến

$$
g^{2^k x} \equiv y^{2^k} \pmod{2^d}.
$$

Lưu ý rằng bậc của $g$ không lớn hơn $2^{d}$ (thực ra là $2^{d-2}$, nhưng ta giữ $2^d$ cho tiện), do đó với $k=d-1$ ta sẽ có hoặc $g^1$ hoặc $g^0$ ở vế trái, cho phép ta xác định bit nhỏ nhất của $x$ bằng cách so sánh $y^{2^k}$ với $g$. Bây giờ giả sử $x=x_0 + 2^k x_1$, trong đó $x_0$ là phần đã biết và $x_1$ chưa biết. Khi đó

<!-- vi:them -->
> **Ghi chú của người dịch:** Bậc của $g=5$ đúng bằng $2^{d-2}$, nên với $k=d-1$ vế trái luôn bằng $1$ và không cho biết gì. Muốn lấy bit thấp nhất phải chọn $k=d-3$ rồi so $y^{2^k}$ với $g^{2^k}$. Ngoài ra bảng hằng số ở trên ứng với một cơ số khác (`0x1998df85`), không phải $5$.
<!-- /vi:them -->

$$
g^{x_0+2^k x_1} \equiv y \pmod{2^d}.
$$

Nhân cả hai vế với $g^{-x_0}$, ta được

$$
g^{2^k x_1} \equiv (g^{-x_0} y) \pmod{2^d}.
$$

Bây giờ, bình phương cả hai vế $d-k-1$ lần ta có thể thu được bit tiếp theo của $x$, cuối cùng khôi phục toàn bộ các bit của nó.

## Tham khảo { #references }

* [M30, Hans Petter Selasky, 2009](https://ia601602.us.archive.org/29/items/B-001-001-251/B-001-001-251.pdf#page=640)
