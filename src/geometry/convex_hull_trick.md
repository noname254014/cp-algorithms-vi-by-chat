---
tags:
  - Original
---

# Mẹo bao lồi và cây Li Chao { #convex-hull-trick-and-li-chao-tree }

Xét bài toán sau. Có $n$ thành phố. Bạn muốn di chuyển từ thành phố $1$ đến thành phố $n$ bằng ô tô. Để làm điều này, bạn phải mua một ít xăng. Người ta biết rằng một lít xăng có giá $cost_k$ ở thành phố thứ $k$. Ban đầu bình xăng của bạn rỗng và bạn tiêu thụ một lít xăng mỗi kilômét. Các thành phố nằm trên cùng một đường thẳng theo thứ tự tăng dần, với thành phố thứ $k$ có tọa độ $x_k$. Ngoài ra bạn phải trả $toll_k$ để vào thành phố thứ $k$. Nhiệm vụ của bạn là thực hiện chuyến đi với chi phí nhỏ nhất có thể. Rõ ràng rằng lời giải có thể được tính qua quy hoạch động:

$$dp_i = toll_i+\min\limits_{j<i}(cost_j \cdot (x_i - x_j)+dp_j)$$

Cách tiếp cận ngây thơ sẽ cho bạn độ phức tạp $O(n^2)$, có thể được cải thiện thành $O(n \log n)$ hoặc $O(n \log [C \varepsilon^{-1}])$, trong đó $C$ là $|x_i|$ lớn nhất có thể và $\varepsilon$ là độ chính xác mà $x_i$ được xét ($\varepsilon = 1$ đối với số nguyên, điều thường gặp). Để làm điều này, ta nên lưu ý rằng bài toán có thể được quy về việc thêm các hàm tuyến tính $k \cdot x + b$ vào một tập hợp và tìm giá trị nhỏ nhất của các hàm tại một điểm $x$ cụ thể nào đó. Có hai cách tiếp cận chính mà ta có thể sử dụng ở đây.

## Mẹo bao lồi { #convex-hull-trick }

Ý tưởng của cách tiếp cận này là duy trì một bao lồi dưới của các hàm tuyến tính.
Thực tế sẽ thuận tiện hơn một chút nếu ta xem chúng không phải là các hàm tuyến tính, mà là các điểm $(k;b)$ trên mặt phẳng, sao cho ta sẽ phải tìm điểm có tích vô hướng nhỏ nhất với một điểm $(x;1)$ cho trước, tức là đối với điểm này, $kx+b$ được tối thiểu hóa, điều này giống như bài toán ban đầu.
Giá trị nhỏ nhất như vậy chắc chắn nằm trên bao lồi dưới của các điểm này, như có thể thấy bên dưới:

<div style="text-align: center;">
  <img src="convex_hull_trick.png" alt="bao lồi dưới">
</div>

Người ta phải giữ các điểm trên bao lồi và các vectơ pháp tuyến của các cạnh của bao lồi.
Khi bạn có một truy vấn $(x;1)$, bạn sẽ phải tìm vectơ pháp tuyến gần nhất với nó theo góc giữa chúng, sau đó hàm tuyến tính tối ưu sẽ tương ứng với một trong các đầu mút của nó.
Để thấy điều đó, ta nên lưu ý rằng các điểm có tích vô hướng không đổi với $(x;1)$ nằm trên một đường thẳng vuông góc với $(x;1)$, nên hàm tuyến tính tối ưu sẽ là hàm mà tiếp tuyến với bao lồi, thẳng hàng với pháp tuyến của $(x;1)$, chạm vào bao lồi.
Điểm này là điểm sao cho các pháp tuyến của các cạnh nằm bên trái và bên phải của nó hướng về các phía khác nhau của $(x;1)$.

Cách tiếp cận này hữu ích khi các truy vấn thêm hàm tuyến tính là đơn điệu theo $k$, hoặc nếu ta làm việc ngoại tuyến, tức là ta có thể trước tiên thêm tất cả các hàm tuyến tính và trả lời các truy vấn sau.
Vì vậy ta không thể giải bài toán thành phố/xăng bằng cách này.
Điều đó sẽ đòi hỏi xử lý các truy vấn trực tuyến.
Tuy nhiên khi phải đối phó với các truy vấn trực tuyến, mọi thứ sẽ trở nên khó khăn và người ta sẽ phải sử dụng một loại cấu trúc dữ liệu tập hợp nào đó để cài đặt một bao lồi đúng đắn.
Tuy nhiên, cách tiếp cận trực tuyến sẽ không được xem xét trong bài viết này do độ khó của nó và vì cách tiếp cận thứ hai (tức là cây Li Chao) cho phép giải bài toán đơn giản hơn nhiều.
Đáng nói rằng người ta vẫn có thể sử dụng cách tiếp cận này một cách trực tuyến mà không gặp phức tạp bằng cách phân rã căn bậc hai.
Tức là, xây dựng lại bao lồi từ đầu sau mỗi $\sqrt n$ hàm tuyến tính mới.

Để cài đặt cách tiếp cận này, ta nên bắt đầu với một số hàm tiện ích hình học, ở đây ta đề xuất sử dụng kiểu số phức của C++.

```cpp
typedef int ftype;
typedef complex<ftype> point;
#define x real
#define y imag
 
ftype dot(point a, point b) {
	return (conj(a) * b).x();
}
 
ftype cross(point a, point b) {
	return (conj(a) * b).y();
}
```

Ở đây ta sẽ giả sử rằng khi các hàm tuyến tính được thêm vào, $k$ của chúng chỉ tăng và ta muốn tìm các giá trị nhỏ nhất.
Ta sẽ giữ các điểm trong vectơ $hull$ và các vectơ pháp tuyến trong vectơ $vecs$.
Khi ta thêm một điểm mới, ta phải nhìn vào góc được tạo giữa cạnh cuối cùng trong bao lồi và vectơ từ điểm cuối cùng trong bao lồi đến điểm mới.
Góc này phải hướng ngược chiều kim đồng hồ, tức là tích vô hướng của vectơ pháp tuyến cuối cùng trong bao lồi (hướng vào trong bao lồi) và vectơ từ điểm cuối cùng đến điểm mới phải không âm.
Miễn là điều này không đúng, ta nên xóa điểm cuối cùng trong bao lồi cùng với cạnh tương ứng.

```cpp
vector<point> hull, vecs;
 
void add_line(ftype k, ftype b) {
    point nw = {k, b};
    while(!vecs.empty() && dot(vecs.back(), nw - hull.back()) < 0) {
        hull.pop_back();
        vecs.pop_back();
    }
    if(!hull.empty()) {
        vecs.push_back(1i * (nw - hull.back()));
    }
    hull.push_back(nw);
}
 
```
Bây giờ để có được giá trị nhỏ nhất tại một điểm nào đó, ta sẽ tìm vectơ pháp tuyến đầu tiên trong bao lồi hướng ngược chiều kim đồng hồ từ $(x;1)$. Đầu mút bên trái của cạnh như vậy sẽ là đáp án. Để kiểm tra xem vectơ $a$ có không hướng ngược chiều kim đồng hồ so với vectơ $b$ hay không, ta nên kiểm tra xem tích có hướng $[a,b]$ của chúng có dương hay không.
```cpp
int get(ftype x) {
    point query = {x, 1};
    auto it = lower_bound(vecs.begin(), vecs.end(), query, [](point a, point b) {
        return cross(a, b) > 0;
    });
    return dot(query, hull[it - vecs.begin()]);
}
```

## Cây Li Chao { #li-chao-tree }

Giả sử bạn được cho một tập hợp các hàm sao cho mỗi hai hàm có thể giao nhau tối đa một lần. Hãy giữ trong mỗi đỉnh của một cây phân đoạn một hàm nào đó, sao cho nếu ta đi từ gốc đến lá, sẽ được đảm bảo rằng một trong các hàm mà ta gặp trên đường đi sẽ là hàm cho giá trị nhỏ nhất tại lá đó. Hãy xem cách xây dựng nó.

Giả sử ta đang ở một đỉnh nào đó tương ứng với nửa đoạn $[l,r)$ và hàm $f_{old}$ được giữ ở đó và ta thêm hàm $f_{new}$. Khi đó điểm giao sẽ nằm trong $[l;m)$ hoặc trong $[m;r)$, trong đó $m=\left\lfloor\tfrac{l+r}{2}\right\rfloor$. Ta có thể tìm ra điều đó một cách hiệu quả bằng cách so sánh giá trị của các hàm tại các điểm $l$ và $m$. Nếu hàm chiếm ưu thế thay đổi, thì nó nằm trong $[l;m)$, ngược lại nó nằm trong $[m;r)$. Bây giờ đối với nửa đoạn không có giao nhau, ta sẽ chọn hàm thấp hơn và ghi nó vào đỉnh hiện tại. Bạn có thể thấy rằng nó sẽ luôn là hàm thấp hơn tại điểm $m$. Sau đó ta đệ quy đi đến nửa kia của đoạn với hàm là hàm trên. Như bạn có thể thấy, điều này sẽ giữ tính đúng đắn trên nửa đầu của đoạn và ở nửa kia, tính đúng đắn sẽ được duy trì trong lời gọi đệ quy. Do đó ta có thể thêm các hàm và kiểm tra giá trị nhỏ nhất tại điểm trong $O(\log [C\varepsilon^{-1}])$.

Đây là hình minh họa về điều đang xảy ra trong đỉnh khi ta thêm hàm mới:

<div style="text-align: center;">
  <img src="li_chao_vertex.png" alt="Đỉnh cây Li Chao">
</div>

Hãy chuyển sang cài đặt bây giờ. Một lần nữa ta sẽ sử dụng số phức để giữ các hàm tuyến tính.

```{.cpp file=lichaotree_line_definition}
typedef long long ftype;
typedef complex<ftype> point;
#define x real
#define y imag
 
ftype dot(point a, point b) {
    return (conj(a) * b).x();
}
 
ftype f(point a,  ftype x) {
    return dot(a, {x, 1});
}
```
Ta sẽ giữ các hàm trong mảng $line$ và sử dụng đánh chỉ số nhị phân của cây phân đoạn. Nếu bạn muốn sử dụng nó trên các số lớn hoặc số thực, bạn nên sử dụng cây phân đoạn động.
Cây phân đoạn nên được khởi tạo với các giá trị mặc định, ví dụ với các đường thẳng $0x + \infty$.

```{.cpp file=lichaotree_addline}
const int maxn = 2e5;
 
point line[4 * maxn];
 
void add_line(point nw, int v = 1, int l = 0, int r = maxn) {
    int m = (l + r) / 2;
    bool lef = f(nw, l) < f(line[v], l);
    bool mid = f(nw, m) < f(line[v], m);
    if(mid) {
        swap(line[v], nw);
    }
    if(r - l == 1) {
        return;
    } else if(lef != mid) {
        add_line(nw, 2 * v, l, m);
    } else {
        add_line(nw, 2 * v + 1, m, r);
    }
}
```
Bây giờ để có được giá trị nhỏ nhất tại một điểm $x$ nào đó, ta chỉ cần chọn giá trị nhỏ nhất dọc theo đường đi đến điểm đó.
```{.cpp file=lichaotree_getminimum}
ftype get(int x, int v = 1, int l = 0, int r = maxn) {
    int m = (l + r) / 2;
    if(r - l == 1) {
        return f(line[v], x);
    } else if(x < m) {
        return min(f(line[v], x), get(x, 2 * v, l, m));
    } else {
        return min(f(line[v], x), get(x, 2 * v + 1, m, r));
    }
}
```

## Các bài tập { #problems }

* [Codebreaker - TROUBLES](https://codeforces.com/gym/103536/problem/B) (ứng dụng đơn giản của Mẹo Bao lồi sau một vài nhận xét)
* [CS Academy - Squared Ends](https://csacademy.com/contest/archive/task/squared-ends)
* [Codeforces - Escape Through Leaf](http://codeforces.com/contest/932/problem/F)
* [CodeChef - Polynomials](https://www.codechef.com/NOV17/problems/POLY)
* [Codeforces - Kalila and Dimna in the Logging Industry](https://codeforces.com/problemset/problem/319/C)
* [Codeforces - Product Sum](https://codeforces.com/problemset/problem/631/E)
* [Codeforces - Bear and Bowling 4](https://codeforces.com/problemset/problem/660/F)
* [APIO 2010 - Commando](https://dmoj.ca/problem/apio10p1)
