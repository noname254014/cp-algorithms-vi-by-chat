> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/garners-algorithm.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Thuật toán Garner

Hệ quả của [Định lý số dư Trung Hoa](chinese-remainder-theorem.md) là ta có thể biểu diễn các số lớn bằng một mảng gồm các số nguyên nhỏ. Chẳng hạn, gọi $p$ là tích của 1000 số nguyên tố đầu tiên. Khi đó, $p$ có khoảng 3000 chữ số.

Mọi số $a < p$ có thể được biểu diễn bằng một mảng $a_1, \ldots, a_k$, trong đó $a_i \equiv a \pmod{p_i}$. Tuy nhiên, để dùng biểu diễn này, ta cần biết cách khôi phục số $a$ ban đầu. Một cách được trình bày trong bài về Định lý số dư Trung Hoa.

Bài này giới thiệu một phương pháp khác cho mục đích đó: thuật toán Garner.

## Biểu diễn cơ số hỗn hợp

Ta có thể biểu diễn số $a$ theo **cơ số hỗn hợp**:

$$a = x_1 + x_2 p_1 + x_3 p_1 p_2 + \ldots + x_k p_1 \cdots p_{k-1} \text{ with }x_i \in [0, p_i)$$

Biểu diễn cơ số hỗn hợp là một hệ đếm theo vị trí, khái quát hóa các hệ đếm thông dụng như nhị phân và thập phân. Chẳng hạn, hệ thập phân là hệ đếm theo vị trí có cơ số 10. Mỗi số được biểu diễn thành một chuỗi chữ số $d_1 d_2 d_3 \dots d_n$ trong khoảng từ $0$ đến $9$. Ví dụ, chuỗi $415$ biểu diễn số $4 \cdot 10^2 + 1 \cdot 10^1 + 5 \cdot 10^0$. Tổng quát hơn, chuỗi chữ số $d_1 d_2 d_3 \dots d_n$ biểu diễn số $d_1 b^{n-1} + d_2 b^{n-2} + \cdots + d_n b^0$ trong hệ đếm theo vị trí cơ số $b$.

Trong hệ cơ số hỗn hợp, không còn một cơ số duy nhất; cơ số thay đổi theo từng vị trí.

## Thuật toán Garner

Thuật toán Garner tính các chữ số $x_1, \ldots, x_k$. Các chữ số này tương đối nhỏ: $x_i$ là số nguyên từ $0$ đến $p_i - 1$.

Gọi $r_{ij}$ là nghịch đảo của $p_i$ modulo $p_j$:

$$r_{ij} = (p_i)^{-1} \pmod{p_j}$$

Có thể tính giá trị này bằng thuật toán trong bài [Nghịch đảo modulo](module-inverse.md).

Thay biểu diễn cơ số hỗn hợp của $a$ vào đồng dư thức thứ nhất, ta được:

$$a_1 \equiv x_1 \pmod{p_1}.$$

Thay vào đồng dư thức thứ hai, ta có:

$$a_2 \equiv x_1 + x_2 p_1 \pmod{p_2},$$

trừ $x_1$ rồi chia cho $p_1$, ta được:

$$\begin{array}{rclr}
    a_2 - x_1 &\equiv& x_2 p_1 &\pmod{p_2} \\
    (a_2 - x_1) r_{12} &\equiv& x_2 &\pmod{p_2} \\
    x_2 &\equiv& (a_2 - x_1) r_{12} &\pmod{p_2}
\end{array}$$

Tương tự, ta có:

$$x_3 \equiv ((a_3 - x_1) r_{13} - x_2) r_{23} \pmod{p_3}.$$

Ta có thể nhận ra quy luật tổng quát và cài đặt như sau:

```cpp
for (int i = 0; i < k; ++i) {
    x[i] = a[i];
    for (int j = 0; j < i; ++j) {
        x[i] = r[j][i] * (x[i] - x[j]);

        x[i] = x[i] % p[i];
        if (x[i] < 0)
            x[i] += p[i];
    }
}
```

Như vậy, ta tính các chữ số $x_i$ trong $O(k^2)$. Sau đó có thể khôi phục số $a$ bằng công thức đã nêu:

$$a = x_1 + x_2 \cdot p_1 + x_3 \cdot p_1 \cdot p_2 + \ldots + x_k \cdot p_1 \cdots p_{k-1}$$

Trong thực tế, gần như chắc chắn ta cần tính đáp án $a$ bằng [số học độ chính xác tùy ý](big-integer.md). Tuy nhiên, các chữ số $x_i$ thường đủ nhỏ để tính bằng kiểu số dựng sẵn, nên thuật toán Garner rất hiệu quả.

## Cài đặt thuật toán Garner

Thuật toán này thuận tiện để cài đặt bằng Java vì ngôn ngữ có sẵn hỗ trợ số lớn thông qua lớp `BigInteger`.

Dưới đây là một cài đặt có thể lưu số lớn dưới dạng một hệ các phương trình đồng dư. Cài đặt hỗ trợ phép cộng, trừ và nhân. Với thuật toán Garner, ta có thể chuyển hệ phương trình này thành số nguyên duy nhất. Trong mã, ta lấy 100 số nguyên tố lớn hơn $10^9$, nhờ đó có thể biểu diễn các số lớn đến $10^{900}$.

```java
final int SZ = 100;
int pr[] = new int[SZ];
int r[][] = new int[SZ][SZ];

void init() {
    for (int x = 1000 * 1000 * 1000, i = 0; i < SZ; ++x)
        if (BigInteger.valueOf(x).isProbablePrime(100))
            pr[i++] = x;

    for (int i = 0; i < SZ; ++i)
        for (int j = i + 1; j < SZ; ++j)
            r[i][j] =
                BigInteger.valueOf(pr[i]).modInverse(BigInteger.valueOf(pr[j])).intValue();
}

class Number {
    int a[] = new int[SZ];

    public Number() {
    }

    public Number(int n) {
        for (int i = 0; i < SZ; ++i)
            a[i] = n % pr[i];
    }

    public Number(BigInteger n) {
        for (int i = 0; i < SZ; ++i)
            a[i] = n.mod(BigInteger.valueOf(pr[i])).intValue();
    }

    public Number add(Number n) {
        Number result = new Number();
        for (int i = 0; i < SZ; ++i)
            result.a[i] = (a[i] + n.a[i]) % pr[i];
        return result;
    }

    public Number subtract(Number n) {
        Number result = new Number();
        for (int i = 0; i < SZ; ++i)
            result.a[i] = (a[i] - n.a[i] + pr[i]) % pr[i];
        return result;
    }

    public Number multiply(Number n) {
        Number result = new Number();
        for (int i = 0; i < SZ; ++i)
            result.a[i] = (int)((a[i] * 1l * n.a[i]) % pr[i]);
        return result;
    }

    public BigInteger bigIntegerValue(boolean can_be_negative) {
        BigInteger result = BigInteger.ZERO, mult = BigInteger.ONE;
        int x[] = new int[SZ];
        for (int i = 0; i < SZ; ++i) {
            x[i] = a[i];
            for (int j = 0; j < i; ++j) {
                long cur = (x[i] - x[j]) * 1l * r[j][i];
                x[i] = (int)((cur % pr[i] + pr[i]) % pr[i]);
            }
            result = result.add(mult.multiply(BigInteger.valueOf(x[i])));
            mult = mult.multiply(BigInteger.valueOf(pr[i]));
        }

        if (can_be_negative)
            if (result.compareTo(mult.shiftRight(1)) >= 0)
                result = result.subtract(mult);

        return result;
    }
}
```
