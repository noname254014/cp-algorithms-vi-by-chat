---
tags:
  - Translated
e_maxx_link: convex_hull_graham
---

> **B?n d?ch:** [B?i g?c](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/geometry/convex-hull.md); gi?y ph?p [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Thi công thân lồi

Trong bài này chúng ta sẽ thảo luận về bài toán xây dựng bao lồi từ một tập hợp các điểm.

Hãy xem xét các điểm $N$ được cho trên một mặt phẳng và mục tiêu là tạo ra một bao lồi, tức là nhỏ nhất
đa giác lồi chứa tất cả các điểm đã cho.

Chúng ta sẽ thấy thuật toán **Graham's scan** được Graham xuất bản năm 1972, và
cũng là thuật toán **Chuỗi đơn điệu** được xuất bản năm 1979 bởi Andrew. Cả hai
là $\mathcal{O}(N \log N)$, và tối ưu tiệm cận (vì người ta đã chứng minh rằng có
không có thuật toán nào tốt hơn về mặt tiệm cận), ngoại trừ một số vấn đề trong đó
xử lý song song hoặc trực tuyến có liên quan.

## Thuật toán quét của Graham
Đầu tiên, thuật toán tìm điểm dưới cùng $P_0$. Nếu có nhiều điểm
có cùng tọa độ Y thì tọa độ X nhỏ hơn được xem xét. Cái này
bước này mất thời gian $\mathcal{O}(N)$.

Tiếp theo, tất cả các điểm khác được sắp xếp theo góc cực theo thứ tự chiều kim đồng hồ.
Nếu góc cực giữa hai hoặc nhiều điểm bằng nhau thì mối nối sẽ bị đứt theo khoảng cách từ $P_0$, theo thứ tự tăng dần.

Sau đó, chúng tôi lặp lại từng điểm một và đảm bảo rằng dòng điện
điểm và hai điểm trước nó quay theo chiều kim đồng hồ, nếu không thì điểm trước đó
điểm bị loại bỏ vì nó sẽ tạo thành một hình không lồi. Kiểm tra theo chiều kim đồng hồ hoặc ngược chiều kim đồng hồ
bản chất có thể được thực hiện bằng cách kiểm tra [orientation](oriented-triangle-area.md).

Chúng tôi sử dụng ngăn xếp để lưu trữ điểm và khi chúng tôi đạt đến điểm ban đầu $P_0$,
thuật toán được thực hiện và chúng tôi trả về ngăn xếp chứa tất cả các điểm của
thân lồi theo chiều kim đồng hồ.

Nếu bạn cần bao gồm các điểm thẳng hàng trong khi thực hiện quét Graham, bạn cần
một bước nữa sau khi sắp xếp. Bạn cần lấy nhóm cuối cùng của vectơ được sắp xếp, đó là các điểm thẳng hàng với $P_0$ và điểm cuối cùng.
Các điểm trên tia này phải được đảo ngược để chúng ta có thể xuất ra tất cả
các điểm thẳng hàng, nếu không thuật toán sẽ lấy điểm gần nhất trong điểm này
đường dây và bảo lãnh. Bước này không được đưa vào phiên bản không cộng tuyến
của thuật toán, nếu không bạn sẽ không có được bao lồi nhỏ nhất.

### Triển khai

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

## Thuật toán chuỗi đơn điệu
Trước tiên, thuật toán tìm điểm A và B ngoài cùng bên trái và ngoài cùng bên phải. Trong trường hợp tồn tại nhiều điểm như vậy,
giá trị thấp nhất ở bên trái (tọa độ Y thấp nhất) được lấy là A và giá trị cao nhất ở bên phải (tọa độ Y cao nhất)
được coi là B. Rõ ràng A và B đều phải thuộc bao lồi vì không có điểm nào nằm xa hơn bên trái A hoặc xa hơn bên phải hơn B.

Bây giờ kẻ một đường thẳng qua AB. Điều này chia tất cả các điểm khác thành hai tập hợp S1 và S2, trong đó S1 chứa tất cả các điểm
phía trên đường nối A và B, và S2 chứa tất cả các điểm bên dưới đường nối A và B. Các điểm nằm trên
đoạn thẳng nối A và B có thể thuộc một trong hai tập hợp. Điểm A và B thuộc cả hai tập hợp. Bây giờ thuật toán
xây dựng tập trên S1 và tập dưới S2 rồi kết hợp chúng để thu được câu trả lời.

Để có được tập trên, chúng ta sắp xếp tất cả các điểm theo tọa độ x. Đối với mỗi điểm, chúng tôi kiểm tra xem - điểm hiện tại có phải là điểm cuối cùng hay không,
(mà chúng tôi đã xác định là B) hoặc nếu hướng giữa đường thẳng giữa A và điểm hiện tại và đường thẳng giữa điểm hiện tại và B theo chiều kim đồng hồ. Trong những trường hợp đó 
điểm hiện tại thuộc tập trên S1. Việc kiểm tra tính chất theo chiều kim đồng hồ hoặc ngược chiều kim đồng hồ có thể được thực hiện bằng cách kiểm tra [orientation](oriented-triangle-area.md).

Nếu điểm đã cho thuộc tập trên thì ta kiểm tra góc tạo bởi đường thẳng nối điểm cuối thứ hai và điểm cuối trong bao lồi trên,
với đường nối điểm cuối cùng ở bao lồi trên và điểm hiện tại. Nếu góc không theo chiều kim đồng hồ, chúng tôi sẽ xóa điểm được thêm gần đây nhất
vào bao lồi phía trên vì điểm hiện tại sẽ có thể chứa điểm trước đó sau khi nó được thêm vào bao lồi
thân tàu.

Logic tương tự áp dụng cho tập S2 thấp hơn. Nếu một trong hai - điểm hiện tại là B hoặc hướng của các đường được tạo bởi A và 
điểm hiện tại và điểm hiện tại và B, ngược chiều kim đồng hồ - thì nó thuộc về S2.

Nếu điểm đã cho thuộc về tập hợp thấp hơn, chúng ta hành động tương tự như đối với một điểm ở tập hợp trên ngoại trừ việc chúng ta kiểm tra sự ngược chiều kim đồng hồ
hướng thay vì hướng theo chiều kim đồng hồ. Như vậy, nếu góc tạo bởi đường thẳng nối điểm cuối thứ hai và điểm cuối cùng trong bao lồi dưới thì
với đường nối điểm cuối cùng trong bao lồi dưới và điểm hiện tại không ngược chiều kim đồng hồ, chúng ta loại bỏ điểm gần đây nhất được thêm vào bao lồi dưới vì điểm hiện tại có thể chứa
điểm trước đó đã được thêm vào thân tàu.

Thân lồi cuối cùng thu được từ sự kết hợp của thân lồi trên và dưới, tạo thành một thân lồi theo chiều kim đồng hồ và cách thực hiện như sau.

Nếu bạn cần các điểm thẳng hàng, bạn chỉ cần kiểm tra chúng theo quy trình theo chiều kim đồng hồ/ngược chiều kim đồng hồ.
Tuy nhiên, điều này cho phép xảy ra trường hợp suy biến trong đó tất cả các điểm đầu vào thẳng hàng trên một dòng và thuật toán sẽ tạo ra các điểm lặp lại.
Để giải quyết vấn đề này, chúng ta kiểm tra xem thân trên có chứa tất cả các điểm hay không và nếu có, chúng ta chỉ cần trả lại các điểm ngược lại, vì thế
là kết quả mà việc triển khai của Graham sẽ mang lại trong trường hợp này.

### Triển khai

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

## Vấn đề thực hành

* [Kattis - Convex Hull](https://open.kattis.com/problems/convexhull)
* [Kattis - Keep the Parade Safe](https://open.kattis.com/problems/parade)
* [Codeforces - I. Birthday](https://codeforces.com/contest/2172/problem/I)
* [Latin American Regionals 2006 - Onion Layers](https://matcomgrader.com/problem/9413/onion-layers/)
* [Timus 1185: Wall](http://acm.timus.ru/problem.aspx?space=1&num=1185)
* [Usaco 2014 January Contest, Gold - Cow Curling](http://usaco.org/index.php?page=viewproblem2&cpid=382)
