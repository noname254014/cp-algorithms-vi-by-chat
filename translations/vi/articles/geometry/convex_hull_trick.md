---
tags:
  - Original
---

> **B?n d?ch:** [B?i g?c](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/geometry/convex_hull_trick.md); gi?y ph?p [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Thủ thuật thân lồi và cây Li Chao

Hãy xem xét vấn đề sau đây. Có các thành phố $n$. Bạn muốn đi từ thành phố $1$ đến thành phố $n$ bằng ô tô. Để làm được điều này bạn phải mua một ít xăng. Được biết, 1 lít xăng có giá $cost_k$ tại thành phố $k^{th}$. Ban đầu bình xăng của bạn trống và bạn tiêu tốn một lít xăng cho mỗi km. Các thành phố nằm trên cùng một đường theo thứ tự tăng dần với thành phố $k^{th}$ có tọa độ $x_k$. Ngoài ra, bạn phải trả $toll_k$ để vào thành phố $k^{th}$. Nhiệm vụ của bạn là thực hiện chuyến đi với chi phí tối thiểu có thể. Rõ ràng là giải pháp có thể được tính toán thông qua quy hoạch động:

$$dp_i = toll_i+\min\limits_{j<i}(cost_j \cdot (x_i - x_j)+dp_j)$$

Cách tiếp cận ngây thơ sẽ mang lại cho bạn độ phức tạp $O(n^2)$ có thể được cải thiện thành $O(n \log n)$ hoặc $O(n \log [C \varepsilon^{-1}])$ trong đó $C$ là lớn nhất có thể $|x_i|$ và $\varepsilon$ là độ chính xác mà $x_i$ được xem xét ($\varepsilon = 1$ đối với các số nguyên thường như vậy). Để làm điều này, cần lưu ý rằng vấn đề có thể được giảm xuống bằng cách thêm các hàm tuyến tính $k \cdot x + b$ vào tập hợp và tìm giá trị tối thiểu của các hàm tại một số điểm cụ thể $x$. Có hai cách tiếp cận chính mà người ta có thể sử dụng ở đây.

## Thủ thuật thân lồi

Ý tưởng của phương pháp này là duy trì một bao lồi thấp hơn của các hàm tuyến tính.
Trên thực tế sẽ thuận tiện hơn một chút nếu coi chúng không phải là các hàm tuyến tính mà là các điểm $(k;b)$ trên mặt phẳng sao cho chúng ta sẽ phải tìm điểm có tích ít chấm nhất với một điểm cho trước $(x;1)$, nghĩa là, đối với điểm này $kx+b$ được cực tiểu hóa, giống như bài toán ban đầu.
Mức tối thiểu như vậy nhất thiết phải nằm trên đường bao lồi dưới của các điểm này như có thể thấy dưới đây:

<div style="text-align: center;">
  <img src="convex_hull_trick.png" alt="vỏ lồi dưới">
</div>

Người ta phải giữ các điểm trên bao lồi và các vectơ pháp tuyến của các cạnh của bao.
Khi bạn có truy vấn $(x;1)$, bạn sẽ phải tìm vectơ pháp tuyến gần nó nhất về góc giữa chúng, khi đó hàm tuyến tính tối ưu sẽ tương ứng với một trong các điểm cuối của nó.
Để thấy điều đó, cần lưu ý rằng các điểm có tích điểm không đổi với $(x;1)$ nằm trên một đường thẳng trực giao với $(x;1)$, do đó hàm tuyến tính tối ưu sẽ là hàm trong đó tiếp tuyến với bao lồi thẳng hàng với pháp tuyến với $(x;1)$ tiếp xúc với bao.
Điểm này là điểm sao cho pháp tuyến của các cạnh nằm bên trái và bên phải của nó hướng về các phía khác nhau của $(x;1)$.

Cách tiếp cận này hữu ích khi các truy vấn thêm hàm tuyến tính đơn điệu theo $k$ hoặc nếu chúng tôi làm việc ngoại tuyến, tức là trước tiên chúng tôi có thể thêm tất cả các hàm tuyến tính và trả lời các truy vấn sau đó.
Vì vậy, chúng tôi không thể giải quyết các vấn đề về thành phố/xăng dầu bằng cách này.
Điều đó sẽ yêu cầu xử lý các truy vấn trực tuyến.
Tuy nhiên, khi phải xử lý các truy vấn trực tuyến, mọi thứ sẽ trở nên khó khăn và người ta sẽ phải sử dụng một số loại cấu trúc dữ liệu tập hợp để triển khai một bao lồi thích hợp.
Tuy nhiên, cách tiếp cận trực tuyến sẽ không được xem xét trong bài viết này do tính cứng nhắc của nó và vì cách tiếp cận thứ hai (là cây Li Chao) cho phép giải quyết vấn đề một cách đơn giản hơn.
Điều đáng nói là người ta vẫn có thể sử dụng phương pháp này trực tuyến mà không gặp rắc rối gì khi phân tích căn bậc hai.
Tức là xây dựng lại thân lồi từ đầu cho mỗi dòng $\sqrt n$ mới.

Để thực hiện phương pháp này, người ta nên bắt đầu với một số hàm tiện ích hình học, ở đây chúng tôi khuyên bạn nên sử dụng kiểu số phức C++.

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

Ở đây chúng ta giả định rằng khi thêm các hàm tuyến tính, $k$ của chúng chỉ tăng và chúng ta muốn tìm các giá trị tối thiểu.
Chúng ta sẽ giữ các điểm trong vectơ $hull$ và các vectơ pháp tuyến trong vectơ $vecs$.
Khi thêm một điểm mới, chúng ta phải xét góc tạo thành giữa cạnh cuối cùng trong bao lồi và vectơ từ điểm cuối cùng trong bao lồi đến điểm mới.
Góc này phải hướng ngược chiều kim đồng hồ, tức là tích vô hướng của vectơ pháp tuyến cuối cùng trong thân tàu (hướng vào trong thân tàu) và vectơ từ điểm cuối cùng đến điểm mới phải không âm.
Miễn là điều này không đúng thì chúng ta nên xóa điểm cuối cùng của bao lồi cùng với cạnh tương ứng.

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
Bây giờ để có được giá trị nhỏ nhất tại một điểm nào đó, chúng ta sẽ tìm vectơ pháp tuyến đầu tiên trong bao lồi có hướng ngược chiều kim đồng hồ từ $(x;1)$. Điểm cuối bên trái của cạnh đó sẽ là câu trả lời. Để kiểm tra xem vectơ $a$ có hướng ngược chiều kim đồng hồ của vectơ $b$ hay không, chúng ta nên kiểm tra xem tích chéo của chúng $[a,b]$ có dương hay không.
```cpp
int get(ftype x) {
    point query = {x, 1};
    auto it = lower_bound(vecs.begin(), vecs.end(), query, [](point a, point b) {
        return cross(a, b) > 0;
    });
    return dot(query, hull[it - vecs.begin()]);
}
```

## Cây Lý Siêu

Giả sử bạn được cho một tập hợp các hàm sao cho mỗi hàm có thể giao nhau nhiều nhất một lần. Chúng ta hãy đặt trong mỗi đỉnh của cây phân đoạn một hàm nào đó theo cách sao cho nếu chúng ta đi từ gốc đến lá thì sẽ đảm bảo rằng một trong các hàm chúng ta gặp trên đường đi sẽ là hàm cho giá trị nhỏ nhất trong lá đó. Hãy xem cách xây dựng nó.

Giả sử chúng ta đang ở một đỉnh nào đó tương ứng với nửa đoạn $[l,r)$ và hàm $f_{old}$ được giữ ở đó và chúng ta thêm hàm $f_{new}$. Khi đó, điểm giao nhau sẽ ở $[l;m)$ hoặc $[m;r)$ trong đó $m=\left\lfloor\tfrac{l+r}{2}\right\rfloor$. Chúng ta có thể tìm ra điều đó một cách hiệu quả bằng cách so sánh giá trị của các hàm tại các điểm $l$ và $m$. Nếu hàm trội thay đổi thì nó ở $[l;m)$ nếu không thì nó ở $[m;r)$. Bây giờ đối với nửa đoạn không có giao điểm, chúng ta sẽ chọn hàm dưới và viết nó vào đỉnh hiện tại. Bạn có thể thấy rằng nó sẽ luôn là điểm có điểm thấp hơn $m$. Sau đó, chúng ta đệ quy đi đến nửa còn lại của đoạn có hàm ở trên. Như bạn có thể thấy, điều này sẽ giữ tính chính xác ở nửa đầu của phân đoạn và ở nửa phân đoạn còn lại, tính chính xác sẽ được duy trì trong suốt cuộc gọi đệ quy. Do đó chúng ta có thể thêm hàm và kiểm tra giá trị nhỏ nhất tại điểm trong $O(\log [C\varepsilon^{-1}])$.

Đây là hình minh họa những gì đang diễn ra ở đỉnh khi chúng ta thêm hàm mới:

<div style="text-align: center;">
  <img src="li_chao_vertex.png" alt="Đỉnh cây Li Chao">
</div>

Hãy bắt tay vào thực hiện ngay bây giờ. Một lần nữa chúng ta sẽ sử dụng số phức để giữ các hàm tuyến tính.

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
Chúng ta sẽ giữ các hàm trong mảng $line$ và sử dụng chỉ mục nhị phân của cây phân đoạn. Nếu bạn muốn sử dụng nó với số lượng lớn hoặc gấp đôi, bạn nên sử dụng cây phân đoạn động. 
Cây phân đoạn phải được khởi tạo với các giá trị mặc định, ví dụ: với dòng $0x + \infty$.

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
Bây giờ để đạt mức tối thiểu tại một số điểm $x$ chúng ta chỉ cần chọn giá trị tối thiểu dọc theo đường dẫn đến điểm đó.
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

## Vấn đề

* [Codebreaker - TROUBLES](https://codeforces.com/gym/103536/problem/B) (ứng dụng đơn giản Convex Hull Trick sau vài lần quan sát)
* [CS Academy - Squared Ends](https://csacademy.com/contest/archive/task/squared-ends)
* [Codeforces - Escape Through Leaf](http://codeforces.com/contest/932/problem/F)
* [CodeChef - Polynomials](https://www.codechef.com/NOV17/problems/POLY)
* [Codeforces - Kalila and Dimna in the Logging Industry](https://codeforces.com/problemset/problem/319/C)
* [Codeforces - Product Sum](https://codeforces.com/problemset/problem/631/E)
* [Codeforces - Bear and Bowling 4](https://codeforces.com/problemset/problem/660/F)
* [APIO 2010 - Commando](https://dmoj.ca/problem/apio10p1)
