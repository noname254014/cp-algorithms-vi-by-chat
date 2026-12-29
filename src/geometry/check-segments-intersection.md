---
tags:
  - Translated
e_maxx_link: segments_intersection_checking
---

# Kiểm tra hai đoạn thẳng có cắt nhau { #check-if-two-segments-intersect }

Cho hai đoạn thẳng $(a, b)$ và $(c, d)$.
Ta phải kiểm tra xem chúng có cắt nhau không.
Đương nhiên, ta có thể tìm giao của chúng và kiểm tra xem giao có rỗng không, nhưng cách này không thực hiện được bằng số nguyên với các đoạn có tọa độ nguyên.
Cách tiếp cận mô tả ở đây có thể làm việc với số nguyên.

## Thuật toán { #algorithm }

Trước hết, xét trường hợp hai đoạn nằm trên cùng một đường thẳng.
Trong trường hợp này, chỉ cần kiểm tra xem hình chiếu của chúng trên $Ox$ và $Oy$ có giao nhau không.
Trong trường hợp còn lại, $a$ và $b$ không được nằm cùng một phía của đường thẳng $(c, d)$, và $c$ và $d$ không được nằm cùng một phía của đường thẳng $(a, b)$.
Điều này có thể kiểm tra bằng vài tích có hướng.

## Cài đặt { #implementation }

Thuật toán đã cho được cài đặt cho các điểm nguyên. Đương nhiên, có thể dễ dàng sửa để làm việc với kiểu double.

```{.cpp file=check-segments-inter}
struct pt {
    long long x, y;
    pt() {}
    pt(long long _x, long long _y) : x(_x), y(_y) {}
    pt operator-(const pt& p) const { return pt(x - p.x, y - p.y); }
    long long cross(const pt& p) const { return x * p.y - y * p.x; }
    long long cross(const pt& a, const pt& b) const { return (a - *this).cross(b - *this); }
};

int sgn(const long long& x) { return x >= 0 ? x ? 1 : 0 : -1; }

bool inter1(long long a, long long b, long long c, long long d) {
    if (a > b)
        swap(a, b);
    if (c > d)
        swap(c, d);
    return max(a, c) <= min(b, d);
}

bool check_inter(const pt& a, const pt& b, const pt& c, const pt& d) {
    if (c.cross(a, d) == 0 && c.cross(b, d) == 0)
        return inter1(a.x, b.x, c.x, d.x) && inter1(a.y, b.y, c.y, d.y);
    return sgn(a.cross(b, c)) != sgn(a.cross(b, d)) &&
           sgn(c.cross(d, a)) != sgn(c.cross(d, b));
}
```
## Bài tập luyện tập { #practice-problems }

* [CSES - Line Segment Intersection](https://cses.fi/problemset/task/2190)
