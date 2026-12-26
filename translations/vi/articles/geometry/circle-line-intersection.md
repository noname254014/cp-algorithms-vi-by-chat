---
tags:
  - Translated
e_maxx_link: circle_line_intersection
---

> **B?n d?ch:** [B?i g?c](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/geometry/circle-line-intersection.md); gi?y ph?p [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Nút giao đường tròn

Cho tọa độ tâm của đường tròn và bán kính của nó cũng như phương trình của đường thẳng, bạn cần phải tìm các điểm giao nhau.

## Giải pháp

Thay vì giải hệ hai phương trình, chúng ta sẽ tiếp cận bài toán bằng hình học. Bằng cách này, chúng ta có được một giải pháp chính xác hơn từ quan điểm ổn định số.

Ta giả sử không mất tính tổng quát rằng đường tròn có tâm tại gốc tọa độ. Nếu không, chúng tôi dịch nó ở đó và sửa hằng số $C$ trong phương trình đường. Vì vậy, chúng ta có một đường tròn có tâm tại $(0,0)$ bán kính $r$ và một đường thẳng có phương trình $Ax+By+C=0$.

Hãy bắt đầu bằng cách tìm điểm trên đường gần gốc nhất $(x_0, y_0)$. Đầu tiên nó phải ở một khoảng cách

$$ d_0 = \frac{|C|}{\sqrt{A^2+B^2}} $$

Thứ hai, vì vectơ $(A, B)$ vuông góc với đường thẳng nên tọa độ của điểm phải tỷ lệ với tọa độ của vectơ này. Vì chúng ta biết khoảng cách từ điểm đến gốc tọa độ, nên chúng ta chỉ cần chia tỷ lệ vectơ $(A, B)$ theo độ dài này và chúng ta sẽ nhận được:

$$\begin{align}
x_0 &= - \frac{AC}{A^2 + B^2} \\
y_0 &= - \frac{BC}{A^2 + B^2} 
\end{align}$$

Dấu trừ không rõ ràng nhưng có thể dễ dàng xác minh bằng cách thay thế $x_0$ và $y_0$ vào phương trình đường thẳng.

Ở giai đoạn này, chúng ta có thể xác định số lượng giao điểm và thậm chí tìm ra giải pháp khi có một hoặc không có điểm nào. Thật vậy, nếu khoảng cách từ $(x_0, y_0)$ đến gốc $d_0$ lớn hơn bán kính $r$ thì câu trả lời là **không điểm**. Nếu $d_0=r$ thì câu trả lời là **một điểm** $(x_0, y_0)$. Nếu $d_0<r$, có hai điểm giao nhau và bây giờ chúng ta phải tìm tọa độ của chúng.

Vì vậy, chúng ta biết rằng điểm $(x_0, y_0)$ nằm bên trong đường tròn. Hai điểm giao nhau $(a_x, a_y)$ và $(b_x, b_y)$ phải thuộc đường $Ax+By+C=0$ và phải cách $d$ từ $(x_0, y_0)$ một khoảng cách như nhau và khoảng cách này rất dễ tìm:

$$ d = \sqrt{r^2 - \frac{C^2}{A^2 + B^2}} $$

Lưu ý rằng vectơ $(-B, A)$ thẳng hàng với đường thẳng và do đó chúng ta có thể tìm thấy các điểm được đề cập bằng cách cộng và trừ vectơ $(-B,A)$, được chia tỷ lệ theo độ dài $d$, đến điểm $(x_0, y_0)$.

Cuối cùng, phương trình của hai giao điểm là:

$$\begin{align}
m &= \sqrt{\frac{d^2}{A^2 + B^2}} \\
a_x &= x_0 + B \cdot m, a_y = y_0 - A \cdot m \\
b_x &= x_0 - B \cdot m, b_y = y_0 + A \cdot m
\end{align}$$

Nếu chúng ta giải hệ phương trình ban đầu bằng phương pháp đại số, chúng ta có thể sẽ nhận được câu trả lời ở dạng khác với sai số lớn hơn. Phương pháp hình học được mô tả ở đây trực quan hơn và chính xác hơn.

## Triển khai

Như đã chỉ ra ngay từ đầu, chúng ta giả sử rằng đường tròn có tâm ở gốc tọa độ và do đó đầu vào của chương trình là bán kính $r$ của đường tròn và các tham số $A$, $B$ và $C$ của phương trình đường thẳng.

```cpp
double r, a, b, c; // given as input
double x0 = -a*c/(a*a+b*b), y0 = -b*c/(a*a+b*b);
if (c*c > r*r*(a*a+b*b)+EPS)
    puts ("no points");
else if (abs (c*c - r*r*(a*a+b*b)) < EPS) {
    puts ("1 point");
    cout << x0 << ' ' << y0 << '\n';
}
else {
    double d = r*r - c*c/(a*a+b*b);
    double mult = sqrt (d / (a*a+b*b));
    double ax, ay, bx, by;
    ax = x0 + b * mult;
    bx = x0 - b * mult;
    ay = y0 - a * mult;
    by = y0 + a * mult;
    puts ("2 points");
    cout << ax << ' ' << ay << '\n' << bx << ' ' << by << '\n';
}
```

## Vấn đề thực hành

- [CODECHEF: ANDOOR](https://www.codechef.com/problems/ANDOOR)
