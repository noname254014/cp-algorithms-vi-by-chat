---
tags:
  - Translated
e_maxx_link: voronoi_diagram_2d_n4
---

# Tam giác Delaunay và sơ đồ Voronoi { #delaunay-triangulation-and-voronoi-diagram }

Xét một tập $\{p_i\}$ các điểm trên mặt phẳng.
**Sơ đồ Voronoi** $V(\{p_i\})$ của $\{p_i\}$ là một phép chia mặt phẳng thành $n$ vùng $V_i$, trong đó $V_i = \{p\in\mathbb{R}^2;\ \rho(p, p_i) = \min\ \rho(p, p_k)\}$.
Các ô của sơ đồ Voronoi là các đa giác (có thể vô hạn).
**Tam giác Delaunay** $D(\{p_i\})$ của $\{p_i\}$ là một phép tam giác hóa trong đó mọi điểm $p_i$ nằm ngoài hoặc trên biên đường tròn ngoại tiếp của mỗi tam giác $T \in D(\{p_i\})$.

Có một trường hợp suy biến khó chịu khi sơ đồ Voronoi không liên thông và tam giác Delaunay không tồn tại. Đó là trường hợp tất cả các điểm thẳng hàng.

## Tính chất { #properties }

Tam giác Delaunay tối đa hóa góc nhỏ nhất trong số mọi phép tam giác hóa khả dĩ.

Cây khung trải nhỏ nhất theo khoảng cách Euclid của một tập điểm là một tập con các cạnh của tam giác Delaunay tương ứng.

## Tính đối ngẫu { #duality }

Giả sử $\{p_i\}$ không thẳng hàng và trong $\{p_i\}$ không có bốn điểm nào nằm trên một đường tròn. Khi đó $V(\{p_i\})$ và $D(\{p_i\})$ là đối ngẫu, nên nếu ta có được một trong hai, ta có thể tìm được cái kia trong $O(n)$. Còn nếu không phải vậy thì sao? Trường hợp thẳng hàng có thể xử lý dễ dàng. Ngược lại, $V$ và $D'$ là đối ngẫu, trong đó $D'$ thu được từ $D$ bằng cách xóa mọi cạnh mà hai tam giác kề cạnh đó cùng chia sẻ đường tròn ngoại tiếp.

## Xây dựng Delaunay và Voronoi { #building-delaunay-and-voronoi }

Nhờ tính đối ngẫu, ta chỉ cần một thuật toán nhanh để tính một trong hai $V$ và $D$. Ta sẽ mô tả cách xây dựng $D(\{p_i\})$ trong $O(n\log n)$. Phép tam giác hóa sẽ được xây dựng bằng thuật toán chia và trị của Guibas và Stolfi.

## Cấu trúc dữ liệu quad-edge { #quad-edge-data-structure }

Trong quá trình chạy thuật toán, $D$ sẽ được lưu trong cấu trúc dữ liệu quad-edge. Cấu trúc này được mô tả trong hình:
<div style="text-align: center;">
  <img src="quad-edge.png" alt="Quad-Edge">
</div>

Trong thuật toán, ta sẽ dùng các hàm sau trên các cạnh:

  1. `make_edge(a, b)`<br>
    Hàm này tạo một cạnh cô lập từ điểm `a` tới điểm `b` cùng với cạnh ngược của nó và cả hai cạnh đối ngẫu.
  2. `splice(a, b)`<br>
    Đây là hàm then chốt của thuật toán. Nó hoán đổi `a->Onext` với `b->Onext` và `a->Onext->Rot->Onext` với `b->Onext->Rot->Onext`.
  3. `delete_edge(e)`<br>
    Hàm này xóa e khỏi phép tam giác hóa. Để xóa `e`, ta có thể đơn giản gọi `splice(e, e->Oprev)` và `splice(e->Rev, e->Rev->Oprev)`.
  4. `connect(a, b)`<br>
    Hàm này tạo một cạnh mới `e` từ `a->Dest` tới `b->Org` sao cho `a`, `b`, `e` đều có cùng mặt trái. Để làm vậy, ta gọi `e = make_edge(a->Dest, b->Org)`, `splice(e, a->Lnext)` và `splice(e->Rev, b)`.

## Thuật toán { #algorithm }

Thuật toán sẽ tính phép tam giác hóa và trả về hai quad-edge: cạnh bao lồi ngược chiều kim đồng hồ đi ra từ đỉnh ngoài cùng bên trái và cạnh bao lồi theo chiều kim đồng hồ đi ra từ đỉnh ngoài cùng bên phải.

Ta sắp xếp tất cả các điểm theo x, và nếu $x_1 = x_2$ thì theo y. Ta giải bài toán cho một đoạn $(l, r)$ nào đó (ban đầu $(l, r) = (0, n - 1)$). Nếu $r - l + 1 = 2$, ta sẽ thêm cạnh $(p[l], p[r])$ và trả về. Nếu $r - l + 1 = 3$, trước tiên ta thêm các cạnh $(p[l], p[l + 1])$ và $(p[l + 1], p[r])$. Ta cũng phải nối chúng lại bằng `splice(a->Rev, b)`. Bây giờ ta phải khép tam giác lại. Hành động tiếp theo của ta sẽ phụ thuộc vào định hướng của $p[l], p[l + 1], p[r]$. Nếu chúng thẳng hàng, ta không thể tạo tam giác, nên ta đơn giản trả về `(a, b->Rev)`. Ngược lại, ta tạo một cạnh mới `c` bằng cách gọi `connect(b, a)`. Nếu các điểm định hướng ngược chiều kim đồng hồ, ta trả về `(a, b->Rev)`. Ngược lại ta trả về `(c->Rev, c)`.

Bây giờ giả sử $r - l + 1 \ge 4$. Trước tiên, ta giải đệ quy $L = (l, \frac{l + r}{2})$ và $R = (\frac{l + r}{2} + 1, r)$. Bây giờ ta phải gộp hai phép tam giác hóa này thành một phép tam giác hóa. Lưu ý rằng các điểm của ta đã được sắp xếp, nên trong lúc gộp ta sẽ thêm các cạnh từ L tới R (gọi là các cạnh _cross_) và xóa một số cạnh từ L tới L và từ R tới R.
Cấu trúc của các cạnh chéo là gì? Tất cả các cạnh này phải cắt một đường thẳng song song với trục y và đặt tại giá trị x của điểm chia. Điều này tạo ra một thứ tự tuyến tính của các cạnh chéo, nên ta có thể nói về các cạnh chéo liên tiếp, cạnh chéo dưới cùng, v.v. Thuật toán sẽ thêm các cạnh chéo theo thứ tự tăng dần. Lưu ý rằng hai cạnh chéo kề nhau bất kỳ sẽ có một đầu mút chung, và cạnh thứ ba của tam giác chúng định nghĩa đi từ L tới L hoặc từ R tới R. Gọi cạnh chéo hiện tại là cạnh cơ sở (base). Cạnh kế tiếp của cạnh cơ sở sẽ hoặc đi từ đầu mút trái của cạnh cơ sở tới một trong các điểm kề của đầu mút phải thuộc R, hoặc ngược lại.
Xét đường tròn ngoại tiếp của cạnh cơ sở và cạnh chéo trước đó.
Giả sử đường tròn này được biến thành các đường tròn khác có cạnh cơ sở làm dây cung nhưng nằm sâu hơn theo hướng Oy.
Đường tròn của ta sẽ đi lên một lúc, nhưng trừ khi cạnh cơ sở là tiếp tuyến trên của L và R, ta sẽ gặp một điểm thuộc L hoặc R tạo ra một tam giác mới không chứa điểm nào trong đường tròn ngoại tiếp.
Cạnh L-R mới của tam giác này chính là cạnh chéo tiếp theo được thêm.
Để làm điều này hiệu quả, ta tính hai cạnh `lcand` và `rcand` sao cho `lcand` trỏ tới điểm L đầu tiên gặp trong quá trình này, và `rcand` trỏ tới điểm R đầu tiên.
Rồi ta chọn cái sẽ được gặp trước. Ban đầu cạnh cơ sở trỏ tới tiếp tuyến dưới của L và R.

## Cài đặt { #implementation }

Lưu ý rằng cài đặt của hàm in_circle là riêng cho GCC.

```{.cpp file=delaunay}
typedef long long ll;

bool ge(const ll& a, const ll& b) { return a >= b; }
bool le(const ll& a, const ll& b) { return a <= b; }
bool eq(const ll& a, const ll& b) { return a == b; }
bool gt(const ll& a, const ll& b) { return a > b; }
bool lt(const ll& a, const ll& b) { return a < b; }
int sgn(const ll& a) { return a >= 0 ? a ? 1 : 0 : -1; }

struct pt {
    ll x, y;
    pt() { }
    pt(ll _x, ll _y) : x(_x), y(_y) { }
    pt operator-(const pt& p) const {
        return pt(x - p.x, y - p.y);
    }
    ll cross(const pt& p) const {
        return x * p.y - y * p.x;
    }
    ll cross(const pt& a, const pt& b) const {
        return (a - *this).cross(b - *this);
    }
    ll dot(const pt& p) const {
        return x * p.x + y * p.y;
    }
    ll dot(const pt& a, const pt& b) const {
        return (a - *this).dot(b - *this);
    }
    ll sqrLength() const {
        return this->dot(*this);
    }
    bool operator==(const pt& p) const {
        return eq(x, p.x) && eq(y, p.y);
    }
};

const pt inf_pt = pt(1e18, 1e18);

struct QuadEdge {
    pt origin;
    QuadEdge* rot = nullptr;
    QuadEdge* onext = nullptr;
    bool used = false;
    QuadEdge* rev() const {
        return rot->rot;
    }
    QuadEdge* lnext() const {
        return rot->rev()->onext->rot;
    }
    QuadEdge* oprev() const {
        return rot->onext->rot;
    }
    pt dest() const {
        return rev()->origin;
    }
};

QuadEdge* make_edge(pt from, pt to) {
    QuadEdge* e1 = new QuadEdge;
    QuadEdge* e2 = new QuadEdge;
    QuadEdge* e3 = new QuadEdge;
    QuadEdge* e4 = new QuadEdge;
    e1->origin = from;
    e2->origin = to;
    e3->origin = e4->origin = inf_pt;
    e1->rot = e3;
    e2->rot = e4;
    e3->rot = e2;
    e4->rot = e1;
    e1->onext = e1;
    e2->onext = e2;
    e3->onext = e4;
    e4->onext = e3;
    return e1;
}

void splice(QuadEdge* a, QuadEdge* b) {
    swap(a->onext->rot->onext, b->onext->rot->onext);
    swap(a->onext, b->onext);
}

void delete_edge(QuadEdge* e) {
    splice(e, e->oprev());
    splice(e->rev(), e->rev()->oprev());
    delete e->rev()->rot;
    delete e->rev();
    delete e->rot;
    delete e;
}

QuadEdge* connect(QuadEdge* a, QuadEdge* b) {
    QuadEdge* e = make_edge(a->dest(), b->origin);
    splice(e, a->lnext());
    splice(e->rev(), b);
    return e;
}

bool left_of(pt p, QuadEdge* e) {
    return gt(p.cross(e->origin, e->dest()), 0);
}

bool right_of(pt p, QuadEdge* e) {
    return lt(p.cross(e->origin, e->dest()), 0);
}

template <class T>
T det3(T a1, T a2, T a3, T b1, T b2, T b3, T c1, T c2, T c3) {
    return a1 * (b2 * c3 - c2 * b3) - a2 * (b1 * c3 - c1 * b3) +
           a3 * (b1 * c2 - c1 * b2);
}

bool in_circle(pt a, pt b, pt c, pt d) {
// If there is __int128, calculate directly.
// Otherwise, calculate angles.
#if defined(__LP64__) || defined(_WIN64)
    __int128 det = -det3<__int128>(b.x, b.y, b.sqrLength(), c.x, c.y,
                                   c.sqrLength(), d.x, d.y, d.sqrLength());
    det += det3<__int128>(a.x, a.y, a.sqrLength(), c.x, c.y, c.sqrLength(), d.x,
                          d.y, d.sqrLength());
    det -= det3<__int128>(a.x, a.y, a.sqrLength(), b.x, b.y, b.sqrLength(), d.x,
                          d.y, d.sqrLength());
    det += det3<__int128>(a.x, a.y, a.sqrLength(), b.x, b.y, b.sqrLength(), c.x,
                          c.y, c.sqrLength());
    return det > 0;
#else
    auto ang = [](pt l, pt mid, pt r) {
        ll x = mid.dot(l, r);
        ll y = mid.cross(l, r);
        long double res = atan2((long double)x, (long double)y);
        return res;
    };
    long double kek = ang(a, b, c) + ang(c, d, a) - ang(b, c, d) - ang(d, a, b);
    if (kek > 1e-8)
        return true;
    else
        return false;
#endif
}

pair<QuadEdge*, QuadEdge*> build_tr(int l, int r, vector<pt>& p) {
    if (r - l + 1 == 2) {
        QuadEdge* res = make_edge(p[l], p[r]);
        return make_pair(res, res->rev());
    }
    if (r - l + 1 == 3) {
        QuadEdge *a = make_edge(p[l], p[l + 1]), *b = make_edge(p[l + 1], p[r]);
        splice(a->rev(), b);
        int sg = sgn(p[l].cross(p[l + 1], p[r]));
        if (sg == 0)
            return make_pair(a, b->rev());
        QuadEdge* c = connect(b, a);
        if (sg == 1)
            return make_pair(a, b->rev());
        else
            return make_pair(c->rev(), c);
    }
    int mid = (l + r) / 2;
    QuadEdge *ldo, *ldi, *rdo, *rdi;
    tie(ldo, ldi) = build_tr(l, mid, p);
    tie(rdi, rdo) = build_tr(mid + 1, r, p);
    while (true) {
        if (left_of(rdi->origin, ldi)) {
            ldi = ldi->lnext();
            continue;
        }
        if (right_of(ldi->origin, rdi)) {
            rdi = rdi->rev()->onext;
            continue;
        }
        break;
    }
    QuadEdge* basel = connect(rdi->rev(), ldi);
    auto valid = [&basel](QuadEdge* e) { return right_of(e->dest(), basel); };
    if (ldi->origin == ldo->origin)
        ldo = basel->rev();
    if (rdi->origin == rdo->origin)
        rdo = basel;
    while (true) {
        QuadEdge* lcand = basel->rev()->onext;
        if (valid(lcand)) {
            while (in_circle(basel->dest(), basel->origin, lcand->dest(),
                             lcand->onext->dest())) {
                QuadEdge* t = lcand->onext;
                delete_edge(lcand);
                lcand = t;
            }
        }
        QuadEdge* rcand = basel->oprev();
        if (valid(rcand)) {
            while (in_circle(basel->dest(), basel->origin, rcand->dest(),
                             rcand->oprev()->dest())) {
                QuadEdge* t = rcand->oprev();
                delete_edge(rcand);
                rcand = t;
            }
        }
        if (!valid(lcand) && !valid(rcand))
            break;
        if (!valid(lcand) ||
            (valid(rcand) && in_circle(lcand->dest(), lcand->origin,
                                       rcand->origin, rcand->dest())))
            basel = connect(rcand, basel->rev());
        else
            basel = connect(basel->rev(), lcand->rev());
    }
    return make_pair(ldo, rdo);
}

vector<tuple<pt, pt, pt>> delaunay(vector<pt> p) {
    sort(p.begin(), p.end(), [](const pt& a, const pt& b) {
        return lt(a.x, b.x) || (eq(a.x, b.x) && lt(a.y, b.y));
    });
    auto res = build_tr(0, (int)p.size() - 1, p);
    QuadEdge* e = res.first;
    vector<QuadEdge*> edges = {e};
    while (lt(e->onext->dest().cross(e->dest(), e->origin), 0))
        e = e->onext;
    auto add = [&p, &e, &edges]() {
        QuadEdge* curr = e;
        do {
            curr->used = true;
            p.push_back(curr->origin);
            edges.push_back(curr->rev());
            curr = curr->lnext();
        } while (curr != e);
    };
    add();
    p.clear();
    int kek = 0;
    while (kek < (int)edges.size()) {
        if (!(e = edges[kek++])->used)
            add();
    }
    vector<tuple<pt, pt, pt>> ans;
    for (int i = 0; i < (int)p.size(); i += 3) {
        ans.push_back(make_tuple(p[i], p[i + 1], p[i + 2]));
    }
    return ans;
}
```

## Bài tập { #problems }
 * [TIMUS 1504 Good Manners](http://acm.timus.ru/problem.aspx?space=1&num=1504)
 * [TIMUS 1520 Empire Strikes Back](http://acm.timus.ru/problem.aspx?space=1&num=1520)
 * [SGU 383 Caravans](https://codeforces.com/problemsets/acmsguru/problem/99999/383)
