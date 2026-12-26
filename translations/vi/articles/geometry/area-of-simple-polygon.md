---
title: Finding area of simple polygon in O(N)
tags:
  - Translated
e_maxx_link: polygon_area
---

> **B?n d?ch:** [B?i g?c](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/geometry/area-of-simple-polygon.md); gi?y ph?p [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Tìm diện tích đa giác đơn trong $O(N)$

Cho một đa giác đơn giản (tức là không tự giao nhau, không nhất thiết phải lồi). Cần phải tính diện tích của nó khi biết các đỉnh của nó.

## Cách 1

Điều này dễ thực hiện nếu chúng ta đi qua tất cả các cạnh và thêm các vùng hình thang được giới hạn bởi mỗi cạnh và trục x. Diện tích cần lấy có dấu hiệu để giảm bớt diện tích thừa. Do đó, công thức như sau:

$$A = \sum_{(p,q)\in \text{edges}} \frac{(p_x - q_x) \cdot (p_y + q_y)}{2}$$

Mã số:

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

## Cách 2
Chúng ta có thể chọn một điểm $O$ tùy ý, lặp qua tất cả các cạnh để thêm diện tích định hướng của tam giác được tạo bởi cạnh và điểm $O$. Một lần nữa, do dấu diện tích nên diện tích tăng thêm sẽ giảm đi.

Phương pháp này tốt hơn vì nó có thể được khái quát hóa cho các trường hợp phức tạp hơn (chẳng hạn như khi một số cạnh là cung tròn thay vì đường thẳng)
