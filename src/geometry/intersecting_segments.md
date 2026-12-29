---
tags:
  - Translated
e_maxx_link: intersecting_segments
---

# Tìm cặp đoạn thẳng giao nhau { #search-for-a-pair-of-intersecting-segments }

Cho $n$ đoạn thẳng trên mặt phẳng. Yêu cầu kiểm tra xem có ít nhất hai đoạn thẳng trong số đó giao nhau hay không.
Nếu câu trả lời là có, thì in ra cặp đoạn thẳng giao nhau này; chỉ cần chọn một cặp bất kỳ trong số nhiều đáp án.

Lời giải ngây thơ là lặp qua tất cả các cặp đoạn thẳng trong $O(n^2)$ và kiểm tra từng cặp xem chúng có giao nhau hay không. Bài viết này mô tả một thuật toán có thời gian chạy $O(n \log n)$, dựa trên **thuật toán đường quét**.

## Thuật toán { #algorithm }

Hãy tưởng tượng một đường thẳng đứng $x = -\infty$ và bắt đầu di chuyển đường thẳng này sang phải.
Trong quá trình di chuyển, đường thẳng này sẽ gặp các đoạn thẳng, và tại mỗi thời điểm một đoạn thẳng cắt đường thẳng của ta, nó cắt chính xác tại một điểm (ta sẽ giả sử không có đoạn thẳng đứng nào).

<div style="text-align: center;">
  <img src="sweep_line_1.png" alt="đường quét và giao điểm với đoạn thẳng">
</div>

Do đó, đối với mỗi đoạn thẳng, tại một thời điểm nào đó, điểm của nó sẽ xuất hiện trên đường quét, sau đó khi đường thẳng di chuyển, điểm này sẽ di chuyển, và cuối cùng, tại một thời điểm nào đó, đoạn thẳng sẽ biến mất khỏi đường thẳng.

Ta quan tâm đến **thứ tự tương đối của các đoạn thẳng** dọc theo chiều dọc.
Cụ thể, ta sẽ lưu trữ một danh sách các đoạn thẳng cắt đường quét tại một thời điểm cho trước, trong đó các đoạn thẳng sẽ được sắp xếp theo tọa độ $y$ của chúng trên đường quét.

<div style="text-align: center;">
  <img src="sweep_line_2.png" alt="thứ tự tương đối của các đoạn thẳng qua đường quét">
</div>

Thứ tự này thú vị vì các đoạn thẳng giao nhau sẽ có cùng tọa độ $y$ ít nhất tại một thời điểm:

<div style="text-align: center;">
  <img src="sweep_line_3.png" alt="điểm giao có cùng tọa độ y">
</div>

Ta phát biểu các khẳng định then chốt:

  - Để tìm một cặp giao nhau, chỉ cần xét **các đoạn thẳng kề nhau** tại mỗi vị trí cố định của đường quét.
  - Chỉ cần xét đường quét không phải ở mọi vị trí thực có thể $(-\infty \ldots +\infty)$, mà **chỉ ở những vị trí khi các đoạn thẳng mới xuất hiện hoặc các đoạn cũ biến mất**. Nói cách khác, chỉ cần giới hạn mình vào các vị trí bằng hoành độ của các điểm đầu mút của các đoạn thẳng.
  - Khi một đoạn thẳng mới xuất hiện, chỉ cần **chèn** nó vào vị trí mong muốn trong danh sách thu được cho đường quét trước đó. Ta chỉ cần kiểm tra giao nhau của **đoạn thẳng vừa thêm với các hàng xóm liền kề của nó trong danh sách ở trên và ở dưới**.
  - Nếu đoạn thẳng biến mất, chỉ cần **xóa** nó khỏi danh sách hiện tại. Sau đó, cần **kiểm tra giao nhau của các hàng xóm trên và dưới trong danh sách**.
  - Không tồn tại các thay đổi khác trong dãy các đoạn thẳng trong danh sách, ngoài những thay đổi đã mô tả. Không cần kiểm tra giao nhau nào khác.

Để hiểu tính đúng đắn của các khẳng định này, các nhận xét sau là đủ:

  - Hai đoạn thẳng rời nhau không bao giờ thay đổi **thứ tự tương đối** của chúng.<br>
    Thực tế, nếu một đoạn thẳng trước đó cao hơn đoạn kia, rồi sau đó trở nên thấp hơn, thì giữa hai thời điểm này đã có một điểm giao của hai đoạn thẳng đó.
  - Hai đoạn thẳng không giao nhau cũng không thể có cùng tọa độ $y$.
  - Từ đó suy ra rằng tại thời điểm đoạn thẳng xuất hiện, ta có thể tìm vị trí cho đoạn thẳng này trong hàng đợi, và ta sẽ không phải sắp xếp lại đoạn thẳng này trong hàng đợi nữa: **thứ tự của nó so với các đoạn thẳng khác trong hàng đợi sẽ không thay đổi**.
  - Hai đoạn thẳng giao nhau, tại thời điểm giao nhau của chúng, sẽ là hàng xóm của nhau trong hàng đợi.
  - Do đó, để tìm các cặp đoạn thẳng giao nhau, chỉ cần kiểm tra giao nhau của tất cả và chỉ những cặp đoạn thẳng mà tại một thời điểm nào đó trong quá trình di chuyển của đường quét ít nhất một lần là hàng xóm của nhau. <br>
    Dễ nhận thấy rằng chỉ cần kiểm tra đoạn thẳng vừa thêm với các hàng xóm trên và dưới của nó, cũng như khi xóa đoạn thẳng — các hàng xóm trên và dưới của nó (mà sau khi xóa sẽ trở thành hàng xóm của nhau).<br>
  - Cần lưu ý rằng tại một vị trí cố định của đường quét, ta phải **đầu tiên thêm tất cả các đoạn thẳng** bắt đầu tại tọa độ x này, và chỉ **sau đó xóa tất cả các đoạn thẳng** kết thúc tại đây.<br>
    Như vậy, ta không bỏ sót giao điểm của các đoạn thẳng tại đỉnh: tức là các trường hợp khi hai đoạn thẳng có một đỉnh chung.
  - Lưu ý rằng các **đoạn thẳng đứng** thực tế không ảnh hưởng đến tính đúng đắn của thuật toán.<br>
    Các đoạn thẳng này được phân biệt bởi thực tế chúng xuất hiện và biến mất cùng một lúc. Tuy nhiên, do nhận xét trước đó, ta biết rằng tất cả các đoạn thẳng sẽ được thêm vào hàng đợi trước, và chỉ sau đó chúng mới bị xóa. Do đó, nếu đoạn thẳng đứng giao với một đoạn thẳng khác được mở tại thời điểm đó (kể cả đoạn đứng), nó sẽ được phát hiện.<br>
    **Đặt các đoạn thẳng đứng ở vị trí nào trong hàng đợi?** Suy cho cùng, một đoạn thẳng đứng không có một tọa độ $y$ cụ thể duy nhất, nó trải dài trên toàn bộ một đoạn theo tọa độ $y$. Tuy nhiên, dễ hiểu rằng có thể lấy bất kỳ tọa độ nào từ đoạn này làm tọa độ $y$.

Như vậy, toàn bộ thuật toán sẽ thực hiện không quá $2n$ phép kiểm tra giao nhau của một cặp đoạn thẳng, và sẽ thực hiện $O(n)$ phép toán với hàng đợi các đoạn thẳng ($O(1)$ phép toán tại thời điểm xuất hiện và biến mất của mỗi đoạn thẳng).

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

Hàm chính ở đây là `solve()`, trả về các đoạn thẳng giao nhau nếu tồn tại, hoặc $(-1, -1)$ nếu không có giao nhau.

Việc kiểm tra giao nhau của hai đoạn thẳng được thực hiện bởi hàm `intersect ()`, sử dụng một **thuật toán dựa trên diện tích có hướng của tam giác**.

Hàng đợi các đoạn thẳng là biến toàn cục `s`, một `set<event>`. Các iterator chỉ định vị trí của mỗi đoạn thẳng trong hàng đợi (để xóa các đoạn thẳng khỏi hàng đợi một cách thuận tiện) được lưu trong mảng toàn cục `where`.

Hai hàm phụ trợ `prev()` và `next()` cũng được giới thiệu, trả về các iterator đến các phần tử trước và sau (hoặc `end()`, nếu không tồn tại).

Hằng số `EPS` biểu thị sai số khi so sánh hai số thực (nó chủ yếu được sử dụng khi kiểm tra hai đoạn thẳng có giao nhau hay không).

## Các bài tập { #problems }
 * [TIMUS 1469 No Smoking!](https://acm.timus.ru/problem.aspx?space=1&num=1469)
