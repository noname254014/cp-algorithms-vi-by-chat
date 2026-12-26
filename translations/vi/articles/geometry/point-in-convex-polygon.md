---
title: Kiểm tra điểm có thuộc đa giác lồi trong $O(\log N)$
tags:
  - Translated
e_maxx_link: pt_in_polygon
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/geometry/point-in-convex-polygon.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Kiểm tra điểm có thuộc đa giác lồi trong $O(\log N)$

Xét bài toán sau: cho một đa giác lồi có các đỉnh nguyên và rất nhiều truy vấn.
Mỗi truy vấn là một điểm, mà ta phải xác định nó nằm bên trong hay trên biên của đa giác hay không.
Giả sử đa giác được sắp xếp theo chiều ngược kim đồng hồ. Ta sẽ trả lời mỗi truy vấn trong $O(\log n)$ một cách trực tuyến.

## Thuật toán
Hãy chọn điểm có tọa độ x nhỏ nhất. Nếu có nhiều điểm như vậy, ta chọn điểm có tọa độ y nhỏ nhất. Ký hiệu nó là $p_0$.
Bây giờ tất cả các điểm khác $p_1,\dots,p_n$ của đa giác được sắp xếp theo góc cực của chúng tính từ điểm đã chọn (vì đa giác được sắp xếp theo chiều ngược kim đồng hồ).

Nếu điểm thuộc đa giác, nó thuộc một tam giác nào đó $p_0, p_i, p_{i + 1}$ (có thể nhiều hơn một nếu nó nằm trên biên của các tam giác).
Xét tam giác $p_0, p_i, p_{i + 1}$ sao cho $p$ thuộc tam giác này và $i$ là lớn nhất trong số tất cả các tam giác như vậy.

Có một trường hợp đặc biệt. $p$ nằm trên đoạn $(p_0, p_1)$. Trường hợp này ta sẽ kiểm tra riêng.
Ngược lại, tất cả các điểm $p_j$ với $j \le i$ nằm theo chiều ngược kim đồng hồ tính từ $p$ với tâm $p_0$, và tất cả các điểm khác thì không.
Điều này nghĩa là ta có thể áp dụng tìm kiếm nhị phân cho điểm $p_i$, sao cho $p_i$ không nằm theo chiều ngược kim đồng hồ tính từ $p$ với tâm $p_0$, và $i$ là lớn nhất trong số tất cả các điểm như vậy.
Và sau đó ta kiểm tra xem điểm có thực sự nằm trong tam giác đã xác định không.

Dấu của $(a - c) \times (b - c)$ sẽ cho ta biết điểm $a$ nằm theo chiều kim đồng hồ hay ngược chiều kim đồng hồ tính từ điểm $b$ với tâm là điểm $c$.
Nếu $(a - c) \times (b - c) > 0$, thì điểm $a$ nằm bên phải của vectơ đi từ $c$ đến $b$, nghĩa là theo chiều kim đồng hồ tính từ $b$ với tâm $c$.
Và nếu $(a - c) \times (b - c) < 0$, thì điểm nằm bên trái, tức ngược chiều kim đồng hồ.
Nếu nó bằng 0, thì điểm $a$ nằm chính xác trên đường thẳng đi qua các điểm $b$ và $c$.

Quay lại thuật toán:
Xét một điểm truy vấn $p$.
Trước tiên, ta phải kiểm tra xem điểm có nằm giữa $p_1$ và $p_n$ không.
Nếu không, ta đã biết nó không thể là một phần của đa giác.
Điều này có thể thực hiện bằng cách kiểm tra xem tích vect có hướng $(p_1 - p_0)\times(p - p_0)$ có bằng 0 hoặc có cùng dấu với $(p_1 - p_0)\times(p_n - p_0)$, và $(p_n - p_0)\times(p - p_0)$ có bằng 0 hoặc có cùng dấu với $(p_n - p_0)\times(p_1 - p_0)$.
Sau đó ta xử lý trường hợp đặc biệt khi $p$ là một phần của đường thẳng $(p_0, p_1)$.
Và sau đó ta có thể tìm kiếm nhị phân điểm cuối cùng trong $p_1,\dots p_n$ không nằm theo chiều ngược kim đồng hồ tính từ $p$ với tâm $p_0$.
Với một điểm đơn $p_i$, điều kiện này có thể kiểm tra bằng cách kiểm tra $(p_i - p_0)\times(p - p_0) \le 0$. Sau khi tìm được điểm $p_i$ như vậy, ta phải kiểm tra xem $p$ có nằm trong tam giác $p_0, p_i, p_{i + 1}$ không.
Để kiểm tra xem nó có thuộc tam giác không, ta có thể đơn giản kiểm tra $|(p_i - p_0)\times(p_{i + 1} - p_0)| = |(p_0 - p)\times(p_i - p)| + |(p_i - p)\times(p_{i + 1} - p)| + |(p_{i + 1} - p)\times(p_0 - p)|$.
Điều này kiểm tra xem diện tích của tam giác $p_0, p_i, p_{i+1}$ có đúng bằng tổng các diện tích của tam giác $p_0, p_i, p$, tam giác $p_0, p, p_{i+1}$ và tam giác $p_i, p_{i+1}, p$ hay không.
Nếu $p$ nằm ngoài, thì tổng của ba tam giác đó sẽ lớn hơn diện tích của tam giác.
Nếu nó nằm trong, thì sẽ bằng nhau.

## Cài đặt

Hàm `prepare` sẽ đảm bảo điểm nhỏ nhất theo thứ tự từ điển (giá trị x nhỏ nhất, và khi hòa thì giá trị y nhỏ nhất) sẽ là $p_0$, và tính các vectơ $p_i - p_0$.
Sau đó hàm `pointInConvexPolygon` tính kết quả của một truy vấn.
Ta lưu thêm điểm $p_0$ và tịnh tiến tất cả các điểm được truy vấn tương đối so với nó để tính khoảng cách đúng, vì vectơ không có điểm đầu.
Bằng cách tịnh tiến các điểm truy vấn, ta có thể giả sử tất cả các vectơ bắt đầu tại gốc $(0, 0)$, và đơn giản hóa các tính toán về khoảng cách và độ dài.

```{.cpp file=points_in_convex_polygon}
struct pt {
    long long x, y;
    pt() {}
    pt(long long _x, long long _y) : x(_x), y(_y) {}
    pt operator+(const pt &p) const { return pt(x + p.x, y + p.y); }
    pt operator-(const pt &p) const { return pt(x - p.x, y - p.y); }
    long long cross(const pt &p) const { return x * p.y - y * p.x; }
    long long dot(const pt &p) const { return x * p.x + y * p.y; }
    long long cross(const pt &a, const pt &b) const { return (a - *this).cross(b - *this); }
    long long dot(const pt &a, const pt &b) const { return (a - *this).dot(b - *this); }
    long long sqrLen() const { return this->dot(*this); }
};

bool lexComp(const pt &l, const pt &r) {
    return l.x < r.x || (l.x == r.x && l.y < r.y);
}

int sgn(long long val) { return val > 0 ? 1 : (val == 0 ? 0 : -1); }

vector<pt> seq;
pt translation;
int n;

bool pointInTriangle(pt a, pt b, pt c, pt point) {
    long long s1 = abs(a.cross(b, c));
    long long s2 = abs(point.cross(a, b)) + abs(point.cross(b, c)) + abs(point.cross(c, a));
    return s1 == s2;
}

void prepare(vector<pt> &points) {
    n = points.size();
    int pos = 0;
    for (int i = 1; i < n; i++) {
        if (lexComp(points[i], points[pos]))
            pos = i;
    }
    rotate(points.begin(), points.begin() + pos, points.end());

    n--;
    seq.resize(n);
    for (int i = 0; i < n; i++)
        seq[i] = points[i + 1] - points[0];
    translation = points[0];
}

bool pointInConvexPolygon(pt point) {
    point = point - translation;
    if (seq[0].cross(point) != 0 &&
            sgn(seq[0].cross(point)) != sgn(seq[0].cross(seq[n - 1])))
        return false;
    if (seq[n - 1].cross(point) != 0 &&
            sgn(seq[n - 1].cross(point)) != sgn(seq[n - 1].cross(seq[0])))
        return false;

    if (seq[0].cross(point) == 0)
        return seq[0].sqrLen() >= point.sqrLen();

    int l = 0, r = n - 1;
    while (r - l > 1) {
        int mid = (l + r) / 2;
        int pos = mid;
        if (seq[pos].cross(point) >= 0)
            l = mid;
        else
            r = mid;
    }
    int pos = l;
    return pointInTriangle(seq[pos], seq[pos + 1], pt(0, 0), point);
}
```

## Bài tập
* [SGU253 Theodore Roosevelt](https://codeforces.com/problemsets/acmsguru/problem/99999/253)
* [Codeforces 55E Very simple problem](https://codeforces.com/contest/55/problem/E)
* [Codeforces 166B Polygons](https://codeforces.com/problemset/problem/166/B)
