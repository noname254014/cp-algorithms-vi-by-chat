---
tags:
  - Translated
e_maxx_link: segments_intersection
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/geometry/segments-intersection.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Tìm giao điểm của hai đoạn thẳng

Cho hai đoạn thẳng AB và CD, được mô tả bởi các cặp đầu mút của chúng. Mỗi đoạn có thể là một điểm đơn nếu hai đầu mút của nó trùng nhau.
Bạn phải tìm giao của các đoạn thẳng này, có thể là rỗng (nếu các đoạn không giao nhau), một điểm đơn, hoặc một đoạn (nếu các đoạn cho trước chồng lấn lên nhau).

## Cách giải

Ta có thể tìm điểm giao của các đoạn theo cùng cách như [giao điểm của các đường thẳng](lines-intersection.md):
tái dựng phương trình đường thẳng từ các đầu mút của đoạn và kiểm tra xem chúng có song song không.

Nếu các đường thẳng không song song, ta cần tìm điểm giao của chúng và kiểm tra xem nó có thuộc cả hai đoạn không
(để làm điều này chỉ cần kiểm tra điểm giao thuộc mỗi đoạn khi chiếu lên các trục X và Y).
Trong trường hợp này đáp án sẽ là “không giao” hoặc điểm giao đơn của hai đường thẳng.

Trường hợp các đường thẳng song song phức tạp hơn một chút (trường hợp một hoặc nhiều đoạn là điểm đơn cũng thuộc đây).
Trong trường hợp này ta cần kiểm tra cả hai đoạn thuộc cùng một đường thẳng.
Nếu không, đáp án là “không giao”.
Nếu có, đáp án là giao của các đoạn thuộc cùng một đường thẳng, được thu được bằng cách
sắp xếp các đầu mút của cả hai đoạn theo thứ tự tăng dần của một tọa độ nào đó và lấy đầu mút trái ngoài cùng bên phải và đầu mút phải trong cùng bên trái.

Nếu cả hai đoạn đều là điểm đơn, các điểm này phải trùng nhau, và nên thực hiện kiểm tra này riêng.

Ở đầu thuật toán, ta hãy thêm kiểm tra hộp bao — điều này cần thiết cho trường hợp khi các đoạn thuộc cùng một đường thẳng,
và (là một kiểm tra nhẹ) nó cho phép thuật toán chạy nhanh hơn trung bình trên các bài kiểm tra ngẫu nhiên.


## Cài đặt

Dưới đây là cài đặt, bao gồm tất cả các hàm phụ trợ cho việc xử lý đường thẳng và đoạn thẳng.

Hàm chính `intersect` trả về true nếu các đoạn có giao khác rỗng,
và lưu các đầu mút của đoạn giao vào các tham số `left` và `right`.
Nếu đáp án là một điểm đơn, các giá trị ghi vào `left` và `right` sẽ giống nhau.

```{.cpp file=segment_intersection}
const double EPS = 1E-9;

struct pt {
    double x, y;

    bool operator<(const pt& p) const
    {
        return x < p.x - EPS || (abs(x - p.x) < EPS && y < p.y - EPS);
    }
};

struct line {
    double a, b, c;

    line() {}
    line(pt p, pt q)
    {
        a = p.y - q.y;
        b = q.x - p.x;
        c = -a * p.x - b * p.y;
        norm();
    }

    void norm()
    {
        double z = sqrt(a * a + b * b);
        if (abs(z) > EPS)
            a /= z, b /= z, c /= z;
    }

    double dist(pt p) const { return a * p.x + b * p.y + c; }
};

double det(double a, double b, double c, double d)
{
    return a * d - b * c;
}

inline bool betw(double l, double r, double x)
{
    return min(l, r) <= x + EPS && x <= max(l, r) + EPS;
}

inline bool intersect_1d(double a, double b, double c, double d)
{
    if (a > b)
        swap(a, b);
    if (c > d)
        swap(c, d);
    return max(a, c) <= min(b, d) + EPS;
}

bool intersect(pt a, pt b, pt c, pt d, pt& left, pt& right)
{
    if (!intersect_1d(a.x, b.x, c.x, d.x) || !intersect_1d(a.y, b.y, c.y, d.y))
        return false;
    line m(a, b);
    line n(c, d);
    double zn = det(m.a, m.b, n.a, n.b);
    if (abs(zn) < EPS) {
        if (abs(m.dist(c)) > EPS || abs(n.dist(a)) > EPS)
            return false;
        if (b < a)
            swap(a, b);
        if (d < c)
            swap(c, d);
        left = max(a, c);
        right = min(b, d);
        return true;
    } else {
        left.x = right.x = -det(m.c, m.b, n.c, n.b) / zn;
        left.y = right.y = -det(m.a, m.c, n.a, n.c) / zn;
        return betw(a.x, b.x, left.x) && betw(a.y, b.y, left.y) &&
               betw(c.x, d.x, left.x) && betw(c.y, d.y, left.y);
    }
}
```
