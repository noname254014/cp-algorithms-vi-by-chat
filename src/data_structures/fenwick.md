---
tags:
  - Translated
e_maxx_link: fenwick_tree
---

# Cây Fenwick { #fenwick-tree }

Giả sử $f$ là một phép toán nhóm (một hàm nhị phân kết hợp trên một tập có phần tử đơn vị và các phần tử nghịch đảo) và $A$ là một mảng các số nguyên có độ dài $N$.
Ký hiệu ký pháp trung tố của $f$ là $*$; nghĩa là $f(x,y) = x*y$ cho các số nguyên bất kỳ $x,y$.
(Vì phép toán này kết hợp, chúng ta sẽ bỏ dấu ngoặc cho thứ tự áp dụng $f$ khi dùng ký pháp trung tố.)

Cây Fenwick là một cấu trúc dữ liệu:

* tính giá trị của hàm $f$ trên khoảng cho trước $[l, r]$ (tức $A_l * A_{l+1} * \dots * A_r$) trong thời gian $O(\log N)$
* cập nhật giá trị của một phần tử của $A$ trong thời gian $O(\log N)$
* yêu cầu $O(N)$ bộ nhớ (cùng lượng yêu cầu cho $A$)
* dễ sử dụng và mã hóa, đặc biệt trong trường hợp mảng nhiều chiều

Ứng dụng phổ biến nhất của cây Fenwick là _tính tổng trên một khoảng_.
Ví dụ, dùng phép cộng trên tập số nguyên làm phép toán nhóm, tức $f(x,y) = x + y$: phép toán nhị phân $* $ là $+$ trong trường hợp này, nên $A_l * A_{l+1} * \dots * A_r = A_l + A_{l+1} + \dots + A_{r}$.

Cây Fenwick còn được gọi là **Binary Indexed Tree** (BIT).
Nó lần đầu được mô tả trong bài báo "A new data structure for cumulative frequency tables" (Peter M. Fenwick, 1994).

## Mô tả { #description }

### Tổng quan { #overview }

Để đơn giản, chúng ta giả sử hàm $f$ được định nghĩa là $f(x,y) = x + y$ trên các số nguyên.

Giả sử chúng ta được cho một mảng số nguyên $A[0 \dots N-1]$.
(Lưu ý chúng ta dùng chỉ số bắt đầu từ 0.)
Cây Fenwick chỉ là một mảng $T[0 \dots N-1]$, trong đó mỗi phần tử bằng tổng các phần tử của $A$ trên một khoảng nào đó $[g(i), i]$:

$$T_i = \sum_{j = g(i)}^{i}{A_j}$$

trong đó $g$ là một hàm thỏa mãn $0 \le g(i) \le i$.
Chúng ta sẽ định nghĩa $g$ trong các đoạn tiếp theo.

Cấu trúc dữ liệu được gọi là cây vì có một biểu diễn đẹp dạng cây, mặc dù chúng ta không cần mô hình hóa một cây thực sự với các nút và cạnh.
Chúng ta chỉ cần duy trì mảng $T$ để xử lý mọi truy vấn.

**Lưu ý:** Cây Fenwick trình bày ở đây dùng chỉ số bắt đầu từ 0.
Nhiều người dùng phiên bản cây Fenwick dùng chỉ số bắt đầu từ 1.
Do đó, bạn cũng sẽ thấy một cài đặt thay thế dùng chỉ số bắt đầu từ 1 trong phần cài đặt.
Cả hai phiên bản tương đương về độ phức tạp thời gian và bộ nhớ.

Bây giờ chúng ta có thể viết một số mã giả cho hai phép toán đã nêu.
Dưới đây, chúng ta lấy tổng các phần tử của $A$ trên khoảng $[0, r]$ và cập nhật (tăng) một phần tử $A_i$:

```python
def sum(int r):
    res = 0
    while (r >= 0):
        res += t[r]
        r = g(r) - 1
    return res

def increase(int i, int delta):
    for all j with g(j) <= i <= j:
        t[j] += delta
```

Hàm `sum` hoạt động như sau:

1. Đầu tiên, nó cộng tổng của khoảng $[g(r), r]$ (tức $T[r]$) vào `result`.
2. Sau đó, nó "nhảy" đến khoảng $[g(g(r)-1), g(r)-1]$ và cộng tổng khoảng này vào `result`.
3. Tiếp tục cho đến khi nó "nhảy" từ $[0, g(g( \dots g(r)-1 \dots -1)-1)]$ đến $[g(-1), -1]$; đây là nơi hàm `sum` dừng nhảy.

Hàm `increase` hoạt động theo cách tương tự, nhưng nó "nhảy" theo hướng tăng chỉ số:

1. Tổng cho mỗi khoảng dạng $[g(j), j]$ thỏa mãn điều kiện $g(j) \le i \le j$ được tăng thêm `delta`; tức là `t[j] += delta`.
Do đó, nó cập nhật tất cả các phần tử trong $T$ tương ứng với các khoảng mà $A_i$ nằm trong đó.

Độ phức tạp của cả `sum` và `increase` phụ thuộc vào hàm $g$.
Có nhiều cách chọn hàm $g$ sao cho $0 \le g(i) \le i$ với mọi $i$.
Ví dụ, hàm $g(i) = i$ hoạt động, cho $T = A$ (trong trường hợp này, các truy vấn tổng chậm).
Chúng ta cũng có thể lấy hàm $g(i) = 0$.
Điều này tương ứng với mảng tổng tiền tố (trong trường hợp này, tìm tổng khoảng $[0, i]$ chỉ mất thời gian hằng số; tuy nhiên cập nhật chậm).
Phần thông minh của thuật toán cây Fenwick là cách nó dùng một định nghĩa đặc biệt của hàm $g$ có thể xử lý cả hai phép toán trong thời gian $O(\log N)$.

### Định nghĩa của $g(i)$ { #definition-of-gi }

Việc tính $g(i)$ được định nghĩa bằng phép toán đơn giản sau:
chúng ta thay tất cả các bit $1$ cuối trong biểu diễn nhị phân của $i$ bằng các bit $0$.

Nói cách khác, nếu chữ số ít quan trọng nhất của $i$ trong nhị phân là $0$, thì $g(i) = i$.
Và nếu không thì chữ số ít quan trọng nhất là $1$, và chúng ta lấy bit $1$ này và tất cả các bit $1$ cuối khác và lật chúng.

Ví dụ chúng ta có

$$\begin{align}
g(11) = g(1011_2) = 1000_2 &= 8 \\\\
g(12) = g(1100_2) = 1100_2 &= 12 \\\\
g(13) = g(1101_2) = 1100_2 &= 12 \\\\
g(14) = g(1110_2) = 1110_2 &= 14 \\\\
g(15) = g(1111_2) = 0000_2 &= 0 \\\\
\end{align}$$

Có một cài đặt đơn giản dùng phép toán bit cho phép toán không tầm thường đã mô tả:

$$g(i) = i ~\&~ (i+1),$$

trong đó $\&$ là toán tử AND bit. Không khó để thuyết phục bạn rằng giải pháp này làm cùng việc như phép toán đã mô tả.

Bây giờ, chúng ta chỉ cần tìm cách lặp qua tất cả các $j$ sao cho $g(j) \le i \le j$.

Dễ thấy rằng chúng ta có thể tìm tất cả các $j$ như vậy bằng cách bắt đầu từ $i$ và lật bit chưa được đặt cuối cùng.
Chúng ta sẽ gọi phép toán này là $h(j)$.
Ví dụ, với $i = 10$ chúng ta có:

$$\begin{align}
10 &= 0001010_2 \\\\
h(10) = 11 &= 0001011_2 \\\\
h(11) = 15 &= 0001111_2 \\\\
h(15) = 31 &= 0011111_2 \\\\
h(31) = 63 &= 0111111_2 \\\\
\vdots &
\end{align}$$

Không ngạc nhiên, cũng có cách đơn giản thực hiện $h$ dùng phép toán bit:

$$h(j) = j ~|~ (j+1),$$

trong đó $|$ là toán tử OR bit.

Hình sau cho thấy một cách diễn giải có thể của cây Fenwick dạng cây.
Các nút của cây cho thấy các khoảng chúng bao phủ.

<div style="text-align: center;">
  <img src="binary_indexed_tree.png" alt="Binary Indexed Tree">
</div>

## Cài đặt { #implementation }

### Tìm tổng trong mảng một chiều { #finding-sum-in-one-dimensional-array }

Đây là cài đặt cây Fenwick cho truy vấn tổng và cập nhật đơn.

Cây Fenwick thông thường chỉ có thể trả lời truy vấn tổng kiểu $[0, r]$ bằng `sum(int r)`, tuy nhiên chúng ta cũng có thể trả lời các truy vấn khác kiểu $[l, r]$ bằng cách tính hai tổng $[0, r]$ và $[0, l-1]$ rồi trừ chúng.
Điều này được xử lý trong phương thức `sum(int l, int r)`.

Cài đặt này cũng hỗ trợ hai hàm tạo.
Bạn có thể tạo cây Fenwick khởi tạo bằng các số 0, hoặc chuyển đổi một mảng hiện có thành dạng Fenwick.


```{.cpp file=fenwick_sum}
struct FenwickTree {
    vector<int> bit;  // binary indexed tree
    int n;

    FenwickTree(int n) {
        this->n = n;
        bit.assign(n, 0);
    }

    FenwickTree(vector<int> const &a) : FenwickTree(a.size()) {
        for (size_t i = 0; i < a.size(); i++)
            add(i, a[i]);
    }

    int sum(int r) {
        int ret = 0;
        for (; r >= 0; r = (r & (r + 1)) - 1)
            ret += bit[r];
        return ret;
    }

    int sum(int l, int r) {
        return sum(r) - sum(l - 1);
    }

    void add(int idx, int delta) {
        for (; idx < n; idx = idx | (idx + 1))
            bit[idx] += delta;
    }
};
```

### Xây dựng tuyến tính { #linear-construction }

Cài đặt trên yêu cầu thời gian $O(N \log N)$.
Có thể cải thiện thành $O(N)$.

Ý tưởng là số $a[i]$ tại chỉ số $i$ sẽ đóng góp vào khoảng lưu trong $bit[i]$, và vào tất cả các khoảng mà chỉ số $i | (i + 1)$ đóng góp.
Bằng cách cộng các số theo thứ tự, bạn chỉ cần đẩy tổng hiện tại xa hơn đến khoảng tiếp theo, nơi nó sẽ được đẩy tiếp đến khoảng sau, và cứ thế.

```cpp
FenwickTree(vector<int> const &a) : FenwickTree(a.size()){
    for (int i = 0; i < n; i++) {
        bit[i] += a[i];
        int r = i | (i + 1);
        if (r < n) bit[r] += bit[i];
    }
}
```

### Tìm min của $[0, r]$ trong mảng một chiều { #finding-minimum-of-0-r-in-one-dimensional-array }

Rõ ràng không có cách dễ để tìm min của khoảng $[l, r]$ bằng cây Fenwick, vì cây Fenwick chỉ có thể trả lời truy vấn kiểu $[0, r]$.
Ngoài ra, mỗi lần một giá trị được `update`, giá trị mới phải nhỏ hơn giá trị hiện tại.
Cả hai hạn chế quan trọng này là vì phép toán $min$ cùng với tập số nguyên không tạo thành nhóm, vì không có phần tử nghịch đảo.

```{.cpp file=fenwick_min}
struct FenwickTreeMin {
    vector<int> bit;
    int n;
    const int INF = (int)1e9;

    FenwickTreeMin(int n) {
        this->n = n;
        bit.assign(n, INF);
    }

    FenwickTreeMin(vector<int> a) : FenwickTreeMin(a.size()) {
        for (size_t i = 0; i < a.size(); i++)
            update(i, a[i]);
    }

    int getmin(int r) {
        int ret = INF;
        for (; r >= 0; r = (r & (r + 1)) - 1)
            ret = min(ret, bit[r]);
        return ret;
    }

    void update(int idx, int val) {
        for (; idx < n; idx = idx | (idx + 1))
            bit[idx] = min(bit[idx], val);
    }
};
```

Lưu ý: có thể cài đặt cây Fenwick xử lý truy vấn min khoảng bất kỳ và cập nhật bất kỳ.
Bài báo [Efficient Range Minimum Queries using Binary Indexed Trees](http://ioinformatics.org/oi/pdf/v9_2015_39_44.pdf) mô tả cách tiếp cận như vậy.
Tuy nhiên với cách đó bạn cần duy trì một cây chỉ số nhị phân thứ hai trên dữ liệu, với cấu trúc hơi khác, vì một cây không đủ để lưu giá trị của tất cả phần tử trong mảng.
Cài đặt cũng khó hơn nhiều so với cài đặt thông thường cho tổng.

### Tìm tổng trong mảng hai chiều { #finding-sum-in-two-dimensional-array }

Như đã nêu, rất dễ cài đặt cây Fenwick cho mảng nhiều chiều.

```cpp
struct FenwickTree2D {
    vector<vector<int>> bit;
    int n, m;

    // init(...) { ... }

    int sum(int x, int y) {
        int ret = 0;
        for (int i = x; i >= 0; i = (i & (i + 1)) - 1)
            for (int j = y; j >= 0; j = (j & (j + 1)) - 1)
                ret += bit[i][j];
        return ret;
    }

    void add(int x, int y, int delta) {
        for (int i = x; i < n; i = i | (i + 1))
            for (int j = y; j < m; j = j | (j + 1))
                bit[i][j] += delta;
    }
};
```

### Cách tiếp cận chỉ số bắt đầu từ 1 { #one-based-indexing-approach }

Trong cách này chúng ta thay đổi yêu cầu và định nghĩa cho $T[]$ và $g()$ một chút.
Chúng ta muốn $T[i]$ lưu tổng của $[g(i)+1; i]$.
Điều này thay đổi cài đặt một chút, và cho phép định nghĩa đẹp tương tự cho $g(i)$:

```python
def sum(int r):
    res = 0
    while (r > 0):
        res += t[r]
        r = g(r)
    return res

def increase(int i, int delta):
    for all j with g(j) < i <= j:
        t[j] += delta
```

Việc tính $g(i)$ được định nghĩa là:
lật bit $1$ được đặt cuối cùng trong biểu diễn nhị phân của $i$.

$$\begin{align}
g(7) = g(111_2) = 110_2 &= 6 \\\\
g(6) = g(110_2) = 100_2 &= 4 \\\\
g(4) = g(100_2) = 000_2 &= 0 \\\\
\end{align}$$

Bit được đặt cuối cùng có thể trích bằng $i ~\&~ (-i)$, nên phép toán có thể biểu diễn là:

$$g(i) = i - (i ~\&~ (-i)).$$

Và không khó để thấy rằng bạn cần thay đổi tất cả giá trị $T[j]$ trong dãy $i,~ h(i),~ h(h(i)),~ \dots$ khi muốn cập nhật $A[j]$, trong đó $h(i)$ được định nghĩa là:

$$h(i) = i + (i ~\&~ (-i)).$$

Như bạn thấy, lợi ích chính của cách này là các phép toán nhị phân bổ sung cho nhau rất đẹp.

Cài đặt sau có thể dùng như các cài đặt khác, tuy nhiên nó dùng chỉ số bắt đầu từ 1 bên trong.

```{.cpp file=fenwick_sum_onebased}
struct FenwickTreeOneBasedIndexing {
    vector<int> bit;  // binary indexed tree
    int n;

    FenwickTreeOneBasedIndexing(int n) {
        this->n = n + 1;
        bit.assign(n + 1, 0);
    }

    FenwickTreeOneBasedIndexing(vector<int> a)
        : FenwickTreeOneBasedIndexing(a.size()) {
        for (size_t i = 0; i < a.size(); i++)
            add(i, a[i]);
    }

    int sum(int idx) {
        int ret = 0;
        for (++idx; idx > 0; idx -= idx & -idx)
            ret += bit[idx];
        return ret;
    }

    int sum(int l, int r) {
        return sum(r) - sum(l - 1);
    }

    void add(int idx, int delta) {
        for (++idx; idx < n; idx += idx & -idx)
            bit[idx] += delta;
    }
};
```

## Các phép toán khoảng { #range-operations }

Cây Fenwick có thể hỗ trợ các phép toán khoảng sau:

1. Cập nhật điểm và truy vấn khoảng
2. Cập nhật khoảng và truy vấn điểm
3. Cập nhật khoảng và truy vấn khoảng

### 1. Cập nhật điểm và truy vấn khoảng { #1-point-update-and-range-query }

Đây chính là cây Fenwick thông thường như đã giải thích ở trên.

### 2. Cập nhật khoảng và truy vấn điểm { #2-range-update-and-point-query }

Dùng một số mẹo đơn giản chúng ta cũng có thể làm các phép toán ngược: tăng các khoảng và truy vấn giá trị đơn.

Giả sử cây Fenwick được khởi tạo bằng các số 0.
Giả sử chúng ta muốn tăng khoảng $[l, r]$ thêm $x$.
Chúng ta thực hiện hai phép cập nhật điểm trên cây Fenwick là `add(l, x)` và `add(r+1, -x)`.

Nếu muốn lấy giá trị của $A[i]$, chúng ta chỉ cần lấy tổng tiền tố dùng phương pháp tổng khoảng thông thường.
Để thấy tại sao đúng, chúng ta tập trung vào phép tăng trước đó.
Nếu $i < l$, thì hai phép cập nhật không ảnh hưởng đến truy vấn và chúng ta được tổng $0$.
Nếu $i \in [l, r]$, thì chúng ta được kết quả $x$ vì phép cập nhật đầu tiên.
Và nếu $i > r$, thì phép cập nhật thứ hai sẽ hủy hiệu ứng của phép đầu tiên.

Cài đặt sau dùng chỉ số bắt đầu từ 1.

```cpp
void add(int idx, int val) {
    for (++idx; idx < n; idx += idx & -idx)
        bit[idx] += val;
}

void range_add(int l, int r, int val) {
    add(l, val);
    add(r + 1, -val);
}

int point_query(int idx) {
    int ret = 0;
    for (++idx; idx > 0; idx -= idx & -idx)
        ret += bit[idx];
    return ret;
}
```

Lưu ý: tất nhiên cũng có thể tăng một điểm đơn $A[i]$ bằng `range_add(i, i, val)`.

### 3. Cập nhật khoảng và truy vấn khoảng { #3-range-update-and-range-query }

Để hỗ trợ cả cập nhật khoảng và truy vấn khoảng chúng ta sẽ dùng hai BIT tên $B_1[]$ và $B_2[]$, khởi tạo bằng các số 0.

Giả sử chúng ta muốn tăng khoảng $[l, r]$ thêm giá trị $x$.
Tương tự như phương pháp trước, chúng ta thực hiện hai cập nhật điểm trên $B_1$: `add(B1, l, x)` và `add(B1, r+1, -x)`.
Và chúng ta cũng cập nhật $B_2$. Chi tiết sẽ được giải thích sau.

```python
def range_add(l, r, x):
    add(B1, l, x)
    add(B1, r+1, -x)
    add(B2, l, x*(l-1))
    add(B2, r+1, -x*r)
```
Sau cập nhật khoảng $(l, r, x)$ truy vấn tổng khoảng nên trả về các giá trị sau:

$$
sum[0, i]=
\begin{cases}
0 & i < l \\\\
x \cdot (i-(l-1)) & l \le i \le r \\\\
x \cdot (r-l+1) & i > r \\\\
\end{cases}
$$

Chúng ta có thể viết tổng khoảng thành hiệu của hai số hạng, dùng $B_1$ cho số hạng đầu và $B_2$ cho số hạng thứ hai.
Hiệu của các truy vấn sẽ cho chúng ta tổng tiền tố trên $[0, i]$.

$$\begin{align}
sum[0, i] &= sum(B_1, i) \cdot i - sum(B_2, i) \\\\
&= \begin{cases}
0 \cdot i - 0 & i < l\\\\
x \cdot i - x \cdot (l-1) & l \le i \le r \\\\
0 \cdot i - (x \cdot (l-1) - x \cdot r) & i > r \\\\
\end{cases}
\end{align}
$$

Biểu thức cuối chính xác bằng các số hạng yêu cầu.
Do đó chúng ta có thể dùng $B_2$ để cắt bớt các số hạng thừa khi nhân $B_1[i]\times i$.

Chúng ta có thể tìm tổng khoảng bất kỳ bằng cách tính tổng tiền tố cho $l-1$ và $r$ rồi lấy hiệu của chúng.

```python
def add(b, idx, x):
    while idx <= N:
        b[idx] += x
        idx += idx & -idx

def range_add(l,r,x):
    add(B1, l, x)
    add(B1, r+1, -x)
    add(B2, l, x*(l-1))
    add(B2, r+1, -x*r)

def sum(b, idx):
    total = 0
    while idx > 0:
        total += b[idx]
        idx -= idx & -idx
    return total

def prefix_sum(idx):
    return sum(B1, idx)*idx -  sum(B2, idx)

def range_sum(l, r):
    return prefix_sum(r) - prefix_sum(l-1)
```

## Bài tập luyện tập { #practice-problems }

* [UVA 12086 - Potentiometers](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&category=24&page=show_problem&problem=3238)
* [LOJ 1112 - Curious Robin Hood](http://www.lightoj.com/volume_showproblem.php?problem=1112)
* [LOJ 1266 - Points in Rectangle](http://www.lightoj.com/volume_showproblem.php?problem=1266 "2D Fenwick Tree")
* [Codechef - SPREAD](http://www.codechef.com/problems/SPREAD)
* [SPOJ - CTRICK](http://www.spoj.com/problems/CTRICK/)
* [SPOJ - MATSUM](http://www.spoj.com/problems/MATSUM/)
* [SPOJ - DQUERY](http://www.spoj.com/problems/DQUERY/)
* [SPOJ - NKTEAM](http://www.spoj.com/problems/NKTEAM/)
* [SPOJ - YODANESS](http://www.spoj.com/problems/YODANESS/)
* [SRM 310 - FloatingMedian](https://community.topcoder.com/stat?c=problem_statement&pm=6551&rd=9990)
* [SPOJ - Ada and Behives](http://www.spoj.com/problems/ADABEHIVE/)
* [Hackerearth - Counting in Byteland](https://www.hackerearth.com/practice/data-structures/advanced-data-structures/fenwick-binary-indexed-trees/practice-problems/algorithm/counting-in-byteland/)
* [DevSkill - Shan and String (archived)](http://web.archive.org/web/20210322010617/https://devskill.com/CodingProblems/ViewProblem/300)
* [Codeforces - Little Artem and Time Machine](http://codeforces.com/contest/669/problem/E)
* [Codeforces - Hanoi Factory](http://codeforces.com/contest/777/problem/E)
* [SPOJ - Tulip and Numbers](http://www.spoj.com/problems/TULIPNUM/)
* [SPOJ - SUMSUM](http://www.spoj.com/problems/SUMSUM/)
* [SPOJ - Sabir and Gifts](http://www.spoj.com/problems/SGIFT/)
* [SPOJ - The Permutation Game Again](http://www.spoj.com/problems/TPGA/)
* [SPOJ - Zig when you Zag](http://www.spoj.com/problems/ZIGZAG2/)
* [SPOJ - Cryon](http://www.spoj.com/problems/CRAYON/)
* [SPOJ - Weird Points](http://www.spoj.com/problems/DCEPC705/)
* [SPOJ - Its a Murder](http://www.spoj.com/problems/DCEPC206/)
* [SPOJ - Bored of Suffixes and Prefixes](http://www.spoj.com/problems/KOPC12G/)
* [SPOJ - Mega Inversions](http://www.spoj.com/problems/TRIPINV/)
* [Codeforces - Subsequences](http://codeforces.com/contest/597/problem/C)
* [Codeforces - Ball](http://codeforces.com/contest/12/problem/D)
* [GYM - The Kamphaeng Phet's Chedis](http://codeforces.com/gym/101047/problem/J)
* [Codeforces - Garlands](http://codeforces.com/contest/707/problem/E)
* [Codeforces - Inversions after Shuffle](http://codeforces.com/contest/749/problem/E)
* [GYM - Cairo Market](http://codeforces.com/problemset/gymProblem/101055/D)
* [Codeforces - Goodbye Souvenir](http://codeforces.com/contest/849/problem/E)
* [SPOJ - Ada and Species](http://www.spoj.com/problems/ADACABAA/)
* [Codeforces - Thor](https://codeforces.com/problemset/problem/704/A)
* [CSES - Forest Queries II](https://cses.fi/problemset/task/1739/)
* [Latin American Regionals 2017 - Fundraising](http://matcomgrader.com/problem/9346/fundraising/)

## Các nguồn khác { #other-sources }

* [Cây Fenwick trên Wikipedia](http://en.wikipedia.org/wiki/Fenwick_tree)
* [Hướng dẫn cây chỉ số nhị phân trên TopCoder](https://www.topcoder.com/community/data-science/data-science-tutorials/binary-indexed-trees/)
* [Cập nhật và truy vấn khoảng ](https://programmingcontests.quora.com/Tutorial-Range-Updates-in-Fenwick-Tree)
