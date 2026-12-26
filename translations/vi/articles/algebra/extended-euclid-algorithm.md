---
tags:
  - Translated
e_maxx_link: extended_euclid_algorithm
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/extended-euclid-algorithm.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Thuật toán Euclid mở rộng

Trong khi [thuật toán Euclid](euclid-algorithm.md) chỉ tính ước chung lớn nhất (GCD) của hai số nguyên không âm $a$ và $b$, phiên bản mở rộng còn tìm cách biểu diễn GCD theo $a$ và $b$, tức là tìm các hệ số $x$ và $y$ sao cho:

$$a \cdot x + b \cdot y = \gcd(a, b)$$

Theo [đẳng thức Bézout](https://en.wikipedia.org/wiki/B%C3%A9zout%27s_identity), ta luôn có thể tìm được cách biểu diễn như vậy. Chẳng hạn, $\gcd(55, 80) = 5$, nên có thể biểu diễn 5 thành tổ hợp tuyến tính của 55 và 80: $55 \cdot 3 + 80 \cdot (-2) = 5$.

Dạng tổng quát hơn của bài toán này được trình bày trong bài [Phương trình Diophantine tuyến tính](linear-diophantine-equation.md), dựa trên thuật toán này.

## Thuật toán

Trong phần này, ta ký hiệu GCD của $a$ và $b$ là $g$.

Các thay đổi so với thuật toán ban đầu rất đơn giản. Nhắc lại rằng thuật toán Euclid kết thúc khi $b = 0$ và $a = g$. Với các tham số này, ta dễ dàng tìm được các hệ số: $g \cdot 1 + 0 \cdot 0 = g$.

Bắt đầu từ các hệ số $(x, y) = (1, 0)$ này, ta lần ngược lại các lời gọi đệ quy. Việc cần làm là xác định các hệ số $x$ và $y$ thay đổi thế nào khi chuyển từ $(a, b)$ sang $(b, a \bmod b)$.

Giả sử ta đã tìm được các hệ số $(x_1, y_1)$ ứng với $(b, a \bmod b)$:

$$b \cdot x_1 + (a \bmod b) \cdot y_1 = g$$

và cần tìm cặp $(x, y)$ ứng với $(a, b)$:

$$ a \cdot x + b \cdot y = g$$

Ta có thể viết $a \bmod b$ thành:

$$ a \bmod b = a - \left\lfloor \frac{a}{b} \right\rfloor \cdot b$$

Thay biểu thức này vào phương trình hệ số ứng với $(x_1, y_1)$, ta được:

$$ g = b \cdot x_1 + (a \bmod b) \cdot y_1 = b \cdot x_1 + \left(a - \left\lfloor \frac{a}{b} \right\rfloor \cdot b \right) \cdot y_1$$

Sau khi nhóm lại các số hạng:

$$g = a \cdot y_1 + b \cdot \left( x_1 - y_1 \cdot \left\lfloor \frac{a}{b} \right\rfloor \right)$$

Do đó, ta tìm được $x$ và $y$:

$$\begin{cases}
x = y_1 \\
y = x_1 - y_1 \cdot \left\lfloor \frac{a}{b} \right\rfloor
\end{cases} $$

## Cài đặt

```{.cpp file=extended_gcd}
int gcd(int a, int b, int& x, int& y) {
    if (b == 0) {
        x = 1;
        y = 0;
        return a;
    }
    int x1, y1;
    int d = gcd(b, a % b, x1, y1);
    x = y1;
    y = x1 - y1 * (a / b);
    return d;
}
```

Hàm đệ quy trên trả về GCD, đồng thời ghi các hệ số vào `x` và `y` (được truyền vào hàm bằng tham chiếu).

Cách cài đặt thuật toán Euclid mở rộng này cũng cho kết quả đúng với số nguyên âm.

## Phiên bản lặp

Cũng có thể viết thuật toán Euclid mở rộng theo cách lặp. Vì không dùng đệ quy, mã sẽ chạy nhanh hơn một chút so với phiên bản đệ quy.

```{.cpp file=extended_gcd_iter}
int gcd(int a, int b, int& x, int& y) {
    x = 1, y = 0;
    int x1 = 0, y1 = 1, a1 = a, b1 = b;
    while (b1) {
        int q = a1 / b1;
        tie(x, x1) = make_tuple(x1, x - q * x1);
        tie(y, y1) = make_tuple(y1, y - q * y1);
        tie(a1, b1) = make_tuple(b1, a1 - q * b1);
    }
    return a1;
}
```

Quan sát kỹ các biến `a1` và `b1`, ta thấy chúng nhận đúng các giá trị như trong phiên bản lặp của [thuật toán Euclid thông thường](euclid-algorithm.md#cai-at). Vì thế, thuật toán ít nhất cũng tính được GCD chính xác.

Để thấy vì sao thuật toán tính đúng các hệ số, xét các bất biến sau, luôn đúng ở mọi thời điểm (trước khi vòng `while` bắt đầu và sau mỗi lần lặp):

$$x \cdot a + y \cdot b = a_1$$

$$x_1 \cdot a + y_1 \cdot b = b_1$$

Gọi các giá trị ở cuối một lần lặp là các giá trị có dấu phẩy trên ($'$), và giả sử $q = \frac{a_1}{b_1}$. Theo [thuật toán Euclid](euclid-algorithm.md), ta có:

$$a_1' = b_1$$

$$b_1' = a_1 - q \cdot b_1$$

Để bất biến thứ nhất tiếp tục đúng, cần có:

$$x' \cdot a + y' \cdot b = a_1' = b_1$$

$$x' \cdot a + y' \cdot b = x_1 \cdot a + y_1 \cdot b$$

Tương tự, để bất biến thứ hai đúng, cần có:

$$x_1' \cdot a + y_1' \cdot b = a_1 - q \cdot b_1$$

$$x_1' \cdot a + y_1' \cdot b = (x - q \cdot x_1) \cdot a + (y - q \cdot y_1) \cdot b$$

So sánh các hệ số của $a$ và $b$ cho ta các công thức cập nhật từng biến, qua đó bảo đảm các bất biến luôn được duy trì.

Cuối cùng, ta biết $a_1$ chứa GCD, nên $x \cdot a + y \cdot b = g$. Như vậy, ta đã tìm được các hệ số cần thiết.

Có thể tối ưu mã hơn nữa bằng cách bỏ các biến $a_1$ và $b_1$, rồi dùng lại $a$ và $b$. Tuy nhiên, khi đó ta sẽ mất cách diễn giải dựa trên các bất biến.

## Bài tập thực hành

* [UVA - 10104 - Euclid Problem](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=1045)
* [GYM - (J) Once Upon A Time](http://codeforces.com/gym/100963)
* [UVA - 12775 - Gift Dilemma](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=4628)
