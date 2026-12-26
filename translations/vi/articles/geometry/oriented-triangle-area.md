---
tags:
  - Translated
e_maxx_link: oriented_area
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/geometry/oriented-triangle-area.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Diện tích có hướng của tam giác

Cho ba điểm $p_1$, $p_2$ và $p_3$, hãy tính diện tích có hướng (có dấu) của tam giác tạo bởi chúng. Dấu của diện tích được xác định như sau: hãy tưởng tượng bạn đang đứng trên mặt phẳng tại điểm $p_1$ và quay mặt về phía $p_2$. Bạn đi đến $p_2$ và nếu $p_3$ nằm bên phải bạn (khi đó ta nói ba vectơ xoay theo chiều “thuận kim đồng hồ”), dấu của diện tích là âm, ngược lại là dương. Nếu ba điểm thẳng hàng, diện tích bằng 0.

Sử dụng diện tích có dấu này, ta có thể vừa lấy được diện tích thông thường không dấu (bằng giá trị tuyệt đối của diện tích có dấu), vừa xác định được các điểm nằm theo chiều kim đồng hồ hay ngược chiều kim đồng hồ theo đúng thứ tự đã cho (điều này hữu ích, chẳng hạn, trong các thuật toán bao lồi).


## Cách tính
Ta có thể dùng tính chất rằng định thức của ma trận $2\times 2$ bằng diện tích có dấu của hình bình hành được căng bởi các vectơ cột (hoặc vectơ hàng) của ma trận.
Điều này tương tự định nghĩa của tích vectơ trong 2D (xem [Hình học cơ bản](basic-geometry.md)).
Chia diện tích này cho hai, ta được diện tích tam giác mà ta quan tâm.
Ta sẽ dùng $\vec{p_1p_2}$ và $\vec{p_2p_3}$ làm các vectơ cột và tính định thức $2\times 2$:

$$2S=\left|\begin{matrix}x_2-x_1 & x_3-x_2\\y_2-y_1 & y_3-y_2\end{matrix}\right|=(x_2-x_1)(y_3-y_2)-(x_3-x_2)(y_2-y_1)$$

## Cài đặt

```cpp
int signed_area_parallelogram(point2d p1, point2d p2, point2d p3) {
    return cross(p2 - p1, p3 - p2);
}

double triangle_area(point2d p1, point2d p2, point2d p3) {
    return abs(signed_area_parallelogram(p1, p2, p3)) / 2.0;
}

bool clockwise(point2d p1, point2d p2, point2d p3) {
    return signed_area_parallelogram(p1, p2, p3) < 0;
}

bool counter_clockwise(point2d p1, point2d p2, point2d p3) {
    return signed_area_parallelogram(p1, p2, p3) > 0;
}
```

## Bài tập
* [Codechef - Chef and Polygons](https://www.codechef.com/problems/CHEFPOLY)
