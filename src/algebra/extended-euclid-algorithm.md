---
tags:
  - Translated
e_maxx_link: extended_euclid_algorithm
---

# Thuật toán Euclid mở rộng (Extended Euclidean Algorithm) {: #extended-euclid-algorithm}

[Thuật toán Euclid](euclid-algorithm.md) chỉ tính ước chung lớn nhất (GCD) của hai số nguyên $a$ và $b$. Phiên bản mở rộng còn tìm các hệ số $x$ và $y$ để biểu diễn GCD dưới dạng tổ hợp tuyến tính:

$$a \cdot x + b \cdot y = \gcd(a, b)$$

Theo [đẳng thức Bézout](https://en.wikipedia.org/wiki/B%C3%A9zout%27s_identity), luôn tồn tại các hệ số như vậy. Ví dụ, $\gcd(55,80)=5$, và ta có thể viết $55\cdot 3+80\cdot(-2)=5$.

Một bài toán tổng quát hơn dựa trên thuật toán này được trình bày trong bài [Phương trình Diophantine tuyến tính](linear-diophantine-equation.md).

## Thuật toán (Algorithm) {: #algorithm}

Trong phần này, ký hiệu GCD của $a$ và $b$ là $g$.

Ta bắt đầu từ thuật toán Euclid thông thường. Thuật toán kết thúc khi $b=0$ và $a=g$. Ở trạng thái cuối này, các hệ số rất dễ xác định: $g\cdot 1+0\cdot 0=g$. Vì vậy, ta có thể bắt đầu với $(x,y)=(1,0)$ rồi lần ngược lại các lời gọi đệ quy.

Cần xác định cách các hệ số thay đổi khi thuật toán chuyển từ cặp $(a,b)$ sang $(b,a\bmod b)$. Giả sử ta đã tìm được cặp $(x_1,y_1)$ ứng với $(b,a\bmod b)$:

$$b \cdot x_1 + (a \bmod b) \cdot y_1 = g$$

Ta muốn tìm cặp $(x,y)$ ứng với $(a,b)$ sao cho:

$$a \cdot x + b \cdot y = g$$

Do:

$$a \bmod b = a - \left\lfloor \frac{a}{b} \right\rfloor \cdot b$$

Thay vào phương trình đầu tiên:

$$g = b \cdot x_1 + (a \bmod b) \cdot y_1 = b \cdot x_1 + \left(a - \left\lfloor \frac{a}{b} \right\rfloor \cdot b \right) \cdot y_1$$

Sắp xếp lại các hạng tử:

$$g = a \cdot y_1 + b \cdot \left( x_1 - y_1 \cdot \left\lfloor \frac{a}{b} \right\rfloor \right)$$

Từ đó suy ra công thức cập nhật:

$$\begin{cases}
x = y_1 \\
y = x_1 - y_1 \cdot \left\lfloor \frac{a}{b} \right\rfloor
\end{cases} $$

## Cài đặt (Implementation) {: #implementation}

```cpp title="extended_gcd"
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

Hàm đệ quy trả về GCD, đồng thời ghi các hệ số vào `x` và `y` thông qua tham chiếu. Cài đặt này cũng xử lý đúng các số nguyên âm, với điều kiện cách chia và lấy dư phù hợp với quy ước của ngôn ngữ lập trình.

## Phiên bản lặp (Iterative version) {: #iterative-version}

Ta cũng có thể triển khai thuật toán Euclid mở rộng bằng vòng lặp. Do không phải sử dụng đệ quy, phiên bản này có thể nhanh hơn một chút:

```cpp title="extended_gcd_iter"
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

Quan sát hai biến `a1` và `b1`: chúng nhận đúng các giá trị như trong phiên bản lặp của [thuật toán Euclid thông thường](euclid-algorithm.md#implementation). Vì vậy, thuật toán chắc chắn tính được GCD.

Để chứng minh các hệ số cũng chính xác, ta xét hai bất biến luôn đúng trước khi vòng lặp bắt đầu và ở cuối mỗi lần lặp:

$$x \cdot a + y \cdot b = a_1$$

$$x_1 \cdot a + y_1 \cdot b = b_1$$

Gọi các giá trị sau một lần lặp là giá trị có dấu phẩy ($'$), và đặt $q=\frac{a_1}{b_1}$. Theo thuật toán Euclid:

$$a_1' = b_1$$

$$b_1' = a_1 - q \cdot b_1$$

Để bất biến thứ nhất tiếp tục đúng, ta cần:

$$x' \cdot a + y' \cdot b = a_1' = b_1$$

$$x' \cdot a + y' \cdot b = x_1 \cdot a + y_1 \cdot b$$

Tương tự, bất biến thứ hai yêu cầu:

$$x_1' \cdot a + y_1' \cdot b = a_1 - q \cdot b_1$$

$$x_1' \cdot a + y_1' \cdot b = (x - q \cdot x_1) \cdot a + (y - q \cdot y_1) \cdot b$$

So sánh hệ số của $a$ và $b$ sẽ thu được các công thức cập nhật cho từng biến. Vì thế, hai bất biến được duy trì trong suốt quá trình chạy.

Khi vòng lặp kết thúc, `a1` chứa GCD, nên $x\cdot a+y\cdot b=g$. Đây chính là các hệ số cần tìm.

Có thể tối ưu mã hơn bằng cách loại bỏ `a1` và `b1`, rồi tái sử dụng trực tiếp `a` và `b`. Tuy nhiên, cách viết đó làm cho việc theo dõi và chứng minh các bất biến khó hơn.

## Bài tập luyện tập {: #practice-problems}

- [UVA - 10104 - Euclid Problem](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=1045)
- [GYM - (J) Once Upon A Time](http://codeforces.com/gym/100963)
- [UVA - 12775 - Gift Dilemma](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=4628)
