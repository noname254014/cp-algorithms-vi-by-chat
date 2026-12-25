---
tags:
  - Translated
e_maxx_link: extended_euclid_algorithm
---

# Thuật toán Euclid mở rộng { #extended-euclidean-algorithm }

Trong khi [thuật toán Euclid](euclid-algorithm.md) chỉ tính ước chung lớn nhất (GCD) của hai số nguyên không âm $a$ và $b$, phiên bản mở rộng còn tìm được cách biểu diễn GCD qua $a$ và $b$, tức là các hệ số $x$ và $y$ sao cho:

$$a \cdot x + b \cdot y = \gcd(a, b)$$

Điều quan trọng cần lưu ý là theo [đẳng thức Bézout](https://en.wikipedia.org/wiki/B%C3%A9zout%27s_identity), ta luôn tìm được một cách biểu diễn như vậy. Chẳng hạn, $\gcd(55, 80) = 5$, do đó ta có thể biểu diễn $5$ dưới dạng tổ hợp tuyến tính của hai số $55$ và $80$: $55 \cdot 3 + 80 \cdot (-2) = 5$ 

Một dạng tổng quát hơn của bài toán đó được bàn đến trong bài về [phương trình Diophantine tuyến tính](linear-diophantine-equation.md).
Bài đó được xây dựng dựa trên thuật toán này.

## Thuật toán { #algorithm }

Trong phần này, ta ký hiệu GCD của $a$ và $b$ là $g$.

Những thay đổi so với thuật toán gốc rất đơn giản.
Nhớ lại thuật toán, ta thấy nó kết thúc với $b = 0$ và $a = g$.
Với các tham số này, ta dễ dàng tìm được hệ số, cụ thể là $g \cdot 1 + 0 \cdot 0 = g$.

Bắt đầu từ các hệ số $(x, y) = (1, 0)$ này, ta có thể đi ngược lên qua các lời gọi đệ quy.
Việc duy nhất cần làm là xác định các hệ số $x$ và $y$ thay đổi thế nào khi chuyển từ $(a, b)$ sang $(b, a \bmod b)$.

Giả sử ta đã tìm được các hệ số $(x_1, y_1)$ cho $(b, a \bmod b)$:

$$b \cdot x_1 + (a \bmod b) \cdot y_1 = g$$

và ta muốn tìm cặp $(x, y)$ cho $(a, b)$:

$$ a \cdot x + b \cdot y = g$$

Ta có thể biểu diễn $a \bmod b$ như sau:

$$ a \bmod b = a - \left\lfloor \frac{a}{b} \right\rfloor \cdot b$$

Thế biểu thức này vào phương trình hệ số của $(x_1, y_1)$, ta được:

$$ g = b \cdot x_1 + (a \bmod b) \cdot y_1 = b \cdot x_1 + \left(a - \left\lfloor \frac{a}{b} \right\rfloor \cdot b \right) \cdot y_1$$

và sau khi sắp xếp lại các số hạng:

$$g = a \cdot y_1 + b \cdot \left( x_1 - y_1 \cdot \left\lfloor \frac{a}{b} \right\rfloor \right)$$

Ta đã tìm được giá trị của $x$ và $y$:

$$\begin{cases}
x = y_1 \\
y = x_1 - y_1 \cdot \left\lfloor \frac{a}{b} \right\rfloor
\end{cases} $$

## Cài đặt { #implementation }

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

Hàm đệ quy ở trên trả về GCD, còn giá trị của các hệ số được gán vào `x` và `y` (hai biến này được truyền vào hàm bằng tham chiếu).

Cách cài đặt thuật toán Euclid mở rộng này cũng cho kết quả đúng với số nguyên âm.

## Phiên bản lặp { #iterative-version }

Cũng có thể viết thuật toán Euclid mở rộng theo cách lặp.
Vì tránh được đệ quy, mã này sẽ chạy nhanh hơn bản đệ quy một chút.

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

Nếu nhìn kỹ các biến `a1` và `b1`, bạn sẽ thấy chúng nhận đúng các giá trị như trong phiên bản lặp của [thuật toán Euclid](euclid-algorithm.md#implementation) thông thường. Vậy ít nhất thuật toán sẽ tính đúng GCD.

Để thấy vì sao thuật toán tính đúng các hệ số, hãy để ý rằng các bất biến sau đúng tại mọi thời điểm (trước khi vòng lặp while bắt đầu và ở cuối mỗi lần lặp):

$$x \cdot a + y \cdot b = a_1$$

$$x_1 \cdot a + y_1 \cdot b = b_1$$

Ký hiệu các giá trị ở cuối một lần lặp bằng dấu phẩy trên ($'$), và giả sử $q = \frac{a_1}{b_1}$. Từ [thuật toán Euclid](euclid-algorithm.md), ta có:

$$a_1' = b_1$$

$$b_1' = a_1 - q \cdot b_1$$

<!-- vi:them -->
> **Ghi chú của người dịch:** $q$ ở đây phải hiểu là thương nguyên khi chia $a_1$ cho $b_1$, đúng như `a1 / b1` trong mã. Nếu $q$ là phân số $\frac{a_1}{b_1}$ thì $b_1'$ luôn bằng $0$.
<!-- /vi:them -->

Để bất biến thứ nhất được giữ, đẳng thức sau phải đúng:

$$x' \cdot a + y' \cdot b = a_1' = b_1$$

$$x' \cdot a + y' \cdot b = x_1 \cdot a + y_1 \cdot b$$

Tương tự, đối với bất biến thứ hai, đẳng thức sau phải đúng:

$$x_1' \cdot a + y_1' \cdot b = a_1 - q \cdot b_1$$

$$x_1' \cdot a + y_1' \cdot b = (x - q \cdot x_1) \cdot a + (y - q \cdot y_1) \cdot b$$

Bằng cách đối chiếu các hệ số của $a$ và $b$, ta suy ra được công thức cập nhật cho từng biến, bảo đảm các bất biến được duy trì trong suốt thuật toán.


Khi kết thúc, ta biết $a_1$ chứa GCD, nên $x \cdot a + y \cdot b = g$.
Nghĩa là ta đã tìm được các hệ số cần thiết.

Bạn thậm chí có thể tối ưu mã hơn nữa bằng cách bỏ các biến $a_1$ và $b_1$, và dùng lại luôn $a$ và $b$.
Tuy nhiên, nếu làm vậy, bạn sẽ không còn lập luận được về các bất biến nữa.

## Bài tập luyện tập { #practice-problems }

* [UVA - 10104 - Euclid Problem](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=1045)
* [GYM - (J) Once Upon A Time](http://codeforces.com/gym/100963)
* [UVA - 12775 - Gift Dilemma](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=4628)
