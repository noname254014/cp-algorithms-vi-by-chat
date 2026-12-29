---
title: Tính diện tích đa giác đơn trong O(N)
tags:
  - Translated
e_maxx_link: polygon_area
---

# Tìm diện tích đa giác đơn trong $O(N)$ { #finding-area-of-simple-polygon-in-on }

Cho một đa giác đơn (tức là không tự cắt nhau, không nhất thiết phải lồi). Ta phải tính diện tích của nó khi biết các đỉnh.

## Cách 1 { #method-1 }

Cách này dễ thực hiện nếu ta duyệt qua tất cả các cạnh và cộng diện tích các hình thang giới hạn bởi mỗi cạnh và trục x. Diện tích phải được lấy kèm dấu để phần diện tích thừa bị triệt tiêu. Vì vậy, công thức như sau:

$$A = \sum_{(p,q)\in \text{edges}} \frac{(p_x - q_x) \cdot (p_y + q_y)}{2}$$

Mã:

```cpp
double area(const vector<point>& fig) {
    double res = 0;
    for (unsigned i = 0; i < fig.size(); i++) {
        point p = i ? fig[i - 1] : fig.back();
        point q = fig[i];
        res += (p.x - q.x) * (p.y + q.y);
    }
    return fabs(res) / 2;
}
```

## Cách 2 { #method-2 }
Ta có thể chọn một điểm $O$ tùy ý, duyệt qua tất cả các cạnh và cộng diện tích có hướng của tam giác tạo bởi cạnh đó và điểm $O$. Lại một lần nữa, nhờ dấu của diện tích, phần diện tích thừa sẽ bị triệt tiêu.

Cách này tốt hơn vì có thể khái quát hóa cho các trường hợp phức tạp hơn (chẳng hạn khi một số cạnh là cung tròn thay vì đoạn thẳng)
