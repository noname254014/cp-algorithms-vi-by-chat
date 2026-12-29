---
tags:
  - Original
---

# Khoảng cách Manhattan { #manhattan-distance }

## Định nghĩa { #definition }
Đối với các điểm $p$ và $q$ trên một mặt phẳng, ta có thể định nghĩa khoảng cách giữa chúng là tổng các hiệu giữa các tọa độ $x$ và $y$ của chúng:

$$d(p,q) = |x_p - x_q| + |y_p - y_q|$$

Được định nghĩa như vậy, khoảng cách tương ứng với cái gọi là [hình học Manhattan (taxicab)](https://en.wikipedia.org/wiki/Taxicab_geometry), trong đó các điểm được coi là các giao lộ trong một thành phố được thiết kế tốt, như Manhattan, nơi bạn chỉ có thể di chuyển trên các con phố theo chiều ngang hoặc dọc, như thể hiện trong hình ảnh bên dưới:

<div style="text-align: center;">
  <img src="https://upload.wikimedia.org/wikipedia/commons/0/08/Manhattan_distance.svg" alt="Khoảng cách Manhattan">
</div>

Hình ảnh này cho thấy một số đường đi ngắn nhất từ một điểm đen này đến điểm đen kia, tất cả đều có độ dài $12$.

Có một số mẹo và thuật toán thú vị có thể được thực hiện với khoảng cách này, và ta sẽ trình bày một số trong số chúng ở đây.

## Cặp điểm xa nhất theo khoảng cách Manhattan { #farthest-pair-of-points-in-manhattan-distance }

Cho $n$ điểm $P$, ta muốn tìm cặp điểm $p,q$ cách xa nhau nhất, tức là tối đa hóa $|x_p - x_q| + |y_p - y_q|$.

Hãy nghĩ trước trong một chiều, nên $y=0$. Nhận xét chính là ta có thể duyệt vét cạn xem $|x_p - x_q|$ có bằng $x_p - x_q$ hay $-x_p + x_q$ hay không, vì nếu ta "bỏ lỡ dấu" của giá trị tuyệt đối, ta sẽ chỉ nhận được một giá trị nhỏ hơn, nên nó không thể ảnh hưởng đến đáp án. Chính thức hơn, điều sau đúng:

$$|x_p - x_q| = \max(x_p - x_q, -x_p + x_q)$$

Vậy, ví dụ, ta có thể thử để $p$ sao cho $x_p$ có dấu cộng, và sau đó $q$ phải có dấu âm. Bằng cách này ta muốn tìm:

$$\max\limits_{p, q \in P}(x_p + (-x_q)) = \max\limits_{p \in P}(x_p) + \max\limits_{q \in P}( - x_q ).$$

Lưu ý rằng ta có thể mở rộng ý tưởng này hơn nữa cho 2 (hoặc nhiều hơn!) chiều. Đối với $d$ chiều, ta phải duyệt vét cạn $2^d$ giá trị dấu có thể. Ví dụ, nếu ta ở $2$ chiều và duyệt vét cạn rằng $p$ có cả hai dấu cộng, ta muốn tìm:

$$\max\limits_{p, q \in P} [(x_p + (-x_q)) + (y_p + (-y_q))] = \max\limits_{p \in P}(x_p + y_p) + \max\limits_{q \in P}(-x_q - y_q).$$

Vì ta đã làm cho $p$ và $q$ độc lập, bây giờ rất dễ tìm $p$ và $q$ tối đa hóa biểu thức.

Đoạn mã dưới đây khái quát hóa điều này cho $d$ chiều và chạy trong $O(n \cdot 2^d \cdot d)$.

```cpp
long long ans = 0;
for (int msk = 0; msk < (1 << d); msk++) {
    long long mx = LLONG_MIN, mn = LLONG_MAX;
    for (int i = 0; i < n; i++) {
        long long cur = 0;
        for (int j = 0; j < d; j++) {
            if (msk & (1 << j)) cur += p[i][j];
            else cur -= p[i][j];
        }
        mx = max(mx, cur);
        mn = min(mn, cur);
    }
    ans = max(ans, mx - mn);
}
```

## Xoay các điểm và khoảng cách Chebyshev { #rotating-the-points-and-chebyshev-distance }

Điều đã biết rộng rãi là, đối với mọi $m, n \in \mathbb{R}$,

$$|m| + |n| = \text{max}(|m + n|, |m - n|).$$

Để chứng minh điều này, ta chỉ cần phân tích dấu của $m$ và $n$. Và nó được để lại như một bài tập.

Ta có thể áp dụng phương trình này vào công thức khoảng cách Manhattan để tìm ra rằng

$$d((x_1, y_1), (x_2, y_2)) = |x_1 - x_2| + |y_1 - y_2| = \text{max}(|(x_1 + y_1) - (x_2 + y_2)|, |(y_1 - x_1) - (y_2 - x_2)|).$$

Biểu thức cuối cùng trong phương trình trước là [khoảng cách Chebyshev](https://en.wikipedia.org/wiki/Chebyshev_distance) của các điểm $(x_1 + y_1, y_1 - x_1)$ và $(x_2 + y_2, y_2 - x_2)$. Điều này có nghĩa là, sau khi áp dụng phép biến đổi

$$\alpha : (x, y) \to (x + y, y - x),$$

khoảng cách Manhattan giữa các điểm $p$ và $q$ biến thành khoảng cách Chebyshev giữa $\alpha(p)$ và $\alpha(q)$.

Ngoài ra, ta có thể nhận ra rằng $\alpha$ là một [phép đồng dạng xoắn ốc](https://en.wikipedia.org/wiki/Spiral_similarity) (phép quay mặt phẳng theo sau bởi phép co giãn quanh một tâm $O$) với tâm $(0, 0)$, góc quay $45^{\circ}$ theo chiều kim đồng hồ và co giãn bởi $\sqrt{2}$.

Đây là một hình ảnh giúp hình dung phép biến đổi:

<div style="text-align: center;">
  <img src="chebyshev-transformation.png" alt="Phép biến đổi Chebyshev">
</div>

## Cây khung nhỏ nhất Manhattan { #manhattan-minimum-spanning-tree }

Bài toán MST Manhattan gồm việc, cho một số điểm trên mặt phẳng, tìm các cạnh nối tất cả các điểm và có tổng trọng số nhỏ nhất. Trọng số của một cạnh nối hai điểm là khoảng cách Manhattan giữa chúng. Để đơn giản, ta giả sử tất cả các điểm có vị trí khác nhau.
Ở đây ta trình bày một cách tìm MST trong $O(n \log{n})$ bằng cách tìm cho mỗi điểm hàng xóm gần nhất của nó trong mỗi góc phần tám, như được biểu diễn trong hình ảnh bên dưới. Điều này sẽ cho ta $O(n)$ cạnh ứng viên, mà như ta chứng minh bên dưới, sẽ đảm bảo rằng chúng chứa MST. Bước cuối cùng là sử dụng một MST chuẩn nào đó, ví dụ, [thuật toán Kruskal sử dụng hợp rời rạc](https://cp-algorithms.com/graph/mst_kruskal_with_dsu.html).

<div style="text-align: center;">
  <img src="manhattan-mst-octants.png" alt="Hình 8 góc phần tám">
  *8 góc phần tám tương đối với một điểm S*
</div>

Thuật toán được trình bày ở đây lần đầu tiên được giới thiệu trong một bài báo của [H. Zhou, N. Shenoy, và W. Nichollos (2002)](https://ieeexplore.ieee.org/document/913303). Cũng có một thuật toán đã biết khác sử dụng cách tiếp cận Chia để trị của [J. Stolfi](https://www.academia.edu/15667173/On_computing_all_north_east_nearest_neighbors_in_the_L1_metric), cũng rất thú vị và chỉ khác nhau ở cách chúng tìm hàng xóm gần nhất trong mỗi góc phần tám. Cả hai đều có cùng độ phức tạp, nhưng thuật toán được trình bày ở đây dễ cài đặt hơn và có hệ số nhỏ hơn.

Đầu tiên, hãy hiểu tại sao chỉ cần xét hàng xóm gần nhất trong mỗi góc phần tám. Ý tưởng là chứng minh rằng đối với một điểm $s$ và bất kỳ hai điểm khác $p$ và $q$ nào trong cùng một góc phần tám, $d(p, q) < \max(d(s, p), d(s, q))$. Điều này quan trọng, vì nó cho thấy rằng nếu có một MST trong đó $s$ được nối với cả $p$ và $q$, ta có thể xóa một trong các cạnh này và thêm cạnh $(p,q)$, điều này sẽ giảm tổng chi phí. Để chứng minh điều này, ta giả sử không mất tính tổng quát rằng $p$ và $q$ nằm trong góc phần tám $R_1$, được định nghĩa bởi: $x_s \leq x$ và $x_s - y_s > x -  y$, và sau đó thực hiện một số phân tích trường hợp. Hình ảnh bên dưới đưa ra một số trực giác về lý do tại sao điều này đúng.

<div style="text-align: center;">
  <img src="manhattan-mst-uniqueness.png" alt="hàng xóm gần nhất duy nhất">
  *Trực giác, giới hạn của góc phần tám khiến không thể cả $p$ và $q$ đều gần $s$ hơn so với nhau*
</div>


Do đó, câu hỏi chính là làm sao tìm hàng xóm gần nhất trong mỗi góc phần tám cho từng điểm trong số $n$ điểm.

## Hàng xóm gần nhất trong mỗi góc phần tám trong O(n log n) { #nearest-neighbor-in-each-octant-in-on-log-n }

Để đơn giản, ta tập trung vào góc phần tám NNE ($R_1$ trong hình ảnh trên). Tất cả các hướng khác có thể được tìm bằng cùng thuật toán bằng cách xoay đầu vào.

Ta sẽ sử dụng cách tiếp cận đường quét. Ta xử lý các điểm từ tây nam đến đông bắc, tức là theo $x + y$ không giảm. Ta cũng giữ một tập hợp các điểm chưa có hàng xóm gần nhất, mà ta gọi là "tập hợp hoạt động". Ta thêm các hình ảnh bên dưới để giúp hình dung thuật toán.

<div style="text-align: center;">
  <img src="manhattan-mst-sweep-line-1.png" alt="manhattan-mst-sweep">
  *Bằng màu đen với một mũi tên, bạn có thể thấy hướng của đường quét. Tất cả các điểm bên dưới các đường này nằm trong tập hợp hoạt động, và các điểm phía trên vẫn chưa được xử lý. Bằng màu xanh lá, ta thấy các điểm nằm trong góc phần tám của điểm được xử lý. Bằng màu đỏ, các điểm không nằm trong góc phần tám được tìm kiếm.*
</div>

<div style="text-align: center;">
  <img src="manhattan-mst-sweep-line-2.png" alt="manhattan-mst-sweep">
  *Trong hình ảnh này, ta thấy tập hợp hoạt động sau khi xử lý điểm $p$. Lưu ý rằng $2$ điểm xanh lá của hình ảnh trước có $p$ trong góc phần tám bắc-đông-bắc của chúng và không còn trong tập hợp hoạt động nữa, vì chúng đã tìm được hàng xóm gần nhất.*
</div>

Khi ta thêm một điểm mới $p$, đối với mỗi điểm $s$ có nó trong góc phần tám của mình, ta có thể an toàn gán $p$ là hàng xóm gần nhất. Điều này đúng vì khoảng cách của chúng là $d(p,s) = |x_p - x_s| + |y_p - y_s| = (x_p + y_p) - (x_s + y_s)$, vì $p$ nằm trong góc phần tám bắc-đông-bắc. Vì tất cả các điểm tiếp theo sẽ không có giá trị $x + y$ nhỏ hơn do bước sắp xếp, $p$ được đảm bảo có khoảng cách nhỏ hơn. Sau đó ta có thể xóa tất cả các điểm như vậy khỏi tập hợp hoạt động, và cuối cùng thêm $p$ vào tập hợp hoạt động.

Câu hỏi tiếp theo là làm sao tìm hiệu quả những điểm $s$ nào có $p$ trong góc phần tám bắc-đông-bắc. Tức là, những điểm $s$ nào thỏa mãn:

- $x_s \leq x_p$
- $x_p - y_p < x_s - y_s$

Vì không có điểm nào trong tập hợp hoạt động nằm trong vùng $R_1$ của một điểm khác, ta cũng có rằng đối với hai điểm $q_1$ và $q_2$ trong tập hợp hoạt động, $x_{q_1} \neq x_{q_2}$ và thứ tự của chúng ngụ ý $x_{q_1} < x_{q_2} \implies x_{q_1} - y_{q_1} \leq x_{q_2} - y_{q_2}$.

Bạn có thể thử hình dung điều này trên các hình ảnh trên bằng cách nghĩ về thứ tự của $x - y$ như một "đường quét" đi từ tây bắc đến đông nam, nên vuông góc với đường được vẽ.

Điều này có nghĩa là nếu ta giữ tập hợp hoạt động được sắp xếp theo $x$, các ứng viên $s$ được đặt liên tiếp. Sau đó ta có thể tìm $x_s \leq x_p$ lớn nhất và xử lý các điểm theo thứ tự giảm dần của $x$ cho đến khi điều kiện thứ hai $x_p - y_p < x_s - y_s$ bị phá vỡ (thực tế ta có thể cho phép $x_p - y_p = x_s - y_s$ và điều đó xử lý trường hợp các điểm có tọa độ bằng nhau). Lưu ý rằng vì ta xóa khỏi tập hợp ngay sau khi xử lý, điều này sẽ có độ phức tạp khấu hao $O(n \log(n))$.
Bây giờ khi đã có điểm gần nhất theo hướng đông bắc, ta xoay các điểm và lặp lại. Có thể chứng minh rằng thực tế ta cũng tìm theo cách này điểm gần nhất theo hướng tây nam, nên ta chỉ cần lặp 4 lần, thay vì 8.

Tóm lại, ta:

- Sắp xếp các điểm theo $x + y$ theo thứ tự không giảm;
- Đối với mỗi điểm, ta lặp qua tập hợp hoạt động bắt đầu với điểm có $x$ lớn nhất sao cho $x \leq x_p$, và ta phá vỡ vòng lặp nếu $x_p - y_p \geq x_s - y_s$. Đối với mỗi điểm hợp lệ $s$, ta thêm cạnh $(s,p, d(s,p))$ vào danh sách của mình;
- Ta thêm điểm $p$ vào tập hợp hoạt động;
- Xoay các điểm và lặp lại cho đến khi ta lặp qua tất cả các góc phần tám.
- Áp dụng thuật toán Kruskal trong danh sách các cạnh để có MST.

Dưới đây bạn có thể tìm thấy một cài đặt, dựa trên cài đặt từ [KACTL](https://github.com/kth-competitive-programming/kactl/blob/main/content/geometry/ManhattanMST.h).

```{.cpp file=manhattan_mst}
struct point {
    long long x, y;
};

// Returns a list of edges in the format (weight, u, v). 
// Passing this list to Kruskal algorithm will give the Manhattan MST.
vector<tuple<long long, int, int>> manhattan_mst_edges(vector<point> ps) {
    vector<int> ids(ps.size());
    iota(ids.begin(), ids.end(), 0);
    vector<tuple<long long, int, int>> edges;
    for (int rot = 0; rot < 4; rot++) { // for every rotation
        sort(ids.begin(), ids.end(), [&](int i, int j){
            return (ps[i].x + ps[i].y) < (ps[j].x + ps[j].y);
        });
        map<int, int, greater<int>> active; // (xs, id)
        for (auto i : ids) {
            for (auto it = active.lower_bound(ps[i].x); it != active.end();
            active.erase(it++)) {
                int j = it->second;
                if (ps[i].x - ps[i].y > ps[j].x - ps[j].y) break;
                assert(ps[i].x >= ps[j].x && ps[i].y >= ps[j].y);
                edges.push_back({(ps[i].x - ps[j].x) + (ps[i].y - ps[j].y), i, j});
            }
            active[ps[i].x] = i;
        }
        for (auto &p : ps) { // rotate
            if (rot & 1) p.x *= -1;
            else swap(p.x, p.y);
        }
    }
    return edges;
}
```

## Các bài tập { #problems }
 * [AtCoder Beginner Contest 178E - Dist Max](https://atcoder.jp/contests/abc178/tasks/abc178_e)
 * [CodeForces 1093G - Multidimensional Queries](https://codeforces.com/contest/1093/problem/G)
 * [CodeForces 944F - Game with Tokens](https://codeforces.com/contest/944/problem/F)
 * [AtCoder Code Festival 2017D - Four Coloring](https://atcoder.jp/contests/code-festival-2017-quala/tasks/code_festival_2017_quala_d)
 * [The 2023 ICPC Asia EC Regionals Online Contest (I) - J. Minimum Manhattan Distance](https://codeforces.com/gym/104639/problem/J)
 * [Petrozavodsk Winter Training Camp 2016 Contest 4 - B. Airports](https://codeforces.com/group/eqgxxTNwgd/contest/100959/attachments)
