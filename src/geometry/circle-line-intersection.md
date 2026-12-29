---
tags:
  - Translated
e_maxx_link: circle_line_intersection
---

# Giao điểm đường tròn - đường thẳng { #circle-line-intersection }

Cho tọa độ tâm của một đường tròn và bán kính của nó, cùng phương trình của một đường thẳng, ta phải tìm các điểm giao.

## Lời giải { #solution }

Thay vì giải hệ hai phương trình, ta sẽ tiếp cận bài toán theo hình học. Cách này cho lời giải chính xác hơn xét về độ ổn định số học.

Không mất tính tổng quát, giả sử đường tròn có tâm tại gốc tọa độ. Nếu không đúng, ta tịnh tiến nó về đó và hiệu chỉnh hằng số $C$ trong phương trình đường thẳng. Vậy ta có đường tròn tâm $(0,0)$ bán kính $r$ và đường thẳng có phương trình $Ax+By+C=0$.

Trước hết, ta tìm điểm trên đường thẳng gần gốc tọa độ $(x_0, y_0)$ nhất. Thứ nhất, khoảng cách đó phải bằng

$$ d_0 = \frac{|C|}{\sqrt{A^2+B^2}} $$

Thứ hai, vì vectơ $(A, B)$ vuông góc với đường thẳng, tọa độ của điểm phải tỉ lệ với tọa độ của vectơ này. Vì ta đã biết khoảng cách từ điểm đó đến gốc tọa độ, ta chỉ cần co giãn vectơ $(A, B)$ về độ dài này, và sẽ được:

$$\begin{align}
x_0 &= - \frac{AC}{A^2 + B^2} \\
y_0 &= - \frac{BC}{A^2 + B^2} 
\end{align}$$

Dấu trừ không hiển nhiên lắm, nhưng có thể dễ dàng kiểm tra bằng cách thay $x_0$ và $y_0$ vào phương trình đường thẳng.

Đến đây ta có thể xác định số điểm giao, thậm chí tìm được lời giải khi có một điểm hoặc không có điểm nào. Thật vậy, nếu khoảng cách từ $(x_0, y_0)$ đến gốc tọa độ $d_0$ lớn hơn bán kính $r$, đáp án là **không có điểm nào**. Nếu $d_0=r$, đáp án là **một điểm** $(x_0, y_0)$. Nếu $d_0<r$, có hai điểm giao, và bây giờ ta phải tìm tọa độ của chúng.

Vậy, ta biết điểm $(x_0, y_0)$ nằm trong đường tròn. Hai điểm giao, $(a_x, a_y)$ và $(b_x, b_y)$, phải thuộc đường thẳng $Ax+By+C=0$ và phải cách $(x_0, y_0)$ cùng một khoảng $d$, và khoảng cách này dễ tìm:

$$ d = \sqrt{r^2 - \frac{C^2}{A^2 + B^2}} $$

Lưu ý rằng vectơ $(-B, A)$ cùng phương với đường thẳng, nên ta có thể tìm các điểm cần tìm bằng cách cộng và trừ vectơ $(-B,A)$, đã co giãn về độ dài $d$, vào điểm $(x_0, y_0)$. 

Cuối cùng, phương trình của hai điểm giao là:

$$\begin{align}
m &= \sqrt{\frac{d^2}{A^2 + B^2}} \\
a_x &= x_0 + B \cdot m, a_y = y_0 - A \cdot m \\
b_x &= x_0 - B \cdot m, b_y = y_0 + A \cdot m
\end{align}$$

Nếu giải hệ phương trình ban đầu bằng phương pháp đại số, ta có thể nhận được đáp án ở dạng khác với sai số lớn hơn. Phương pháp hình học mô tả ở đây trực quan hơn và chính xác hơn.

## Cài đặt { #implementation }

Như đã nêu ở đầu bài, ta giả sử đường tròn có tâm tại gốc tọa độ, nên đầu vào của chương trình là bán kính $r$ của đường tròn và các tham số $A$, $B$, $C$ của phương trình đường thẳng.

```cpp
double r, a, b, c; // cho sẵn ở đầu vào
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

## Bài tập luyện tập { #practice-problems }

- [CODECHEF: ANDOOR](https://www.codechef.com/problems/ANDOOR)
