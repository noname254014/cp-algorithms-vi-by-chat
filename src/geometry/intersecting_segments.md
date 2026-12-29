---
tags:
  - Translated
e_maxx_link: intersecting_segments
---

# Tìm một cặp đoạn thẳng cắt nhau { #search-for-a-pair-of-intersecting-segments }

Cho $n$ đoạn thẳng trên mặt phẳng. Yêu cầu kiểm tra xem có ít nhất hai đoạn trong số đó cắt nhau hay không.
Nếu đáp án là có, hãy in ra cặp đoạn thẳng cắt nhau đó; chỉ cần chọn bất kỳ cặp nào trong số các đáp án.

Thuật toán giải ngây thơ là duyệt qua tất cả các cặp đoạn thẳng trong $O(n^2)$ và kiểm tra từng cặp xem chúng có cắt nhau hay không. Bài viết này mô tả một thuật toán có thời gian chạy $O(n \log n)$, dựa trên **thuật toán đường quét**.

## Thuật toán { #algorithm }

Hãy tưởng tượng một đường thẳng đứng $x = -\infty$ và bắt đầu dịch chuyển đường này sang phải.
Trong quá trình dịch chuyển, đường này sẽ gặp các đoạn thẳng, và tại mỗi thời điểm một đoạn thẳng cắt đường quét của ta thì nó cắt đúng một điểm (ta sẽ giả sử không có đoạn thẳng đứng nào).

<div style="text-align: center;">
  <img src="sweep_line_1.png" alt="sweep line and line segment intersection">
</div>

Như vậy, với mỗi đoạn thẳng, tại một thời điểm nào đó, một điểm của nó sẽ xuất hiện trên đường quét, rồi theo chuyển động của đường, điểm này sẽ di chuyển, và cuối cùng, tại một thời điểm nào đó, đoạn thẳng sẽ biến mất khỏi đường.

Ta quan tâm đến **thứ tự tương đối của các đoạn thẳng** dọc theo phương đứng.
Cụ thể, ta sẽ lưu một danh sách các đoạn thẳng cắt đường quét tại một thời điểm cho trước, trong đó các đoạn thẳng được sắp xếp theo tọa độ $y$ của chúng trên đường quét.

<div style="text-align: center;">
  <img src="sweep_line_2.png" alt="relative order of the segments across sweep line">
</div>

Thứ tự này thú vị vì các đoạn thẳng cắt nhau sẽ có cùng tọa độ $y$ ít nhất tại một thời điểm:

<div style="text-align: center;">
  <img src="sweep_line_3.png" alt="intersection point having same y-coordinate">
</div>

Ta phát biểu các khẳng định then chốt:

  - Để tìm một cặp cắt nhau, chỉ cần xét **các đoạn thẳng kề nhau** tại mỗi vị trí cố định của đường quét.
  - Chỉ cần xét đường quét không ở mọi vị trí thực có thể $(-\infty \ldots +\infty)$, mà **chỉ ở những vị trí khi các đoạn thẳng mới xuất hiện hoặc các đoạn cũ biến mất**. Nói cách khác, chỉ cần giới hạn ở các vị trí bằng hoành độ của các điểm đầu mút của các đoạn thẳng.
  - Khi một đoạn thẳng mới xuất hiện, chỉ cần **chèn** nó vào vị trí mong muốn trong danh sách thu được cho đường quét trước đó. Ta chỉ cần kiểm tra giao điểm của **đoạn được thêm với các hàng xóm ngay trên và ngay dưới nó trong danh sách**.
  - Nếu đoạn thẳng biến mất, chỉ cần **xóa** nó khỏi danh sách hiện tại. Sau đó, cần **kiểm tra giao điểm giữa hai hàng xóm trên và dưới trong danh sách**.
  - Không tồn tại các thay đổi khác trong dãy đoạn thẳng trong danh sách ngoài những thay đổi đã mô tả. Không cần kiểm tra giao điểm nào khác.

Để hiểu tính đúng đắn của các khẳng định này, các nhận xét sau là đủ:

  - Hai đoạn thẳng rời nhau không bao giờ thay đổi **thứ tự tương đối** của chúng.<br>
    Thực tế, nếu một đoạn trước đó ở trên đoạn kia, rồi sau đó lại ở dưới, thì giữa hai thời điểm đó hai đoạn này đã cắt nhau.
  - Hai đoạn thẳng không cắt nhau cũng không thể có cùng tọa độ $y$.
  - Từ đó suy ra rằng tại thời điểm đoạn thẳng xuất hiện, ta có thể tìm vị trí cho đoạn này trong hàng đợi, và sẽ không phải sắp xếp lại nó trong hàng đợi nữa: **thứ tự của nó so với các đoạn khác trong hàng đợi sẽ không đổi**.
  - Hai đoạn thẳng cắt nhau tại thời điểm điểm giao của chúng sẽ là hàng xóm của nhau trong hàng đợi.
  - Do đó, để tìm các cặp đoạn thẳng cắt nhau, chỉ cần kiểm tra giao điểm của tất cả và chỉ những cặp đoạn thẳng mà trong quá trình dịch chuyển của đường quét, chúng ít nhất một lần là hàng xóm của nhau. <br>
    Dễ nhận thấy rằng chỉ cần kiểm tra đoạn được thêm với các hàng xóm trên và dưới của nó, cũng như khi xóa đoạn — với các hàng xóm trên và dưới của nó (vốn sau khi xóa sẽ trở thành hàng xóm của nhau).<br>
  - Cần lưu ý rằng tại một vị trí cố định của đường quét, ta phải **thêm tất cả các đoạn thẳng** bắt đầu tại tọa độ x này trước, và chỉ **sau đó xóa tất cả các đoạn thẳng** kết thúc tại đây.<br>
    Nhờ vậy, ta không bỏ sót giao điểm của các đoạn thẳng tại đỉnh: tức là những trường hợp hai đoạn thẳng có chung một đỉnh.
  - Lưu ý rằng các **đoạn thẳng đứng** thực ra không ảnh hưởng đến tính đúng đắn của thuật toán.<br>
    Các đoạn này đặc biệt ở chỗ chúng xuất hiện và biến mất cùng một lúc. Tuy nhiên, nhờ nhận xét trước, ta biết rằng tất cả các đoạn sẽ được thêm vào hàng đợi trước, và chỉ sau đó chúng mới bị xóa. Vì vậy, nếu đoạn đứng cắt một đoạn khác nào đó đang mở tại thời điểm đó (kể cả đoạn đứng), điều đó sẽ được phát hiện.<br>
    **Đặt đoạn thẳng đứng ở đâu trong hàng đợi?** Suy cho cùng, một đoạn thẳng đứng không có một tọa độ $y$ cụ thể, nó trải dài trên cả một đoạn theo tọa độ $y$. Tuy nhiên, dễ hiểu rằng có thể lấy bất kỳ tọa độ nào trong đoạn đó làm tọa độ $y$.

Như vậy, toàn bộ thuật toán sẽ thực hiện không quá $2n$ lần kiểm tra giao điểm của một cặp đoạn thẳng, và thực hiện $O(n)$ thao tác với hàng đợi đoạn thẳng ($O(1)$ thao tác tại thời điểm xuất hiện và biến mất của mỗi đoạn thẳng).

**Hành vi tiệm cận cuối cùng của thuật toán** do đó là $O(n \log n)$.

## Cài đặt { #implementation }

Ta trình bày cài đặt đầy đủ của thuật toán đã mô tả:

```cpp
const double EPS = 1E-9;

struct pt {
    double x, y;
};

struct seg {
    pt p, q;
    int id;

    double get_y(double x) const {
        if (abs(p.x - q.x) < EPS)
            return p.y;
        return p.y + (q.y - p.y) * (x - p.x) / (q.x - p.x);
    }
};

bool intersect1d(double l1, double r1, double l2, double r2) {
    if (l1 > r1)
        swap(l1, r1);
    if (l2 > r2)
        swap(l2, r2);
    return max(l1, l2) <= min(r1, r2) + EPS;
}

int vec(const pt& a, const pt& b, const pt& c) {
    double s = (b.x - a.x) * (c.y - a.y) - (b.y - a.y) * (c.x - a.x);
    return abs(s) < EPS ? 0 : s > 0 ? +1 : -1;
}

bool intersect(const seg& a, const seg& b)
{
    return intersect1d(a.p.x, a.q.x, b.p.x, b.q.x) &&
           intersect1d(a.p.y, a.q.y, b.p.y, b.q.y) &&
           vec(a.p, a.q, b.p) * vec(a.p, a.q, b.q) <= 0 &&
           vec(b.p, b.q, a.p) * vec(b.p, b.q, a.q) <= 0;
}

bool operator<(const seg& a, const seg& b)
{
    double x = max(min(a.p.x, a.q.x), min(b.p.x, b.q.x));
    return a.get_y(x) < b.get_y(x) - EPS;
}

struct event {
    double x;
    int tp, id;

    event() {}
    event(double x, int tp, int id) : x(x), tp(tp), id(id) {}

    bool operator<(const event& e) const {
        if (abs(x - e.x) > EPS)
            return x < e.x;
        return tp > e.tp;
    }
};

set<seg> s;
vector<set<seg>::iterator> where;

set<seg>::iterator prev(set<seg>::iterator it) {
    return it == s.begin() ? s.end() : --it;
}

set<seg>::iterator next(set<seg>::iterator it) {
    return ++it;
}

pair<int, int> solve(const vector<seg>& a) {
    int n = (int)a.size();
    vector<event> e;
    for (int i = 0; i < n; ++i) {
        e.push_back(event(min(a[i].p.x, a[i].q.x), +1, i));
        e.push_back(event(max(a[i].p.x, a[i].q.x), -1, i));
    }
    sort(e.begin(), e.end());

    s.clear();
    where.resize(a.size());
    for (size_t i = 0; i < e.size(); ++i) {
        int id = e[i].id;
        if (e[i].tp == +1) {
            set<seg>::iterator nxt = s.lower_bound(a[id]), prv = prev(nxt);
            if (nxt != s.end() && intersect(*nxt, a[id]))
                return make_pair(nxt->id, id);
            if (prv != s.end() && intersect(*prv, a[id]))
                return make_pair(prv->id, id);
            where[id] = s.insert(nxt, a[id]);
        } else {
            set<seg>::iterator nxt = next(where[id]), prv = prev(where[id]);
            if (nxt != s.end() && prv != s.end() && intersect(*nxt, *prv))
                return make_pair(prv->id, nxt->id);
            s.erase(where[id]);
        }
    }

    return make_pair(-1, -1);
}
```

Hàm chính ở đây là `solve()`, hàm này trả về các đoạn thẳng cắt nhau nếu tồn tại, hoặc $(-1, -1)$ nếu không có giao điểm nào.

Việc kiểm tra giao điểm của hai đoạn thẳng được thực hiện bởi hàm `intersect ()`, dùng **thuật toán dựa trên diện tích có hướng của tam giác**.

Hàng đợi đoạn thẳng là biến toàn cục `s`, một `set<event>`. Các iterator chỉ vị trí của mỗi đoạn thẳng trong hàng đợi (để thuận tiện xóa đoạn khỏi hàng đợi) được lưu trong mảng toàn cục `where`.

Hai hàm phụ trợ `prev()` và `next()` cũng được giới thiệu, chúng trả về các iterator tới phần tử trước và phần tử sau (hoặc `end()` nếu không tồn tại).

Hằng số `EPS` biểu thị sai số khi so sánh hai số thực (chủ yếu được dùng khi kiểm tra hai đoạn thẳng có cắt nhau hay không).

## Bài toán { #problems }
 * [TIMUS 1469 No Smoking!](https://acm.timus.ru/problem.aspx?space=1&num=1469)
