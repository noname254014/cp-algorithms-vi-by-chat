---
tags:
  - Translated
e_maxx_link: convex_hull_graham
---

# Xây dựng bao lồi { #convex-hull-construction }

Trong bài viết này, ta sẽ thảo luận bài toán xây dựng bao lồi từ một tập hợp các điểm.

Xét $N$ điểm cho trước trên một mặt phẳng, và mục tiêu là tạo ra một bao lồi, tức là đa giác lồi
nhỏ nhất chứa tất cả các điểm đã cho.

Ta sẽ xem thuật toán **Graham's scan** được Graham công bố năm 1972, và
cả thuật toán **Monotone chain** được Andrew công bố năm 1979. Cả hai
đều có độ phức tạp $\mathcal{O}(N \log N)$, và là tối ưu tiệm cận (vì đã được chứng minh rằng
không tồn tại thuật toán nào tốt hơn tiệm cận), ngoại trừ một số ít bài toán có
xử lý song song hoặc trực tuyến.

## Thuật toán Graham's scan { #grahams-scan-algorithm }
Thuật toán trước tiên tìm điểm thấp nhất $P_0$. Nếu có nhiều điểm
có cùng tọa độ Y, điểm có tọa độ X nhỏ hơn được xem xét. Bước này mất thời gian $\mathcal{O}(N)$.

Tiếp theo, tất cả các điểm còn lại được sắp xếp theo góc cực theo thứ tự kim đồng hồ.
Nếu góc cực giữa hai hay nhiều điểm là giống nhau, khi bằng nhau thì xét theo khoảng cách từ $P_0$, theo thứ tự tăng dần.

Sau đó ta duyệt qua từng điểm một, và đảm bảo rằng điểm hiện tại
và hai điểm trước nó tạo thành một bước rẽ theo chiều kim đồng hồ, nếu không điểm trước đó
bị loại bỏ, vì nó sẽ tạo thành một hình không lồi. Việc kiểm tra tính chất theo chiều kim đồng hồ hay ngược chiều
kim đồng hồ có thể được thực hiện bằng cách kiểm tra [hướng](oriented-triangle-area.md).

Ta sử dụng một ngăn xếp để lưu các điểm, và khi ta đạt đến điểm ban đầu $P_0$,
thuật toán hoàn thành và ta trả về ngăn xếp chứa tất cả các điểm của
bao lồi theo thứ tự kim đồng hồ.

Nếu bạn cần bao gồm cả các điểm thẳng hàng khi thực hiện Graham scan, bạn cần
một bước nữa sau khi sắp xếp. Bạn cần lấy nhóm cuối cùng của vectơ đã sắp xếp, tức là các điểm thẳng hàng với $P_0$ và điểm cuối cùng.
Các điểm trên tia này nên được đảo ngược để ta có thể xuất tất cả các
điểm thẳng hàng, nếu không thuật toán sẽ lấy điểm gần nhất trên đường này và dừng lại. Bước này không nên được bao gồm trong
phiên bản không thẳng hàng của thuật toán, nếu không bạn sẽ không nhận được bao lồi nhỏ nhất.

### Cài đặt { #implementation }

```{.cpp file=graham_scan}
struct pt {
    double x, y;
    bool operator == (pt const& t) const {
        return x == t.x && y == t.y;
    }
};

int orientation(pt a, pt b, pt c) {
    double v = a.x*(b.y-c.y)+b.x*(c.y-a.y)+c.x*(a.y-b.y);
    if (v < 0) return -1; // clockwise
    if (v > 0) return +1; // counter-clockwise
    return 0;
}

bool cw(pt a, pt b, pt c, bool include_collinear) {
    int o = orientation(a, b, c);
    return o < 0 || (include_collinear && o == 0);
}
bool collinear(pt a, pt b, pt c) { return orientation(a, b, c) == 0; }

void convex_hull(vector<pt>& a, bool include_collinear = false) {
    pt p0 = *min_element(a.begin(), a.end(), [](pt a, pt b) {
        return make_pair(a.y, a.x) < make_pair(b.y, b.x);
    });
    sort(a.begin(), a.end(), [&p0](const pt& a, const pt& b) {
        int o = orientation(p0, a, b);
        if (o == 0)
            return (p0.x-a.x)*(p0.x-a.x) + (p0.y-a.y)*(p0.y-a.y)
                < (p0.x-b.x)*(p0.x-b.x) + (p0.y-b.y)*(p0.y-b.y);
        return o < 0;
    });
    if (include_collinear) {
        int i = (int)a.size()-1;
        while (i >= 0 && collinear(p0, a[i], a.back())) i--;
        reverse(a.begin()+i+1, a.end());
    }

    vector<pt> st;
    for (int i = 0; i < (int)a.size(); i++) {
        while (st.size() > 1 && !cw(st[st.size()-2], st.back(), a[i], include_collinear))
            st.pop_back();
        st.push_back(a[i]);
    }

    if (include_collinear == false && st.size() == 2 && st[0] == st[1])
        st.pop_back();

    a = st;
}
```

## Thuật toán Monotone chain { #monotone-chain-algorithm }
Thuật toán trước tiên tìm các điểm ngoài cùng bên trái và bên phải A và B. Trong trường hợp tồn tại nhiều điểm như vậy,
điểm thấp nhất trong số các điểm bên trái (tọa độ Y nhỏ nhất) được lấy làm A, và điểm cao nhất trong số các điểm bên phải (tọa độ Y lớn nhất)
được lấy làm B. Rõ ràng, A và B đều phải thuộc về bao lồi vì không có điểm nào nằm xa bên trái hơn A hay xa bên phải hơn B.

Bây giờ, vẽ một đường thẳng qua AB. Điều này chia tất cả các điểm còn lại thành hai tập, S1 và S2, trong đó S1 chứa tất cả các điểm
phía trên đường nối A và B, và S2 chứa tất cả các điểm phía dưới đường nối A và B. Các điểm nằm trên
đường nối A và B có thể thuộc về tập nào cũng được. Các điểm A và B thuộc về cả hai tập. Bây giờ thuật toán
tạo ra tập trên S1 và tập dưới S2 rồi kết hợp chúng để có được đáp án.

Để có được tập trên, ta sắp xếp tất cả các điểm theo tọa độ x. Đối với mỗi điểm, ta kiểm tra xem hoặc là - điểm hiện tại là điểm cuối cùng,
(điểm mà ta đã định nghĩa là B), hoặc là hướng giữa đường nối A và điểm hiện tại với đường nối điểm hiện tại và B là theo chiều kim đồng hồ. Trong những trường hợp đó
điểm hiện tại thuộc về tập trên S1. Việc kiểm tra tính chất theo chiều kim đồng hồ hay ngược chiều
kim đồng hồ có thể được thực hiện bằng cách kiểm tra [hướng](oriented-triangle-area.md).

Nếu điểm đã cho thuộc về tập trên, ta kiểm tra góc tạo bởi đường nối điểm áp chót và điểm cuối cùng trong bao lồi trên,
với đường nối điểm cuối cùng trong bao lồi trên và điểm hiện tại. Nếu góc không theo chiều kim đồng hồ, ta xóa điểm được thêm gần nhất
vào bao lồi trên vì điểm hiện tại sẽ có thể chứa điểm trước đó khi nó được thêm vào bao
lồi.

Logic tương tự áp dụng cho tập dưới S2. Nếu hoặc là - điểm hiện tại là B, hoặc hướng của các đường, được tạo bởi A và
điểm hiện tại và điểm hiện tại và B, là ngược chiều kim đồng hồ - thì nó thuộc về S2.

Nếu điểm đã cho thuộc về tập dưới, ta hành động tương tự như đối với một điểm trên tập trên, ngoại trừ ta kiểm tra hướng ngược chiều kim đồng hồ
thay vì hướng theo chiều kim đồng hồ. Do đó, nếu góc tạo bởi đường nối điểm áp chót và điểm cuối cùng trong bao lồi dưới,
với đường nối điểm cuối cùng trong bao lồi dưới và điểm hiện tại không ngược chiều kim đồng hồ, ta xóa điểm được thêm gần nhất vào bao lồi dưới vì điểm hiện tại sẽ có thể chứa
điểm trước đó khi được thêm vào bao lồi.

Bao lồi cuối cùng thu được từ hợp của bao lồi trên và bao lồi dưới, tạo thành một bao lồi theo chiều kim đồng hồ, và cài đặt như sau.

Nếu bạn cần các điểm thẳng hàng, bạn chỉ cần kiểm tra chúng trong các hàm theo chiều kim đồng hồ/ngược chiều kim đồng hồ.
Tuy nhiên, điều này cho phép một trường hợp suy biến trong đó tất cả các điểm đầu vào thẳng hàng trên một đường duy nhất, và thuật toán sẽ xuất ra các điểm lặp lại.
Để giải quyết điều này, ta kiểm tra xem bao lồi trên có chứa tất cả các điểm hay không, và nếu có, ta chỉ cần trả về các điểm theo thứ tự ngược lại, vì đó
là điều mà cài đặt của Graham sẽ trả về trong trường hợp này.

### Cài đặt { #implementation_1 }

```{.cpp file=monotone_chain}
struct pt {
    double x, y;
};

int orientation(pt a, pt b, pt c) {
    double v = a.x*(b.y-c.y)+b.x*(c.y-a.y)+c.x*(a.y-b.y);
    if (v < 0) return -1; // clockwise
    if (v > 0) return +1; // counter-clockwise
    return 0;
}

bool cw(pt a, pt b, pt c, bool include_collinear) {
    int o = orientation(a, b, c);
    return o < 0 || (include_collinear && o == 0);
}
bool ccw(pt a, pt b, pt c, bool include_collinear) {
    int o = orientation(a, b, c);
    return o > 0 || (include_collinear && o == 0);
}

void convex_hull(vector<pt>& a, bool include_collinear = false) {
    if (a.size() == 1)
        return;

    sort(a.begin(), a.end(), [](pt a, pt b) {
        return make_pair(a.x, a.y) < make_pair(b.x, b.y);
    });
    pt p1 = a[0], p2 = a.back();
    vector<pt> up, down;
    up.push_back(p1);
    down.push_back(p1);
    for (int i = 1; i < (int)a.size(); i++) {
        if (i == a.size() - 1 || cw(p1, a[i], p2, include_collinear)) {
            while (up.size() >= 2 && !cw(up[up.size()-2], up[up.size()-1], a[i], include_collinear))
                up.pop_back();
            up.push_back(a[i]);
        }
        if (i == a.size() - 1 || ccw(p1, a[i], p2, include_collinear)) {
            while (down.size() >= 2 && !ccw(down[down.size()-2], down[down.size()-1], a[i], include_collinear))
                down.pop_back();
            down.push_back(a[i]);
        }
    }

    if (include_collinear && up.size() == a.size()) {
        reverse(a.begin(), a.end());
        return;
    }
    a.clear();
    for (int i = 0; i < (int)up.size(); i++)
        a.push_back(up[i]);
    for (int i = down.size() - 2; i > 0; i--)
        a.push_back(down[i]);
}
```

## Các bài tập { #practice-problems }

* [Kattis - Convex Hull](https://open.kattis.com/problems/convexhull)
* [Kattis - Keep the Parade Safe](https://open.kattis.com/problems/parade)
* [Codeforces - I. Birthday](https://codeforces.com/contest/2172/problem/I)
* [Latin American Regionals 2006 - Onion Layers](https://matcomgrader.com/problem/9413/onion-layers/)
* [Timus 1185: Wall](http://acm.timus.ru/problem.aspx?space=1&num=1185)
* [Usaco 2014 January Contest, Gold - Cow Curling](http://usaco.org/index.php?page=viewproblem2&cpid=382)
