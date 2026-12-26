---
tags:
  - Translated
e_maxx_link: lines_intersection
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/geometry/lines-intersection.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Điểm giao của các đường thẳng

Cho hai đường thẳng, được mô tả bởi các phương trình $a_1 x + b_1 y + c_1 = 0$ và $a_2 x + b_2 y + c_2 = 0$.
Ta phải tìm điểm giao của hai đường thẳng, hoặc xác định rằng hai đường thẳng song song.

## Cách giải

Nếu hai đường thẳng không song song, chúng sẽ cắt nhau.
Để tìm điểm giao của chúng, ta cần giải hệ phương trình tuyến tính sau:

$$\begin{cases} a_1 x + b_1 y + c_1 = 0 \\
a_2 x + b_2 y + c_2 = 0
\end{cases}$$

Sử dụng quy tắc Cramer, ta có thể viết ngay nghiệm của hệ, điều này sẽ cho ta điểm giao cần tìm của hai đường thẳng:

$$x = - \frac{\begin{vmatrix}c_1 & b_1 \\ c_2 & b_2\end{vmatrix}}{\begin{vmatrix}a_1 & b_1 \\ a_2 & b_2\end{vmatrix} } = - \frac{c_1 b_2 - c_2 b_1}{a_1 b_2 - a_2 b_1},$$

$$y = - \frac{\begin{vmatrix}a_1 & c_1 \\ a_2 & c_2\end{vmatrix}}{\begin{vmatrix}a_1 & b_1 \\ a_2 & b_2\end{vmatrix}} = - \frac{a_1 c_2 - a_2 c_1}{a_1 b_2 - a_2 b_1}.$$

Nếu mẫu số bằng $0$, tức là

$$\begin{vmatrix}a_1 & b_1 \\ a_2 & b_2\end{vmatrix} = a_1 b_2 - a_2 b_1 = 0 $$

thì hoặc hệ không có nghiệm (hai đường thẳng song song và khác nhau), hoặc có vô số nghiệm (hai đường thẳng trùng nhau).
Nếu ta cần phân biệt hai trường hợp này, ta phải kiểm tra xem các hệ số $c$ có tỉ lệ thuận với cùng tỉ số như các hệ số $a$ và $b$ hay không.
Để làm điều đó, ta chỉ cần tính các định thức sau, và nếu cả hai đều bằng $0$ thì hai đường thẳng trùng nhau:

$$\begin{vmatrix}a_1 & c_1 \\ a_2 & c_2\end{vmatrix}, \begin{vmatrix}b_1 & c_1 \\ b_2 & c_2\end{vmatrix} $$

Lưu ý, một cách tiếp cận khác để tính điểm giao được giải thích trong bài [Hình học cơ bản](basic-geometry.md).

## Cài đặt

```{.cpp file=line_intersection}
struct pt {
    double x, y;
};

struct line {
    double a, b, c;
};

const double EPS = 1e-9;

double det(double a, double b, double c, double d) {
    return a*d - b*c;
}

bool intersect(line m, line n, pt & res) {
    double zn = det(m.a, m.b, n.a, n.b);
    if (abs(zn) < EPS)
        return false;
    res.x = -det(m.c, m.b, n.c, n.b) / zn;
    res.y = -det(m.a, m.c, n.a, n.c) / zn;
    return true;
}

bool parallel(line m, line n) {
    return abs(det(m.a, m.b, n.a, n.b)) < EPS;
}

bool equivalent(line m, line n) {
    return abs(det(m.a, m.b, n.a, n.b)) < EPS
        && abs(det(m.a, m.c, n.a, n.c)) < EPS
        && abs(det(m.b, m.c, n.b, n.c)) < EPS;
}
```
