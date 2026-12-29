---
tags:
  - Translated
e_maxx_link: nearest_points
---

# Tìm cặp điểm gần nhất { #finding-the-nearest-pair-of-points }

## Phát biểu bài toán { #problem-statement }

Cho $n$ điểm trên mặt phẳng. Mỗi điểm $p_i$ được xác định bởi tọa độ $(x_i,y_i)$ của nó. Yêu cầu tìm trong số chúng hai điểm sao cho khoảng cách giữa chúng là nhỏ nhất:

$$ \min_{\scriptstyle i, j=0 \ldots n-1,\atop \scriptstyle i \neq j } \rho (p_i, p_j). $$

Ta lấy khoảng cách Euclid thông thường:

$$ \rho (p_i,p_j) = \sqrt{(x_i-x_j)^2 + (y_i-y_j)^2} .$$

Thuật toán tầm thường — lặp qua tất cả các cặp và tính khoảng cách cho mỗi cặp — hoạt động trong $O(n^2)$.

Thuật toán chạy trong thời gian $O(n \log n)$ được mô tả bên dưới. Thuật toán này được Shamos và Hoey đề xuất năm 1975. (Nguồn: Ch. 5 Notes của _Algorithm Design_ của Kleinberg & Tardos, xem thêm [ở đây](https://ieeexplore.ieee.org/abstract/document/4567872)) Preparata và Shamos cũng đã chứng minh rằng thuật toán này là tối ưu trong mô hình cây quyết định.

## Thuật toán { #algorithm }
Ta xây dựng thuật toán theo sơ đồ chung của các thuật toán **chia để trị**: thuật toán được thiết kế dưới dạng một hàm đệ quy, mà ta truyền vào một tập hợp các điểm; hàm đệ quy này chia tập hợp đó làm đôi, gọi chính nó một cách đệ quy trên mỗi nửa, và sau đó thực hiện một số phép toán để kết hợp các đáp án. Phép toán kết hợp gồm việc phát hiện các trường hợp khi một điểm của lời giải tối ưu rơi vào một nửa, và điểm kia rơi vào nửa kia (trong trường hợp này, các lời gọi đệ quy từ mỗi nửa không thể phát hiện cặp này một cách riêng lẻ). Khó khăn chính, như mọi khi trong trường hợp các thuật toán chia để trị, nằm ở việc cài đặt hiệu quả giai đoạn gộp. Nếu một tập hợp $n$ điểm được truyền vào hàm đệ quy, thì giai đoạn gộp nên hoạt động không quá $O(n)$, khi đó tiệm cận của toàn bộ thuật toán $T(n)$ sẽ được tìm từ phương trình:

$$T(n) = 2T(n/2) + O(n).$$

Lời giải của phương trình này, như đã biết, là $T(n) = O(n \log n).$

Vậy, ta tiến hành xây dựng thuật toán. Để đạt được cài đặt hiệu quả cho giai đoạn gộp trong tương lai, ta sẽ chia tập hợp các điểm thành hai tập con, theo tọa độ $x$ của chúng: Thực tế, ta vẽ một đường thẳng đứng chia tập hợp các điểm thành hai tập con có kích thước xấp xỉ bằng nhau. Thuận tiện nhất là thực hiện phân hoạch như vậy như sau: Ta sắp xếp các điểm theo cách chuẩn như các cặp số, tức là:

$$p_i < p_j \Longleftrightarrow (x_i < x_j) \lor \Big(\left(x_i = x_j\right) \wedge \left(y_i < y_j \right) \Big) $$

Sau đó lấy điểm giữa sau khi sắp xếp $p_m (m = \lfloor n/2 \rfloor)$, và tất cả các điểm trước nó cùng với chính $p_m$ được gán cho nửa thứ nhất, và tất cả các điểm sau nó — cho nửa thứ hai:

$$A_1 = \{p_i \ | \ i = 0 \ldots m \}$$

$$A_2 = \{p_i \ | \ i = m + 1 \ldots n-1 \}.$$

Bây giờ, gọi đệ quy trên mỗi tập $A_1$ và $A_2$, ta sẽ tìm các đáp án $h_1$ và $h_2$ cho mỗi nửa. Và lấy cái tốt nhất trong số chúng: $h = \min(h_1, h_2)$.

Bây giờ ta cần thực hiện một **giai đoạn gộp**, tức là ta cố gắng tìm các cặp điểm mà khoảng cách giữa chúng nhỏ hơn $h$ và một điểm nằm trong $A_1$ còn điểm kia nằm trong $A_2$.
Rõ ràng rằng chỉ cần xét những điểm cách đường thẳng đứng một khoảng nhỏ hơn $h$, tức là tập hợp $B$ của các điểm được xét ở giai đoạn này bằng:

$$B = \{ p_i\ | \ | x_i - x_m\ | < h \}.$$

Đối với mỗi điểm trong tập hợp $B$, ta cố tìm các điểm gần nó hơn $h$. Ví dụ, chỉ cần xét những điểm có tọa độ $y$ khác nhau không quá $h$. Hơn nữa, không có ý nghĩa khi xét những điểm có tọa độ $y$ lớn hơn tọa độ $y$ của điểm hiện tại. Như vậy, đối với mỗi điểm $p_i$ ta định nghĩa tập hợp các điểm được xét $C(p_i)$ như sau:

$$C(p_i) = \{ p_j\ |\ p_j \in B,\ \ y_i - h < y_j \le y_i \}.$$

Nếu ta sắp xếp các điểm của tập hợp $B$ theo tọa độ $y$, sẽ rất dễ tìm $C(p_i)$: đó là một số điểm liên tiếp phía trước điểm $p_i$.

Vậy, theo ký hiệu mới, **giai đoạn gộp** trông như thế này: xây dựng tập hợp $B$, sắp xếp các điểm trong nó theo tọa độ $y$, sau đó đối với mỗi điểm $p_i \in B$ xét tất cả các điểm $p_j \in C(p_i)$, và đối với mỗi cặp $(p_i,p_j)$ tính khoảng cách và so sánh với khoảng cách tốt nhất hiện tại.

Thoạt nhìn, đây vẫn là một thuật toán chưa tối ưu: dường như kích thước của các tập hợp $C(p_i)$ sẽ có bậc $n$, và tiệm cận yêu cầu sẽ không đạt được. Tuy nhiên, một cách đáng ngạc nhiên, có thể chứng minh rằng kích thước của mỗi tập hợp $C(p_i)$ là một đại lượng $O(1)$, tức là nó không vượt quá một hằng số nhỏ nào đó bất kể bản thân các điểm. Chứng minh sự thật này được trình bày trong phần tiếp theo.

Cuối cùng, ta chú ý đến việc sắp xếp mà thuật toán trên chứa: thứ nhất, sắp xếp theo các cặp $(x, y)$, và thứ hai, sắp xếp các phần tử của tập hợp $B$ theo $y$. Thực tế, cả hai phép sắp xếp này bên trong hàm đệ quy đều có thể loại bỏ (nếu không, ta sẽ không đạt được ước lượng $O(n)$ cho **giai đoạn gộp**, và tiệm cận chung của thuật toán sẽ là $O(n \log^2 n)$. Dễ dàng loại bỏ phép sắp xếp thứ nhất — chỉ cần thực hiện phép sắp xếp này trước khi bắt đầu đệ quy: suy cho cùng, bản thân các phần tử không thay đổi bên trong đệ quy, nên không cần sắp xếp lại. Với phép sắp xếp thứ hai thì khó thực hiện hơn một chút, thực hiện nó trước sẽ không hiệu quả. Nhưng, nhớ đến thuật toán merge sort, cũng hoạt động theo nguyên tắc chia để trị, ta có thể đơn giản nhúng phép sắp xếp này vào đệ quy của mình. Hãy để đệ quy, nhận một tập hợp các điểm nào đó (như ta nhớ, đã được sắp xếp theo các cặp $(x, y)$), trả về cùng tập hợp đó, nhưng được sắp xếp theo tọa độ $y$. Để làm điều này, chỉ cần gộp (trong $O(n)$) hai kết quả được trả về bởi các lời gọi đệ quy. Điều này sẽ cho kết quả là một tập hợp được sắp xếp theo tọa độ $y$.

## Đánh giá tiệm cận { #evaluation-of-the-asymptotics }

Để chứng minh rằng thuật toán trên thực sự chạy trong $O(n \log n)$, ta cần chứng minh sự thật sau: $|C(p_i)| = O(1)$.

Vậy, hãy xét một điểm $p_i$ nào đó; nhớ rằng tập hợp $C(p_i)$ là tập hợp các điểm có tọa độ $y$ nằm trong đoạn $[y_i-h; y_i]$, và hơn nữa, theo tọa độ $x$, bản thân điểm $p_i$ và tất cả các điểm của tập hợp $C(p_i)$ nằm trong dải có bề rộng $2h$. Nói cách khác, các điểm mà ta đang xét $p_i$ và $C(p_i)$ nằm trong một hình chữ nhật có kích thước $2h \times h$.

Nhiệm vụ của ta là ước lượng số điểm tối đa có thể nằm trong hình chữ nhật $2h \times h$ này; như vậy, ta ước lượng kích thước tối đa của tập hợp $C(p_i)$. Đồng thời, khi đánh giá, ta không được quên rằng có thể có các điểm trùng lặp.

Nhớ rằng $h$ thu được từ kết quả của hai lời gọi đệ quy — trên các tập hợp $A_1$ và $A_2$, và $A_1$ chứa các điểm bên trái đường phân hoạch và một phần trên nó, $A_2$ chứa các điểm còn lại của đường phân hoạch và các điểm bên phải nó. Đối với bất kỳ cặp điểm nào từ $A_1$, cũng như từ $A_2$, khoảng cách không thể nhỏ hơn $h$ — nếu không, nó sẽ có nghĩa là hàm đệ quy hoạt động không chính xác.

Để ước lượng số điểm tối đa trong hình chữ nhật $2h \times h$, ta chia nó thành hai hình vuông $h \times h$, hình vuông thứ nhất bao gồm tất cả các điểm $C(p_i) \cap A_1$, và hình vuông thứ hai chứa tất cả các điểm còn lại, tức là $C(p_i) \cap A_2$. Từ các lập luận trên suy ra rằng trong mỗi hình vuông này, khoảng cách giữa bất kỳ hai điểm nào ít nhất là $h$.

Ta chứng minh rằng có tối đa bốn điểm trong mỗi hình vuông. Ví dụ, điều này có thể được thực hiện như sau: chia hình vuông thành $4$ hình vuông con có cạnh $h/2$. Khi đó không thể có nhiều hơn một điểm trong mỗi hình vuông con này (vì ngay cả đường chéo cũng bằng $h / \sqrt{2}$, nhỏ hơn $h$). Do đó, không thể có nhiều hơn $4$ điểm trong toàn bộ hình vuông.

Vậy, ta đã chứng minh rằng trong một hình chữ nhật $2h \times h$ không thể có nhiều hơn $4 \cdot 2 = 8$ điểm, và do đó, kích thước của tập hợp $C(p_i)$ không thể vượt quá $7$, như yêu cầu.

## Cài đặt { #implementation }

Ta giới thiệu một cấu trúc dữ liệu để lưu trữ một điểm (tọa độ và một số) và các toán tử so sánh cần thiết cho hai loại sắp xếp:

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

Để cài đặt đệ quy một cách thuận tiện, ta giới thiệu một hàm phụ trợ upd_ans(), sẽ tính khoảng cách giữa hai điểm và kiểm tra xem nó có tốt hơn đáp án hiện tại hay không:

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

Cuối cùng, cài đặt của chính đệ quy. Giả sử rằng trước khi gọi nó, mảng $a[]$ đã được sắp xếp theo tọa độ $x$. Trong đệ quy, ta chỉ truyền hai con trỏ $l, r$, chỉ ra rằng nó nên tìm đáp án cho $a[l \ldots r)$. Nếu khoảng cách giữa $r$ và $l$ quá nhỏ, đệ quy phải được dừng lại, và thực hiện thuật toán tầm thường để tìm cặp gần nhất rồi sắp xếp mảng con theo tọa độ $y$.

Để gộp hai tập hợp các điểm nhận được từ các lời gọi đệ quy thành một (được sắp xếp theo tọa độ $y$), ta sử dụng hàm STL $merge()$ chuẩn, và tạo một bộ đệm phụ trợ $t[]$ (một cho tất cả các lời gọi đệ quy). (Sử dụng inplace_merge () là không thực tế vì nó nhìn chung không hoạt động trong thời gian tuyến tính.)

Cuối cùng, tập hợp $B$ được lưu trong cùng mảng $t$.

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

Nhân tiện, nếu tất cả các tọa độ là số nguyên, thì tại thời điểm đệ quy bạn có thể không cần chuyển sang giá trị phân số, và lưu trong $mindist$ bình phương của khoảng cách nhỏ nhất.

Trong chương trình chính, đệ quy nên được gọi như sau:

```{.cpp file=nearest_pair_main}
t.resize(n);
sort(a.begin(), a.end(), cmp_x());
mindist = 1E20;
rec(0, n);
```

## Các thuật toán ngẫu nhiên thời gian tuyến tính { #linear-time-randomized-algorithms }

### Một thuật toán ngẫu nhiên có thời gian kỳ vọng tuyến tính { #a-randomized-algorithm-with-linear-expected-time }

Một phương pháp thay thế, ban đầu do Rabin đề xuất năm 1976, xuất phát từ một ý tưởng rất đơn giản để cải thiện thời gian chạy một cách kinh nghiệm: Ta có thể chia mặt phẳng thành một lưới các hình vuông $d \times d$, sau đó chỉ cần kiểm tra khoảng cách giữa các điểm cùng ô hoặc các ô kề nhau (trừ khi tất cả các hình vuông bị ngắt kết nối với nhau, nhưng ta sẽ tránh điều này bằng thiết kế), vì bất kỳ cặp nào khác đều có khoảng cách lớn hơn hai điểm trong cùng một hình vuông.

<div style="text-align: center;">
    <img src="nearest_points_blocks_example.png" alt="Ví dụ về chiến lược các hình vuông" width="350px">
</div>


Ta sẽ chỉ xét các hình vuông chứa ít nhất một điểm. Ký hiệu bởi $n_1, n_2, \dots, n_k$ số điểm trong mỗi hình vuông trong số $k$ hình vuông còn lại. Giả sử có ít nhất hai điểm trong cùng một hình vuông hoặc các hình vuông kề nhau, và không có điểm trùng lặp, độ phức tạp thời gian là $\Theta\!\left(\sum\limits_{i=1}^k n_i^2\right)$. Ta có thể tìm các điểm trùng lặp trong thời gian kỳ vọng tuyến tính bằng cách sử dụng bảng băm, và trong trường hợp khẳng định, đáp án là cặp này.

??? info "Chứng minh"
	Đối với hình vuông thứ $i$ chứa $n_i$ điểm, số cặp bên trong là $\Theta(n_i^2)$. Nếu hình vuông thứ $i$ kề với hình vuông thứ $j$, thì ta cũng thực hiện $n_i n_j \le \max(n_i, n_j)^2 \le n_i^2 + n_j^2$ phép so sánh khoảng cách. Lưu ý rằng mỗi hình vuông có tối đa $8$ hình vuông kề nhau, nên ta có thể chặn trên tổng của tất cả các phép so sánh bởi $\Theta(\sum_{i=1}^{k} n_i^2)$. $\quad \blacksquare$

Bây giờ ta cần quyết định cách đặt $d$ sao cho nó tối thiểu hóa $\Theta\!\left(\sum\limits_{i=1}^k n_i^2\right)$.

####  Chọn d { #choosing-d }

Ta cần $d$ là một xấp xỉ của khoảng cách nhỏ nhất $d$. Richard Lipton đề xuất lấy mẫu $n$ khoảng cách một cách ngẫu nhiên và chọn $d$ là nhỏ nhất trong các khoảng cách này làm xấp xỉ cho $d$. Ta bây giờ chứng minh rằng thời gian chạy kỳ vọng của thuật toán là tuyến tính.

??? info "Chứng minh"
	Hãy tưởng tượng cách bố trí các điểm trong các hình vuông với một lựa chọn cụ thể của $d$, nói là $x$. Xét $d$ là một biến ngẫu nhiên, thu được từ việc lấy mẫu các khoảng cách của ta. Hãy định nghĩa $C(x) := \sum_{i=1}^{k(x)} n_i(x)^2$ là ước lượng chi phí cho một cách bố trí cụ thể khi ta chọn $d=x$. Bây giờ, hãy định nghĩa $\lambda(x)$ sao cho $C(x) = \lambda(x) \, n$. Xác suất mà một lựa chọn $x$ như vậy sống sót qua việc lấy mẫu $n$ khoảng cách độc lập là gì? Nếu một cặp đơn lẻ trong số các cặp được lấy mẫu có khoảng cách nhỏ hơn $x$, cách bố trí này sẽ bị thay thế bởi $d$ nhỏ hơn. Bên trong một hình vuông, khoảng $1/16$ của các cặp sẽ cho một khoảng cách nhỏ hơn (hãy tưởng tượng bốn hình vuông con trong mỗi hình vuông; sử dụng nguyên lý Dirichlet, ít nhất một hình vuông con có $n_i/4$ điểm), nên ta có khoảng $\sum_{i=1}^{k} {n_i/4 \choose 2} \approx \sum_{i=1}^{k} \frac{1}{16} {n_i \choose 2}$ cặp cho $d$ cuối cùng nhỏ hơn. Điều này, xấp xỉ, là $\frac{1}{32} \sum_{i=1}^{k} n_i^2 = \frac{1}{32} \lambda(x) n$. Mặt khác, có khoảng $\frac{1}{2} n^2$ cặp có thể được lấy mẫu. Ta có xác suất lấy mẫu một cặp có khoảng cách nhỏ hơn $x$ là ít nhất (xấp xỉ)
	
	$$\frac{\lambda(x) \, n / 32}{n^2 / 2} = \frac{\lambda(x)/16}{n}$$
	
	nên xác suất có ít nhất một cặp như vậy được chọn trong $n$ vòng (và do đó tìm được $d$ nhỏ hơn) là
	
	$$1 - \left(1 - \frac{\lambda(x)/16}{n}\right)^n \ge 1 - e^{-\lambda(x)/16}$$
	
	(ta đã sử dụng $(1 + x)^n \le e^{xn}$ đối với bất kỳ số thực $x$, kiểm tra [bất đẳng thức Bernoulli](https://en.wikipedia.org/wiki/Bernoulli%27s_inequality#Related_inequalities)). <br> Lưu ý rằng điều này tiến tới $1$ theo cấp số nhân khi $\lambda(x)$ tăng. Điều này gợi ý rằng $\lambda$ sẽ nhỏ đối với $d$ được chọn kém.
	
	
	Ta đã chứng minh rằng $\Pr(d \le x) \ge 1 - e^{-\lambda(x)/16}$, hay tương đương, $\Pr(d \ge x) \le e^{-\lambda(x)/16}$. Ta cần biết $\Pr(\lambda(d) \ge \text{something})$ để có thể ước lượng giá trị kỳ vọng của nó. Ta nhận thấy rằng $\lambda(d) \ge \lambda(x) \iff d \ge x$. Điều này là vì làm cho các hình vuông nhỏ hơn chỉ giảm số điểm trong mỗi hình vuông (chia các điểm thành các hình vuông khác), và điều này liên tục giảm tổng các bình phương. Do đó,
	
	$$\Pr(\lambda(d) \ge \lambda(x)) = \Pr(d \ge x) \le e^{-\lambda(x)/16} \implies \Pr(\lambda(d) \ge t) \le e^{-t/16} \implies \mathbb{E}[\lambda(d)] \le \int_{0}^{+\infty} e^{-t/16} \, \mathrm{d}t = 16$$
	
	(ta đã sử dụng $E[X] = \int_0^{+\infty} \Pr(X \ge x) \, \mathrm{d}x$, kiểm tra [chứng minh Stackexchange](https://math.stackexchange.com/a/1690829)).
	
	Cuối cùng, $\mathbb{E}[C(d)] = \mathbb{E}[\lambda(d) \, n] \le 16n$, và thời gian chạy kỳ vọng là $O(n)$, với hệ số hợp lý. $\quad \blacksquare$

#### Cài đặt thuật toán { #implementation-of-the-algorithm }

Ưu điểm của thuật toán này là nó dễ cài đặt, nhưng vẫn có hiệu suất tốt trong thực tế. Trước tiên ta lấy mẫu $n$ khoảng cách và đặt $d$ là giá trị nhỏ nhất trong các khoảng cách. Sau đó ta chèn các điểm vào các "ô" bằng cách sử dụng bảng băm từ tọa độ 2D đến vectơ các điểm. Cuối cùng, chỉ cần tính khoảng cách giữa các cặp cùng ô và các cặp ô kề nhau. Các phép toán bảng băm có chi phí thời gian kỳ vọng $O(1)$, và do đó thuật toán của ta giữ chi phí thời gian kỳ vọng $O(n)$ với hệ số tăng lên.

Xem [bài nộp này](https://judge.yosupo.jp/submission/309605) trên Library Checker.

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


### Một thuật toán ngẫu nhiên khác có thời gian kỳ vọng tuyến tính { #an-alternative-randomized-linear-expected-time-algorithm }

Bây giờ ta giới thiệu một thuật toán ngẫu nhiên khác ít thực tế hơn nhưng rất dễ chứng minh rằng nó chạy trong thời gian kỳ vọng tuyến tính.

- Xáo trộn ngẫu nhiên $n$ điểm
- Lấy $\delta := \operatorname{dist}(p_1, p_2)$
- Phân hoạch mặt phẳng thành các hình vuông có cạnh $\delta/2$
- Với $i = 1,2,\dots,n$:
	- Lấy hình vuông tương ứng với $p_i$
	- Lặp qua $25$ hình vuông trong phạm vi hai bước tính từ hình vuông của ta trong lưới các hình vuông phân hoạch mặt phẳng
	- Nếu một $p_j$ nào đó trong các hình vuông đó có $\operatorname{dist}(p_j, p_i) < \delta$, thì
		- Tính lại phân hoạch và các hình vuông với $\delta := \operatorname{dist}(p_j, p_i)$
		- Lưu các điểm $p_1, \dots, p_i$ vào các hình vuông tương ứng
	- ngược lại, lưu $p_i$ vào hình vuông tương ứng
- xuất ra $\delta$

Tính đúng đắn suy ra từ thực tế rằng tại bất kỳ thời điểm nào ta đã có một cặp nào đó với khoảng cách $\delta$, nên ta chỉ cố tìm các cặp mới có khoảng cách nhỏ hơn $\delta$. Vì mỗi hình vuông có cạnh $\delta/2$, một cặp ứng viên có thể ở khoảng cách tối đa $2$ hình vuông, nên đối với một điểm cho trước, ta kiểm tra các ứng viên trong $25$ hình vuông xung quanh. Bất kỳ điểm nào trong một hình vuông xa hơn sẽ luôn cho một khoảng cách lớn hơn $\delta$.

Mặc dù thuật toán này có vẻ chậm, vì phải tính lại mọi thứ nhiều lần, ta có thể chứng minh tổng chi phí kỳ vọng là tuyến tính.

??? info "Chứng minh"
	Gọi $X_i$ là biến ngẫu nhiên bằng $1$ khi điểm $p_i$ gây ra sự thay đổi của $\delta$ và việc tính lại các cấu trúc dữ liệu, và $0$ nếu không. Dễ dàng chứng minh rằng chi phí là $O(n + \sum_{i=1}^{n} i X_i)$, vì ở bước thứ $i$ ta chỉ xét $i$ điểm đầu tiên. Tuy nhiên, hóa ra $\Pr(X_i = 1) \le \frac{2}{i}$. Điều này là vì ở bước thứ $i$, $\delta$ là khoảng cách của cặp gần nhất trong $\{p_1,\dots,p_i\}$, và $\Pr(X_i = 1)$ là xác suất $p_i$ thuộc về cặp gần nhất, điều này chỉ xảy ra trong $2(i-1)$ cặp trong số $i(i-1)$ cặp có thể (giả sử tất cả các khoảng cách đều khác nhau), nên xác suất tối đa là $\frac{2(i-1)}{i(i-1)} = \frac{2}{i}$, vì trước đó ta đã xáo trộn các điểm một cách đồng nhất.
	
	Do đó ta có thể thấy rằng chi phí kỳ vọng là
	
	$$O\!\left(n + \sum_{i=1}^{n} i \Pr(X_i = 1)\right) \le O\!\left(n + \sum_{i=1}^{n} i \frac{2}{i}\right) = O(3n) = O(n) \quad \quad \blacksquare$$

## Khái quát hóa: tìm tam giác có chu vi nhỏ nhất { #generalization-finding-a-triangle-with-minimal-perimeter }

Thuật toán được mô tả ở trên được khái quát hóa một cách thú vị sang bài toán này: trong một tập hợp các điểm cho trước, chọn ba điểm khác nhau sao cho tổng các khoảng cách từng đôi giữa chúng là nhỏ nhất.

Thực tế, để giải bài toán này, thuật toán vẫn giữ nguyên: ta chia mặt phẳng thành hai nửa bởi đường thẳng đứng, gọi lời giải đệ quy trên cả hai nửa, chọn giá trị nhỏ nhất $minper$ từ các chu vi tìm được, xây dựng một dải có độ dày $minper / 2$, và lặp qua tất cả các tam giác có thể cải thiện đáp án. (Lưu ý rằng tam giác có chu vi $\le minper$ có cạnh dài nhất $\le minper / 2$.)

## Các bài tập { #practice-problems }

* [UVA 10245 "The Closest Pair Problem" [độ khó: thấp]](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=1186)
* [SPOJ #8725 CLOPPAIR "Closest Point Pair" [độ khó: thấp]](https://www.spoj.com/problems/CLOPPAIR/)
* [CODEFORCES Team Olympiad Saratov - 2011 "Minimum amount" [độ khó: trung bình]](http://codeforces.com/contest/120/problem/J)
* [Google CodeJam 2009 Final "Min Perimeter" [độ khó: trung bình]](https://github.com/google/coding-competitions-archive/blob/main/codejam/2009/world_finals/min_perimeter/statement.pdf)
* [SPOJ #7029 CLOSEST "Closest Triple" [độ khó: trung bình]](https://www.spoj.com/problems/CLOSEST/)
* [TIMUS 1514 National Park [độ khó: trung bình]](https://acm.timus.ru/problem.aspx?space=1&num=1514)
