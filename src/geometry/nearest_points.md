---
tags:
  - Translated
e_maxx_link: nearest_points
---

# Tìm cặp điểm gần nhau nhất { #finding-the-nearest-pair-of-points }

## Đề bài { #problem-statement }

Cho $n$ điểm trên mặt phẳng. Mỗi điểm $p_i$ được xác định bởi tọa độ $(x_i,y_i)$. Cần tìm trong chúng hai điểm sao cho khoảng cách giữa chúng là nhỏ nhất:

$$ \min_{\scriptstyle i, j=0 \ldots n-1,\atop \scriptstyle i \neq j } \rho (p_i, p_j). $$

Ta dùng khoảng cách Euclid thông thường:

$$ \rho (p_i,p_j) = \sqrt{(x_i-x_j)^2 + (y_i-y_j)^2} .$$

Thuật toán đơn giản — duyệt mọi cặp và tính khoảng cách cho từng cặp — chạy trong $O(n^2)$.

Thuật toán chạy trong thời gian $O(n \log n)$ được mô tả dưới đây. Thuật toán này do Shamos và Hoey đề xuất năm 1975. (Nguồn: Ch. 5 Notes của _Algorithm Design_ của Kleinberg & Tardos, xem thêm [ở đây](https://ieeexplore.ieee.org/abstract/document/4567872)) Preparata và Shamos cũng chứng minh rằng thuật toán này là tối ưu trong mô hình cây quyết định.

## Thuật toán { #algorithm }
Ta xây dựng thuật toán theo sơ đồ chung của các thuật toán **chia và trị**: thuật toán được thiết kế như một hàm đệ quy, nhận một tập điểm; hàm đệ quy này chia tập đó làm đôi, gọi chính nó đệ quy trên mỗi nửa, rồi thực hiện một số phép toán để kết hợp các đáp án. Phép kết hợp gồm việc phát hiện các trường hợp một điểm của lời giải tối ưu rơi vào một nửa, còn điểm kia rơi vào nửa kia (trong trường hợp này, các lời gọi đệ quy từ mỗi nửa không thể tự phát hiện cặp đó). Khó khăn chính, như mọi khi với thuật toán chia và trị, nằm ở việc cài đặt hiệu quả giai đoạn gộp. Nếu hàm đệ quy nhận một tập $n$ điểm, thì giai đoạn gộp phải chạy không quá $O(n)$, khi đó tiệm cận của toàn bộ thuật toán $T(n)$ sẽ được tìm từ phương trình:

$$T(n) = 2T(n/2) + O(n).$$

Lời giải của phương trình này, như đã biết, là $T(n) = O(n \log n).$

Vậy, ta đi vào việc xây dựng thuật toán. Để sau này đạt được cài đặt hiệu quả cho giai đoạn gộp, ta sẽ chia tập điểm thành hai tập con theo tọa độ $x$ của chúng: thực chất ta vẽ một đường thẳng đứng chia tập điểm thành hai tập con có kích thước xấp xỉ bằng nhau. Tiện lợi nhất là chia như sau: sắp xếp các điểm theo cách chuẩn như các cặp số, tức là:

$$p_i < p_j \Longleftrightarrow (x_i < x_j) \lor \Big(\left(x_i = x_j\right) \wedge \left(y_i < y_j \right) \Big) $$

Rồi lấy điểm ở giữa sau khi sắp xếp $p_m (m = \lfloor n/2 \rfloor)$, và tất cả các điểm trước nó cùng chính $p_m$ được gán vào nửa thứ nhất, còn tất cả các điểm sau nó — vào nửa thứ hai:

$$A_1 = \{p_i \ | \ i = 0 \ldots m \}$$

$$A_2 = \{p_i \ | \ i = m + 1 \ldots n-1 \}.$$

Bây giờ, gọi đệ quy trên mỗi tập $A_1$ và $A_2$, ta sẽ tìm được các đáp án $h_1$ và $h_2$ cho mỗi nửa. Và lấy giá trị tốt hơn trong hai: $h = \min(h_1, h_2)$.

Giờ ta cần làm **giai đoạn gộp**, tức ta cố tìm các cặp điểm mà khoảng cách giữa chúng nhỏ hơn $h$, một điểm nằm trong $A_1$ và điểm kia nằm trong $A_2$.
Rõ ràng chỉ cần xét những điểm cách đường thẳng đứng một khoảng nhỏ hơn $h$, tức tập $B$ các điểm được xét ở giai đoạn này bằng:

$$B = \{ p_i\ | \ | x_i - x_m\ | < h \}.$$

Với mỗi điểm trong tập $B$, ta cố tìm các điểm gần nó hơn $h$. Ví dụ, chỉ cần xét những điểm có tọa độ $y$ chênh nhau không quá $h$. Hơn nữa, không có ý nghĩa khi xét những điểm có tọa độ $y$ lớn hơn tọa độ $y$ của điểm hiện tại. Vì vậy, với mỗi điểm $p_i$ ta định nghĩa tập các điểm được xét $C(p_i)$ như sau:

$$C(p_i) = \{ p_j\ |\ p_j \in B,\ \ y_i - h < y_j \le y_i \}.$$

Nếu sắp xếp các điểm của tập $B$ theo tọa độ $y$, ta sẽ rất dễ tìm $C(p_i)$: đó là vài điểm liên tiếp ngay trước điểm $p_i$.

Vậy, theo ký hiệu mới, **giai đoạn gộp** trông như sau: dựng tập $B$, sắp xếp các điểm trong nó theo tọa độ $y$, rồi với mỗi điểm $p_i \in B$ xét tất cả các điểm $p_j \in C(p_i)$, và với mỗi cặp $(p_i,p_j)$ tính khoảng cách và so với khoảng cách tốt nhất hiện tại.

Thoạt nhìn, đây vẫn là một thuật toán chưa tối ưu: hình như kích thước các tập $C(p_i)$ sẽ cỡ $n$, và tiệm cận cần thiết sẽ không đạt được. Tuy nhiên, một cách đáng ngạc nhiên, có thể chứng minh rằng kích thước của mỗi tập $C(p_i)$ là một đại lượng $O(1)$, tức không vượt quá một hằng số nhỏ nào đó bất kể bản thân các điểm. Chứng minh tính chất này được đưa ra ở mục tiếp theo.

Cuối cùng, ta chú ý đến các phép sắp xếp mà thuật toán trên chứa: thứ nhất, sắp xếp theo cặp $(x, y)$, và thứ hai, sắp xếp các phần tử của tập $B$ theo $y$. Thực tế, cả hai phép sắp xếp này bên trong hàm đệ quy đều có thể loại bỏ (nếu không ta sẽ không đạt được ước lượng $O(n)$ cho **giai đoạn gộp**, và tiệm cận tổng quát của thuật toán sẽ là $O(n \log^2 n)$). Dễ dàng bỏ phép sắp xếp thứ nhất — chỉ cần thực hiện nó trước khi bắt đầu đệ quy: suy cho cùng, bản thân các phần tử không đổi bên trong đệ quy, nên không cần sắp xếp lại. Với phép sắp xếp thứ hai thì khó hơn một chút, thực hiện nó từ trước sẽ không được. Nhưng, nhớ lại thuật toán merge sort cũng hoạt động theo nguyên lý chia và trị, ta có thể đơn giản nhúng phép sắp xếp này vào đệ quy của mình. Cho hàm đệ quy, nhận một tập điểm nào đó (như ta nhớ, đã sắp xếp theo cặp $(x, y)$), trả về chính tập đó nhưng đã sắp xếp theo tọa độ $y$. Để làm việc đó, chỉ cần gộp (trong $O(n)$) hai kết quả do các lời gọi đệ quy trả về. Kết quả sẽ là một tập đã sắp xếp theo tọa độ $y$.

## Đánh giá tiệm cận { #evaluation-of-the-asymptotics }

Để chứng minh thuật toán trên thực sự chạy trong $O(n \log n)$, ta cần chứng minh tính chất sau: $|C(p_i)| = O(1)$.

Vậy, hãy xét một điểm $p_i$ nào đó; nhớ lại rằng tập $C(p_i)$ là tập các điểm có tọa độ $y$ nằm trong đoạn $[y_i-h; y_i]$, và hơn nữa, theo tọa độ $x$, bản thân điểm $p_i$ và tất cả các điểm của tập $C(p_i)$ nằm trong một dải rộng $2h$. Nói cách khác, các điểm ta đang xét $p_i$ và $C(p_i)$ nằm trong một hình chữ nhật kích thước $2h \times h$.

Bài toán của ta là ước lượng số điểm tối đa có thể nằm trong hình chữ nhật $2h \times h$ này; qua đó ước lượng kích thước tối đa của tập $C(p_i)$. Đồng thời, khi đánh giá ta không được quên rằng có thể có các điểm trùng nhau.

Nhớ rằng $h$ thu được từ kết quả của hai lời gọi đệ quy — trên các tập $A_1$ và $A_2$, và $A_1$ chứa các điểm bên trái đường phân hoạch và một phần nằm trên nó, $A_2$ chứa các điểm còn lại của đường phân hoạch và các điểm bên phải nó. Với bất kỳ cặp điểm nào từ $A_1$, cũng như từ $A_2$, khoảng cách không thể nhỏ hơn $h$ — nếu không thì nghĩa là hàm đệ quy hoạt động sai.

Để ước lượng số điểm tối đa trong hình chữ nhật $2h \times h$, ta chia nó thành hai hình vuông $h \times h$: hình vuông thứ nhất chứa tất cả các điểm $C(p_i) \cap A_1$, và hình vuông thứ hai chứa tất cả phần còn lại, tức $C(p_i) \cap A_2$. Từ các lập luận trên suy ra rằng trong mỗi hình vuông này, khoảng cách giữa hai điểm bất kỳ ít nhất là $h$.

Ta chứng minh rằng có tối đa bốn điểm trong mỗi hình vuông. Ví dụ, có thể làm như sau: chia hình vuông thành $4$ hình vuông con cạnh $h/2$. Khi đó mỗi hình vuông con không thể chứa quá một điểm (vì ngay cả đường chéo cũng chỉ bằng $h / \sqrt{2}$, nhỏ hơn $h$). Vì vậy, toàn bộ hình vuông không thể có quá $4$ điểm.

Vậy, ta đã chứng minh rằng trong hình chữ nhật $2h \times h$ không thể có quá $4 \cdot 2 = 8$ điểm, và do đó kích thước của tập $C(p_i)$ không thể vượt quá $7$, như yêu cầu.

## Cài đặt { #implementation }

Ta đưa vào một cấu trúc dữ liệu để lưu một điểm (tọa độ và một số) cùng các toán tử so sánh cần cho hai kiểu sắp xếp:

```{.cpp file=nearest_pair_def}
struct pt {
    int x, y, id;
};

struct cmp_x {
    bool operator()(const pt & a, const pt & b) const {
        return a.x < b.x || (a.x == b.x && a.y < b.y);
    }
};
 
struct cmp_y {
    bool operator()(const pt & a, const pt & b) const {
        return a.y < b.y;
    }
};
 
int n;
vector<pt> a;
```

Để cài đặt đệ quy thuận tiện, ta đưa vào hàm phụ trợ upd_ans(), hàm sẽ tính khoảng cách giữa hai điểm và kiểm tra xem nó có tốt hơn đáp án hiện tại không:

```{.cpp file=nearest_pair_update}
double mindist;
pair<int, int> best_pair;
 
void upd_ans(const pt & a, const pt & b) {
    double dist = sqrt((a.x - b.x)*(a.x - b.x) + (a.y - b.y)*(a.y - b.y));
    if (dist < mindist) {
        mindist = dist;
        best_pair = {a.id, b.id};
    }
}
```

Cuối cùng là cài đặt của chính phần đệ quy. Giả định rằng trước khi gọi nó, mảng $a[]$ đã được sắp xếp theo tọa độ $x$. Trong đệ quy ta chỉ truyền hai con trỏ $l, r$, cho biết nó phải tìm đáp án cho $a[l \ldots r)$. Nếu khoảng cách giữa $r$ và $l$ quá nhỏ, phải dừng đệ quy, và thực hiện thuật toán đơn giản để tìm cặp gần nhau nhất, rồi sắp xếp mảng con theo tọa độ $y$.

Để gộp hai tập điểm nhận được từ các lời gọi đệ quy thành một (đã sắp xếp theo tọa độ $y$), ta dùng hàm $merge()$ chuẩn của STL, và tạo một bộ đệm phụ trợ $t[]$ (một cho tất cả các lời gọi đệ quy). (Dùng inplace_merge() là không thực tế vì nói chung nó không chạy trong thời gian tuyến tính.)

Cuối cùng, tập $B$ được lưu trong chính mảng $t$.

```{.cpp file=nearest_pair_rec}
vector<pt> t;

void rec(int l, int r) {
    if (r - l <= 3) {
        for (int i = l; i < r; ++i) {
            for (int j = i + 1; j < r; ++j) {
                upd_ans(a[i], a[j]);
            }
        }
        sort(a.begin() + l, a.begin() + r, cmp_y());
        return;
    }

    int m = (l + r) >> 1;
    int midx = a[m].x;
    rec(l, m);
    rec(m, r);

    merge(a.begin() + l, a.begin() + m, a.begin() + m, a.begin() + r, t.begin(), cmp_y());
    copy(t.begin(), t.begin() + r - l, a.begin() + l);

    int tsz = 0;
    for (int i = l; i < r; ++i) {
        if (abs(a[i].x - midx) < mindist) {
            for (int j = tsz - 1; j >= 0 && a[i].y - t[j].y < mindist; --j)
                upd_ans(a[i], t[j]);
            t[tsz++] = a[i];
        }
    }
}
```

Nhân tiện, nếu mọi tọa độ đều là số nguyên, thì trong lúc đệ quy ta có thể không chuyển sang giá trị phân số, và lưu trong $mindist$ bình phương của khoảng cách nhỏ nhất.

Trong chương trình chính, đệ quy nên được gọi như sau:

```{.cpp file=nearest_pair_main}
t.resize(n);
sort(a.begin(), a.end(), cmp_x());
mindist = 1E20;
rec(0, n);
```

## Các thuật toán ngẫu nhiên thời gian tuyến tính { #linear-time-randomized-algorithms }

### Thuật toán ngẫu nhiên có thời gian kỳ vọng tuyến tính { #a-randomized-algorithm-with-linear-expected-time }

Một cách khác, ban đầu do Rabin đề xuất năm 1976, xuất phát từ một ý tưởng rất đơn giản để cải thiện thời gian chạy theo kiểu heuristic: ta có thể chia mặt phẳng thành lưới $d \times d$ hình vuông, khi đó chỉ cần thử khoảng cách giữa các điểm cùng ô hoặc ô kề nhau (trừ khi mọi hình vuông đều tách rời nhau, nhưng ta sẽ tránh điều đó bằng thiết kế), vì mọi cặp khác đều có khoảng cách lớn hơn cặp hai điểm trong cùng một hình vuông.

<div style="text-align: center;">
    <img src="nearest_points_blocks_example.png" alt="Ví dụ về chiến lược hình vuông" width="350px">
</div>


Ta chỉ xét các hình vuông chứa ít nhất một điểm. Ký hiệu $n_1, n_2, \dots, n_k$ là số điểm trong mỗi hình vuông trong $k$ hình vuông còn lại. Giả sử có ít nhất hai điểm nằm trong cùng một hình vuông hoặc trong các hình vuông kề nhau, và không có điểm trùng nhau, độ phức tạp thời gian là $\Theta\!\left(\sum\limits_{i=1}^k n_i^2\right)$. Ta có thể tìm các điểm trùng nhau trong thời gian tuyến tính kỳ vọng bằng bảng băm, và nếu đúng là có, đáp án chính là cặp đó.

??? info "Chứng minh"
	Với hình vuông thứ $i$ chứa $n_i$ điểm, số cặp bên trong là $\Theta(n_i^2)$. Nếu hình vuông thứ $i$ kề với hình vuông thứ $j$, thì ta cũng thực hiện $n_i n_j \le \max(n_i, n_j)^2 \le n_i^2 + n_j^2$ phép so sánh khoảng cách. Chú ý mỗi hình vuông có tối đa $8$ hình vuông kề, nên ta có thể chặn tổng mọi phép so sánh bởi $\Theta(\sum_{i=1}^{k} n_i^2)$. $\quad \blacksquare$

Bây giờ ta cần quyết định đặt $d$ sao cho nó tối thiểu hóa $\Theta\!\left(\sum\limits_{i=1}^k n_i^2\right)$.

####  Chọn d { #choosing-d }

Ta cần $d$ là một xấp xỉ của khoảng cách nhỏ nhất $d$. Richard Lipton đề xuất lấy mẫu $n$ khoảng cách một cách ngẫu nhiên và chọn $d$ là nhỏ nhất trong các khoảng cách đó làm xấp xỉ cho $d$. Bây giờ ta chứng minh rằng thời gian chạy kỳ vọng của thuật toán là tuyến tính.

??? info "Chứng minh"
	Hãy tưởng tượng sự phân bố các điểm trong các hình vuông với một lựa chọn $d$ cụ thể, gọi là $x$. Xem $d$ là một biến ngẫu nhiên, thu được từ việc lấy mẫu các khoảng cách của ta. Định nghĩa $C(x) := \sum_{i=1}^{k(x)} n_i(x)^2$ là ước lượng chi phí cho một sự phân bố cụ thể khi ta chọn $d=x$. Bây giờ, định nghĩa $\lambda(x)$ sao cho $C(x) = \lambda(x) \, n$. Xác suất để lựa chọn $x$ đó sống sót qua việc lấy mẫu $n$ khoảng cách độc lập là bao nhiêu? Nếu một cặp trong các cặp được lấy mẫu có khoảng cách nhỏ hơn $x$, sự phân bố này sẽ bị thay bằng $d$ nhỏ hơn. Bên trong một hình vuông, khoảng $1/16$ các cặp sẽ cho ra khoảng cách nhỏ hơn (tưởng tượng bốn hình vuông con trong mỗi hình vuông; dùng nguyên lý Dirichlet, ít nhất một hình vuông con có $n_i/4$ điểm), nên ta có khoảng $\sum_{i=1}^{k} {n_i/4 \choose 2} \approx \sum_{i=1}^{k} \frac{1}{16} {n_i \choose 2}$ cặp cho ra $d$ cuối cùng nhỏ hơn. Tức là, xấp xỉ, $\frac{1}{32} \sum_{i=1}^{k} n_i^2 = \frac{1}{32} \lambda(x) n$. Mặt khác, có khoảng $\frac{1}{2} n^2$ cặp có thể được lấy mẫu. Xác suất lấy mẫu được một cặp có khoảng cách nhỏ hơn $x$ ít nhất là (xấp xỉ)

	$$\frac{\lambda(x) \, n / 32}{n^2 / 2} = \frac{\lambda(x)/16}{n}$$

	nên xác suất có ít nhất một cặp như vậy được chọn trong $n$ vòng (và do đó tìm được $d$ nhỏ hơn) là

	$$1 - \left(1 - \frac{\lambda(x)/16}{n}\right)^n \ge 1 - e^{-\lambda(x)/16}$$

	(ta đã dùng $(1 + x)^n \le e^{xn}$ với mọi số thực $x$, xem [bất đẳng thức Bernoulli](https://en.wikipedia.org/wiki/Bernoulli%27s_inequality#Related_inequalities)). <br> Chú ý giá trị này tiến tới $1$ theo hàm mũ khi $\lambda(x)$ tăng. Điều này gợi ý rằng $\lambda$ sẽ nhỏ với $d$ được chọn kém.


	Ta đã chứng minh $\Pr(d \le x) \ge 1 - e^{-\lambda(x)/16}$, tương đương $\Pr(d \ge x) \le e^{-\lambda(x)/16}$. Ta cần biết $\Pr(\lambda(d) \ge \text{một giá trị nào đó})$ để ước lượng giá trị kỳ vọng của nó. Ta nhận thấy $\lambda(d) \ge \lambda(x) \iff d \ge x$. Lý do là làm các hình vuông nhỏ hơn chỉ giảm số điểm trong mỗi hình vuông (chia các điểm sang các hình vuông khác), và điều này tiếp tục làm giảm tổng bình phương. Vì vậy,

	$$\Pr(\lambda(d) \ge \lambda(x)) = \Pr(d \ge x) \le e^{-\lambda(x)/16} \implies \Pr(\lambda(d) \ge t) \le e^{-t/16} \implies \mathbb{E}[\lambda(d)] \le \int_{0}^{+\infty} e^{-t/16} \, \mathrm{d}t = 16$$

	(ta đã dùng $E[X] = \int_0^{+\infty} \Pr(X \ge x) \, \mathrm{d}x$, xem [chứng minh trên Stackexchange](https://math.stackexchange.com/a/1690829)).

	Cuối cùng, $\mathbb{E}[C(d)] = \mathbb{E}[\lambda(d) \, n] \le 16n$, và thời gian chạy kỳ vọng là $O(n)$, với hệ số hằng hợp lý. $\quad \blacksquare$

#### Cài đặt thuật toán { #implementation-of-the-algorithm }

Ưu điểm của thuật toán này là dễ cài đặt, nhưng vẫn có hiệu năng tốt trong thực tế. Trước tiên ta lấy mẫu $n$ khoảng cách và đặt $d$ là nhỏ nhất trong các khoảng cách đó. Rồi chèn các điểm vào các "ô" bằng bảng băm từ tọa độ 2D tới vector các điểm. Cuối cùng, chỉ cần tính khoảng cách giữa các cặp cùng ô và các cặp ô kề nhau. Các phép toán của bảng băm có chi phí thời gian kỳ vọng $O(1)$, nên thuật toán của ta giữ chi phí thời gian kỳ vọng $O(n)$ với hằng số tăng lên.

Xem [submission này](https://judge.yosupo.jp/submission/309605) trên Library Checker.

```{.cpp file=nearest_pair_randomized}
#include <bits/stdc++.h>
using namespace std;


using ll = long long;
using ld = long double;


struct pt {
	ll x, y;
	pt() {}
	pt(ll x_, ll y_) : x(x_), y(y_) {}
	void read() {
		cin >> x >> y;
	}
};

bool operator==(const pt& a, const pt& b) {
    return a.x == b.x and a.y == b.y;
}


struct CustomHashPoint {
	size_t operator()(const pt& p) const {
		static const uint64_t C = chrono::steady_clock::now().time_since_epoch().count();
		return C ^ ((p.x << 32) ^ p.y);
	}
};


ll dist2(pt a, pt b) {
	ll dx = a.x - b.x;
	ll dy = a.y - b.y;
	return dx*dx + dy*dy;
}


pair<int,int> closest_pair_of_points(vector<pt> P) {
    int n = int(P.size());
    assert(n >= 2);

    // if there is a duplicated point, we have the solution
    unordered_map<pt,int,CustomHashPoint> previous;
    for (int i = 0; i < int(P.size()); ++i) {
        auto it = previous.find(P[i]);
        if (it != previous.end()) {
            return {it->second, i};
        }
        previous[P[i]] = i;
    }

	unordered_map<pt,vector<int>,CustomHashPoint> grid;
	grid.reserve(n);

	mt19937 rd(chrono::system_clock::now().time_since_epoch().count());
	uniform_int_distribution<int> dis(0, n-1);

	ll d2 = dist2(P[0], P[1]);
	pair<int,int> closest = {0, 1};

	auto candidate_closest = [&](int i, int j) -> void {
		ll ab2 = dist2(P[i], P[j]);
		if (ab2 < d2) {
			d2 = ab2;
			closest = {i, j};
		}
	};

	for (int i = 0; i < n; ++i) {
		int j = dis(rd);
		int k = dis(rd);
		while (j == k) k = dis(rd);
		candidate_closest(j, k);
	}

	ll d = ll( sqrt(ld(d2)) + 1 );

	for (int i = 0; i < n; ++i) {
		grid[{P[i].x/d, P[i].y/d}].push_back(i);
	}

	// same block
	for (const auto& it : grid) {
		int k = int(it.second.size());
		for (int i = 0; i < k; ++i) {
			for (int j = i+1; j < k; ++j) {
				candidate_closest(it.second[i], it.second[j]);
			}
		}
	}
 
	// adjacent blocks
	for (const auto& it : grid) {
		auto coord = it.first;
		for (int dx = 0; dx <= 1; ++dx) {
			for (int dy = -1; dy <= 1; ++dy) {
				if (dx == 0 and dy == 0) continue;
				pt neighbour = pt(
					coord.x  + dx, 
					coord.y + dy
                );
				for (int i : it.second) {
					if (not grid.count(neighbour)) continue;
					for (int j : grid.at(neighbour)) {
						candidate_closest(i, j);
					}
				}
			}
		}
	}

	return closest;
}
```


### Một thuật toán ngẫu nhiên thời gian kỳ vọng tuyến tính khác { #an-alternative-randomized-linear-expected-time-algorithm }

Bây giờ ta giới thiệu một thuật toán ngẫu nhiên khác, ít thực dụng hơn nhưng rất dễ chứng minh nó chạy trong thời gian kỳ vọng tuyến tính.

- Xáo trộn ngẫu nhiên $n$ điểm
- Lấy $\delta := \operatorname{dist}(p_1, p_2)$
- Chia mặt phẳng thành các hình vuông cạnh $\delta/2$
- Với $i = 1,2,\dots,n$:
	- Lấy hình vuông tương ứng với $p_i$
	- Duyệt qua $25$ hình vuông trong phạm vi hai bước từ hình vuông của ta trong lưới các hình vuông chia mặt phẳng
	- Nếu có $p_j$ nào đó trong các hình vuông đó thỏa $\operatorname{dist}(p_j, p_i) < \delta$, thì
		- Tính lại phép chia và các hình vuông với $\delta := \operatorname{dist}(p_j, p_i)$
		- Lưu các điểm $p_1, \dots, p_i$ vào các hình vuông tương ứng
	- ngược lại, lưu $p_i$ vào hình vuông tương ứng
- xuất $\delta$

Tính đúng đắn suy ra từ việc tại mọi thời điểm ta đã có một cặp nào đó với khoảng cách $\delta$, nên ta chỉ cần tìm các cặp mới có khoảng cách nhỏ hơn $\delta$. Vì mỗi hình vuông có cạnh $\delta/2$, một cặp ứng viên có thể cách nhau tối đa $2$ hình vuông, nên với một điểm cho trước ta kiểm tra ứng viên trong $25$ hình vuông xung quanh. Bất kỳ điểm nào trong hình vuông xa hơn sẽ luôn cho khoảng cách lớn hơn $\delta$.

Dù thuật toán này trông có vẻ chậm vì phải tính lại mọi thứ nhiều lần, ta có thể chứng minh tổng chi phí kỳ vọng là tuyến tính.

??? info "Chứng minh"
	Gọi $X_i$ là biến ngẫu nhiên bằng $1$ khi điểm $p_i$ gây ra thay đổi $\delta$ và việc tính lại các cấu trúc dữ liệu, và $0$ nếu không. Dễ chứng minh chi phí là $O(n + \sum_{i=1}^{n} i X_i)$, vì ở bước thứ $i$ ta chỉ xét $i$ điểm đầu. Tuy nhiên, hóa ra $\Pr(X_i = 1) \le \frac{2}{i}$. Lý do là ở bước thứ $i$, $\delta$ là khoảng cách của cặp gần nhau nhất trong $\{p_1,\dots,p_i\}$, và $\Pr(X_i = 1)$ là xác suất $p_i$ thuộc cặp gần nhau nhất, điều chỉ xảy ra trong $2(i-1)$ cặp trong số $i(i-1)$ cặp khả dĩ (giả sử mọi khoảng cách đều khác nhau), nên xác suất nhiều nhất là $\frac{2(i-1)}{i(i-1)} = \frac{2}{i}$, vì trước đó ta đã xáo trộn các điểm đều.

	Vì vậy ta thấy chi phí kỳ vọng là

	$$O\!\left(n + \sum_{i=1}^{n} i \Pr(X_i = 1)\right) \le O\!\left(n + \sum_{i=1}^{n} i \frac{2}{i}\right) = O(3n) = O(n) \quad \quad \blacksquare$$


## Tổng quát hóa: tìm tam giác có chu vi nhỏ nhất { #generalization-finding-a-triangle-with-minimal-perimeter }

Thuật toán mô tả ở trên được tổng quát hóa thú vị sang bài toán này: trong một tập điểm cho trước, chọn ba điểm khác nhau sao cho tổng các khoảng cách đôi một giữa chúng là nhỏ nhất.

Thực tế, để giải bài này, thuật toán vẫn giữ nguyên: ta chia mặt phẳng thành hai nửa bởi đường thẳng đứng, gọi lời giải đệ quy trên cả hai nửa, chọn giá trị nhỏ nhất $minper$ trong các chu vi tìm được, dựng một dải có độ dày $minper / 2$, và duyệt qua mọi tam giác có thể cải thiện đáp án. (Lưu ý rằng tam giác có chu vi $\le minper$ có cạnh dài nhất $\le minper / 2$.)

## Bài tập luyện tập { #practice-problems }

* [UVA 10245 "The Closest Pair Problem" [difficulty: low]](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=1186)
* [SPOJ #8725 CLOPPAIR "Closest Point Pair" [difficulty: low]](https://www.spoj.com/problems/CLOPPAIR/)
* [CODEFORCES Team Olympiad Saratov - 2011 "Minimum amount" [difficulty: medium]](http://codeforces.com/contest/120/problem/J)
* [Google CodeJam 2009 Final "Min Perimeter" [difficulty: medium]](https://github.com/google/coding-competitions-archive/blob/main/codejam/2009/world_finals/min_perimeter/statement.pdf)
* [SPOJ #7029 CLOSEST "Closest Triple" [difficulty: medium]](https://www.spoj.com/problems/CLOSEST/)
* [TIMUS 1514 National Park [difficulty: medium]](https://acm.timus.ru/problem.aspx?space=1&num=1514)
