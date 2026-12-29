---
title: Định vị điểm trong O(log n)
tags:
  - Original
---
# Định vị điểm trong $O(log n)$ { #point-location-in-olog-n }

Xét bài toán sau: cho trước một [phân hoạch phẳng](https://en.wikipedia.org/wiki/Planar_straight-line_graph) không có đỉnh nào có bậc 1 hoặc bậc 0, cùng rất nhiều truy vấn.
Mỗi truy vấn là một điểm, và ta phải xác định điểm đó thuộc mặt nào của phân hoạch.
Ta sẽ trả lời mỗi truy vấn trong $O(\log n)$ theo kiểu ngoại tuyến.<br>
Bài toán này có thể phát sinh khi bạn cần định vị một số điểm trong sơ đồ Voronoi hoặc trong một đa giác đơn nào đó.

## Thuật toán { #algorithm }

Trước tiên, với mỗi điểm truy vấn $p\ (x_0, y_0)$, ta muốn tìm một cạnh sao cho: nếu điểm thuộc một cạnh nào đó thì điểm nằm trên cạnh ta tìm được; ngược lại, cạnh này phải cắt đường thẳng $x = x_0$ tại một điểm duy nhất $(x_0, y)$ với $y < y_0$, và $y$ này là lớn nhất trong tất cả các cạnh như vậy.
Hình sau minh họa cả hai trường hợp.

<div style="text-align: center;">
  <img src="point_location_goal.png" alt="Hình minh họa mục tiêu">
</div>

Ta sẽ giải bài này theo kiểu ngoại tuyến bằng thuật toán đường quét. Duyệt các tọa độ x của các điểm truy vấn và các đầu mút cạnh theo thứ tự tăng dần, đồng thời duy trì một tập hợp các cạnh $s$. Với mỗi tọa độ x, ta sẽ thêm sẵn một số sự kiện.

Các sự kiện có bốn loại: _add_ (thêm), _remove_ (xóa), _vertical_ (dọc), _get_ (lấy).
Với mỗi cạnh thẳng đứng (hai đầu mút có cùng tọa độ x), ta thêm một sự kiện _vertical_ cho tọa độ x tương ứng.
Với mỗi cạnh còn lại, ta thêm một sự kiện _add_ cho hoành độ nhỏ nhất của hai đầu mút và một sự kiện _remove_ cho hoành độ lớn nhất của hai đầu mút.
Cuối cùng, với mỗi điểm truy vấn ta thêm một sự kiện _get_ cho tọa độ x của nó.

Với mỗi tọa độ x, ta sắp xếp các sự kiện theo loại theo thứ tự (_vertical_, _get_, _remove_, _add_).
Hình sau cho thấy tất cả các sự kiện đã sắp xếp theo thứ tự cho mỗi tọa độ x.

<div style="text-align: center;">
  <img src="point_location_events.png" alt="Hình minh họa các sự kiện">
</div>

Trong quá trình đường quét, ta duy trì hai tập hợp.
Một tập $t$ chứa tất cả các cạnh không thẳng đứng, và một tập $vert$ dành riêng cho các cạnh thẳng đứng.
Ta sẽ xóa sạch tập $vert$ ở đầu mỗi lần xử lý một tọa độ x.

Bây giờ hãy xử lý các sự kiện cho một tọa độ x cố định.

 - Nếu nhận sự kiện _vertical_, ta đơn giản chèn tung độ nhỏ nhất của hai đầu mút cạnh tương ứng vào $vert$.
 - Nếu nhận sự kiện _remove_ hoặc _add_, ta xóa cạnh tương ứng khỏi $t$ hoặc thêm nó vào $t$.
 - Cuối cùng, với mỗi sự kiện _get_, ta phải kiểm tra xem điểm có nằm trên một cạnh thẳng đứng nào đó không bằng cách tìm kiếm nhị phân trong $vert$.
Nếu điểm không nằm trên cạnh thẳng đứng nào, ta phải tìm đáp án cho truy vấn này trong $t$.
Để làm việc đó, ta lại thực hiện tìm kiếm nhị phân.
Để xử lý một số trường hợp suy biến (ví dụ với tam giác $(0,~0)$, $(0,~2)$, $(1, 1)$ khi ta truy vấn điểm $(0,~0)$), ta phải trả lời lại tất cả các sự kiện _get_ sau khi đã xử lý hết sự kiện của tọa độ x này và chọn đáp án tốt hơn trong hai đáp án.

Bây giờ hãy chọn một comparator cho tập $t$.
Comparator này phải kiểm tra xem cạnh này có nằm phía trên cạnh kia hay không với mọi tọa độ x mà cả hai cùng bao phủ. Giả sử ta có hai cạnh $(a, b)$ và $(c, d)$. Khi đó comparator là (dạng mã giả):<br>

$val = sgn((b - a)\times(c - a)) + sgn((b - a)\times(d - a))$<br>
<b>nếu</b> $val \neq 0$<br>
<b>thì trả về</b> $val > 0$<br>
$val = sgn((d - c)\times(a - c)) + sgn((d - c)\times(b - c))$<br>
<b>trả về</b> $val < 0$<br>

Bây giờ với mỗi truy vấn, ta đã có cạnh tương ứng.
Làm sao tìm mặt?
Nếu ta không tìm được cạnh nào, nghĩa là điểm nằm ở mặt ngoài cùng.
Nếu điểm thuộc cạnh ta tìm được, mặt không duy nhất.
Ngược lại, có hai ứng viên — các mặt bị chặn bởi cạnh này.
Kiểm tra xem cái nào là đáp án thế nào? Lưu ý rằng cạnh không thẳng đứng.
Khi đó đáp án là mặt nằm phía trên cạnh này.
Hãy tìm mặt như vậy cho mỗi cạnh không thẳng đứng.
Xét một lần duyệt ngược chiều kim đồng hồ của mỗi mặt.
Nếu trong lần duyệt này ta tăng tọa độ x khi đi qua cạnh, thì mặt đó chính là mặt ta cần tìm cho cạnh này.

## Ghi chú { #notes }

Thực tế, với các cây bền, cách tiếp cận này có thể dùng để trả lời truy vấn trực tuyến.

## Cài đặt { #implementation }

Đoạn mã sau được cài đặt cho số nguyên, nhưng có thể dễ dàng sửa để chạy với số thực (bằng cách đổi các hàm so sánh và kiểu điểm).
Cài đặt này giả định rằng phân hoạch được lưu đúng trong một [DCEL](https://en.wikipedia.org/wiki/Doubly_connected_edge_list) và mặt ngoài cùng được đánh số $-1$.<br>
Với mỗi truy vấn, cặp $(1, i)$ được trả về nếu điểm nằm hoàn toàn trong mặt số $i$, và cặp $(0, i)$ được trả về nếu điểm nằm trên cạnh số $i$.

```{.cpp file=point-location}
typedef long long ll;

bool ge(const ll& a, const ll& b) { return a >= b; }
bool le(const ll& a, const ll& b) { return a <= b; }
bool eq(const ll& a, const ll& b) { return a == b; }
bool gt(const ll& a, const ll& b) { return a > b; }
bool lt(const ll& a, const ll& b) { return a < b; }
int sgn(const ll& x) { return le(x, 0) ? eq(x, 0) ? 0 : -1 : 1; }

struct pt {
    ll x, y;
    pt() {}
    pt(ll _x, ll _y) : x(_x), y(_y) {}
    pt operator-(const pt& a) const { return pt(x - a.x, y - a.y); }
    ll dot(const pt& a) const { return x * a.x + y * a.y; }
    ll dot(const pt& a, const pt& b) const { return (a - *this).dot(b - *this); }
    ll cross(const pt& a) const { return x * a.y - y * a.x; }
    ll cross(const pt& a, const pt& b) const { return (a - *this).cross(b - *this); }
    bool operator==(const pt& a) const { return a.x == x && a.y == y; }
};

struct Edge {
    pt l, r;
};

bool edge_cmp(Edge* edge1, Edge* edge2)
{
    const pt a = edge1->l, b = edge1->r;
    const pt c = edge2->l, d = edge2->r;
    int val = sgn(a.cross(b, c)) + sgn(a.cross(b, d));
    if (val != 0)
        return val > 0;
    val = sgn(c.cross(d, a)) + sgn(c.cross(d, b));
    return val < 0;
}

enum EventType { DEL = 2, ADD = 3, GET = 1, VERT = 0 };

struct Event {
    EventType type;
    int pos;
    bool operator<(const Event& event) const { return type < event.type; }
};

vector<Edge*> sweepline(vector<Edge*> planar, vector<pt> queries)
{
    using pt_type = decltype(pt::x);

    // collect all x-coordinates
    auto s =
        set<pt_type, std::function<bool(const pt_type&, const pt_type&)>>(lt);
    for (pt p : queries)
        s.insert(p.x);
    for (Edge* e : planar) {
        s.insert(e->l.x);
        s.insert(e->r.x);
    }

    // map all x-coordinates to ids
    int cid = 0;
    auto id =
        map<pt_type, int, std::function<bool(const pt_type&, const pt_type&)>>(
            lt);
    for (auto x : s)
        id[x] = cid++;

    // create events
    auto t = set<Edge*, decltype(*edge_cmp)>(edge_cmp);
    auto vert_cmp = [](const pair<pt_type, int>& l,
                       const pair<pt_type, int>& r) {
        if (!eq(l.first, r.first))
            return lt(l.first, r.first);
        return l.second < r.second;
    };
    auto vert = set<pair<pt_type, int>, decltype(vert_cmp)>(vert_cmp);
    vector<vector<Event>> events(cid);
    for (int i = 0; i < (int)queries.size(); i++) {
        int x = id[queries[i].x];
        events[x].push_back(Event{GET, i});
    }
    for (int i = 0; i < (int)planar.size(); i++) {
        int lx = id[planar[i]->l.x], rx = id[planar[i]->r.x];
        if (lx > rx) {
            swap(lx, rx);
            swap(planar[i]->l, planar[i]->r);
        }
        if (lx == rx) {
            events[lx].push_back(Event{VERT, i});
        } else {
            events[lx].push_back(Event{ADD, i});
            events[rx].push_back(Event{DEL, i});
        }
    }

    // perform sweep line algorithm
    vector<Edge*> ans(queries.size(), nullptr);
    for (int x = 0; x < cid; x++) {
        sort(events[x].begin(), events[x].end());
        vert.clear();
        for (Event event : events[x]) {
            if (event.type == DEL) {
                t.erase(planar[event.pos]);
            }
            if (event.type == VERT) {
                vert.insert(make_pair(
                    min(planar[event.pos]->l.y, planar[event.pos]->r.y),
                    event.pos));
            }
            if (event.type == ADD) {
                t.insert(planar[event.pos]);
            }
            if (event.type == GET) {
                auto jt = vert.upper_bound(
                    make_pair(queries[event.pos].y, planar.size()));
                if (jt != vert.begin()) {
                    --jt;
                    int i = jt->second;
                    if (ge(max(planar[i]->l.y, planar[i]->r.y),
                           queries[event.pos].y)) {
                        ans[event.pos] = planar[i];
                        continue;
                    }
                }
                Edge* e = new Edge;
                e->l = e->r = queries[event.pos];
                auto it = t.upper_bound(e);
                if (it != t.begin())
                    ans[event.pos] = *(--it);
                delete e;
            }
        }

        for (Event event : events[x]) {
            if (event.type != GET)
                continue;
            if (ans[event.pos] != nullptr &&
                eq(ans[event.pos]->l.x, ans[event.pos]->r.x))
                continue;

            Edge* e = new Edge;
            e->l = e->r = queries[event.pos];
            auto it = t.upper_bound(e);
            delete e;
            if (it == t.begin())
                e = nullptr;
            else
                e = *(--it);
            if (ans[event.pos] == nullptr) {
                ans[event.pos] = e;
                continue;
            }
            if (e == nullptr)
                continue;
            if (e == ans[event.pos])
                continue;
            if (id[ans[event.pos]->r.x] == x) {
                if (id[e->l.x] == x) {
                    if (gt(e->l.y, ans[event.pos]->r.y))
                        ans[event.pos] = e;
                }
            } else {
                ans[event.pos] = e;
            }
        }
    }
    return ans;
}

struct DCEL {
    struct Edge {
        pt origin;
        Edge* nxt = nullptr;
        Edge* twin = nullptr;
        int face;
    };
    vector<Edge*> body;
};

vector<pair<int, int>> point_location(DCEL planar, vector<pt> queries)
{
    vector<pair<int, int>> ans(queries.size());
    vector<Edge*> planar2;
    map<intptr_t, int> pos;
    map<intptr_t, int> added_on;
    int n = planar.body.size();
    for (int i = 0; i < n; i++) {
        if (planar.body[i]->face > planar.body[i]->twin->face)
            continue;
        Edge* e = new Edge;
        e->l = planar.body[i]->origin;
        e->r = planar.body[i]->twin->origin;
        added_on[(intptr_t)e] = i;
        pos[(intptr_t)e] =
            lt(planar.body[i]->origin.x, planar.body[i]->twin->origin.x)
                ? planar.body[i]->face
                : planar.body[i]->twin->face;
        planar2.push_back(e);
    }
    auto res = sweepline(planar2, queries);
    for (int i = 0; i < (int)queries.size(); i++) {
        if (res[i] == nullptr) {
            ans[i] = make_pair(1, -1);
            continue;
        }
        pt p = queries[i];
        pt l = res[i]->l, r = res[i]->r;
        if (eq(p.cross(l, r), 0) && le(p.dot(l, r), 0)) {
            ans[i] = make_pair(0, added_on[(intptr_t)res[i]]);
            continue;
        }
        ans[i] = make_pair(1, pos[(intptr_t)res[i]]);
    }
    for (auto e : planar2)
        delete e;
    return ans;
}
```

## Bài toán { #problems }
 * [TIMUS 1848 Fly Hunt](http://acm.timus.ru/problem.aspx?space=1&num=1848&locale=en)
 * [UVA 12310 Point Location](https://onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&category=297&page=show_problem&problem=3732)
