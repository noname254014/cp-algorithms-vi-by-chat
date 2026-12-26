---
tags:
  - Translated
e_maxx_link: fenwick_tree
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/data_structures/fenwick.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Cây Fenwick

Gọi $f$ là một phép toán nhóm (phép toán hai ngôi có tính kết hợp trên một tập, có phần tử đơn vị và phần tử nghịch đảo), còn $A$ là mảng số nguyên có độ dài $N$. Ta ký hiệu phép toán $f$ ở dạng trung tố là $*$, tức là $f(x,y)=x*y$ với mọi số nguyên $x,y$. Do phép toán có tính kết hợp, khi dùng ký hiệu trung tố, ta sẽ bỏ dấu ngoặc chỉ thứ tự áp dụng phép toán.

Cây Fenwick là cấu trúc dữ liệu có thể:

* Tính giá trị của phép toán $f$ trên đoạn $[l, r]$ (tức $A_l * A_{l+1} * \dots * A_r$) trong $O(\log N)$.
* Cập nhật giá trị của một phần tử trong $A$ trong $O(\log N)$.
* Dùng $O(N)$ bộ nhớ, bằng kích thước của mảng $A$.
* Được sử dụng và cài đặt dễ dàng, đặc biệt với mảng nhiều chiều.

Ứng dụng phổ biến nhất của cây Fenwick là _tính tổng trên một đoạn_. Ví dụ, nếu phép toán nhóm là phép cộng trên tập số nguyên, tức $f(x,y)=x+y$, thì phép toán hai ngôi $*$ chính là $+$ và $A_l * A_{l+1} * \dots * A_r = A_l + A_{l+1} + \dots + A_r$.

Cây Fenwick còn được gọi là **cây chỉ số nhị phân** (Binary Indexed Tree, BIT). Cấu trúc này được mô tả lần đầu trong bài báo “A new data structure for cumulative frequency tables” (Peter M. Fenwick, 1994).

## Mô tả

### Tổng quan

Để đơn giản, giả sử phép toán $f$ được định nghĩa là $f(x,y)=x+y$ trên các số nguyên.

Cho mảng số nguyên $A[0 \dots N-1]$ (lưu ý chỉ số bắt đầu từ $0$). Cây Fenwick cũng là một mảng $T[0 \dots N-1]$, trong đó mỗi phần tử bằng tổng các phần tử của $A$ trên một đoạn $[g(i), i]$:

$$T_i = \sum_{j = g(i)}^{i}{A_j}$$

trong đó $g$ là một hàm thỏa $0 \le g(i) \le i$. Ta sẽ định nghĩa $g$ trong các phần tiếp theo.

Cấu trúc dữ liệu được gọi là cây vì có cách biểu diễn thuận tiện dưới dạng cây, dù không cần mô hình hóa cây thực sự bằng các nút và cạnh. Để xử lý mọi truy vấn, ta chỉ cần duy trì mảng $T$.

**Lưu ý:** Cây Fenwick ở đây dùng chỉ số bắt đầu từ $0$. Nhiều người dùng phiên bản có chỉ số bắt đầu từ $1$; vì vậy, phần cài đặt cũng có một phiên bản thay thế dùng chỉ số từ $1$. Hai phiên bản tương đương về độ phức tạp thời gian và bộ nhớ.

Ta có thể viết mã giả cho hai thao tác đã nêu. Đoạn mã dưới đây tính tổng các phần tử của $A$ trên đoạn $[0,r]$ và cập nhật (tăng) một phần tử $A_i$:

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

1. Trước tiên, cộng tổng trên đoạn $[g(r), r]$ (tức $T[r]$) vào kết quả.
2. Sau đó, chuyển đến đoạn $[g(g(r)-1), g(r)-1]$ và cộng tổng trên đoạn này vào kết quả.
3. Tiếp tục như vậy cho đến khi chuyển từ $[0, g(g(\dots g(r)-1 \dots -1)-1)]$ sang $[g(-1), -1]$; đây là lúc hàm `sum` dừng.

Hàm `increase` hoạt động theo cách tương tự nhưng “nhảy” theo hướng chỉ số tăng:

1. Với mỗi đoạn dạng $[g(j), j]$ thỏa $g(j) \le i \le j$, tăng tổng của đoạn đó thêm `delta`, tức thực hiện `t[j] += delta`.

Như vậy, hàm cập nhật mọi phần tử trong $T$ tương ứng với các đoạn chứa $A_i$.

Độ phức tạp của cả `sum` và `increase` phụ thuộc vào hàm $g$. Có nhiều cách chọn hàm $g$ thỏa $0 \le g(i) \le i$. Chẳng hạn, chọn $g(i)=i$ thì $T=A$, nhưng truy vấn tổng chậm. Nếu chọn $g(i)=0$, ta thu được mảng tổng tiền tố: truy vấn tổng trên $[0,i]$ chỉ mất thời gian hằng số, nhưng cập nhật chậm. Điểm khéo léo của thuật toán cây Fenwick là cách chọn đặc biệt cho $g$, giúp cả hai thao tác đều chạy trong $O(\log N)$.

### Định nghĩa $g(i)$ { data-toc-label='Định nghĩa <script type="math/tex">g(i)</script>' }

Ta tính $g(i)$ bằng một thao tác đơn giản: thay tất cả các bit $1$ tận cùng trong biểu diễn nhị phân của $i$ bằng bit $0$.

Nói cách khác, nếu bit ít quan trọng nhất của $i$ trong hệ nhị phân là $0$, thì $g(i)=i$. Nếu bit này là $1$, ta đảo bit đó cùng mọi bit $1$ liên tiếp ở cuối.

Ví dụ:

$$\begin{align}
g(11) = g(1011_2) = 1000_2 &= 8 \\\\
g(12) = g(1100_2) = 1100_2 &= 12 \\\\
g(13) = g(1101_2) = 1100_2 &= 12 \\\\
g(14) = g(1110_2) = 1110_2 &= 14 \\\\
g(15) = g(1111_2) = 0000_2 &= 0 \\\\
\end{align}$$

Có thể cài đặt thao tác này bằng các phép toán bit:

$$g(i) = i ~\&~ (i+1),$$

trong đó $\&$ là phép AND theo bit. Có thể dễ dàng kiểm chứng biểu thức này tương đương với thao tác vừa mô tả.

Bây giờ, ta cần tìm cách duyệt mọi $j$ thỏa $g(j) \le i \le j$.

Ta có thể tìm mọi $j$ như vậy bằng cách bắt đầu từ $i$ rồi bật bit $0$ cuối cùng chưa được bật. Gọi thao tác này là $h(j)$. Chẳng hạn, với $i=10$:

$$\begin{align}
10 &= 0001010_2 \\\\
h(10) = 11 &= 0001011_2 \\\\
h(11) = 15 &= 0001111_2 \\\\
h(15) = 31 &= 0011111_2 \\\\
h(31) = 63 &= 0111111_2 \\\\
\vdots &
\end{align}$$

Tương tự, có thể tính $h$ bằng phép toán bit:

$$h(j) = j ~|~ (j+1),$$

trong đó $|$ là phép OR theo bit.

Hình dưới đây minh họa một cách diễn giải cây Fenwick dưới dạng cây. Các nút biểu thị những đoạn mà chúng phụ trách.

<div style="text-align: center;">
  <img src="binary_indexed_tree.png" alt="Binary Indexed Tree">
</div>

## Cài đặt

### Tính tổng trên mảng một chiều

Dưới đây là cài đặt cây Fenwick hỗ trợ truy vấn tổng và cập nhật một phần tử.

Cây Fenwick thông thường chỉ trả lời được truy vấn tổng trên đoạn $[0,r]$ bằng `sum(int r)`. Tuy nhiên, có thể trả lời truy vấn trên đoạn $[l,r]$ bằng cách tính hai tổng trên $[0,r]$ và $[0,l-1]$ rồi lấy hiệu. Việc này được thực hiện trong phương thức `sum(int l, int r)`.

Cài đặt cũng hỗ trợ hai hàm dựng: khởi tạo cây Fenwick toàn số $0$ hoặc chuyển một mảng có sẵn sang dạng Fenwick.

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

### Xây dựng tuyến tính

Cài đặt trên cần $O(N \log N)$ thời gian. Có thể giảm xuống $O(N)$.

Ý tưởng là số $a[i]$ tại chỉ số $i$ đóng góp vào đoạn được lưu trong `bit[i]` và mọi đoạn mà chỉ số $i | (i + 1)$ đóng góp vào. Vì vậy, khi cộng các số theo thứ tự, ta chỉ cần đẩy tổng hiện tại sang đoạn tiếp theo; tổng đó lại được đẩy tiếp sang đoạn kế, cứ như vậy.

```cpp
FenwickTree(vector<int> const &a) : FenwickTree(a.size()){
    for (int i = 0; i < n; i++) {
        bit[i] += a[i];
        int r = i | (i + 1);
        if (r < n) bit[r] += bit[i];
    }
}
```

### Tìm giá trị nhỏ nhất trên $[0,r]$ trong mảng một chiều { data-toc-label='Tìm giá trị nhỏ nhất trên <script type="math/tex">[0, r]</script> trong mảng một chiều' }

Rõ ràng, không có cách đơn giản để tìm giá trị nhỏ nhất trên đoạn $[l,r]$ bằng cây Fenwick, vì cây Fenwick chỉ trả lời được truy vấn dạng $[0,r]$. Ngoài ra, mỗi khi cập nhật một giá trị, giá trị mới phải nhỏ hơn giá trị hiện tại. Cả hai hạn chế này xuất phát từ việc phép toán $\min$ trên tập số nguyên không tạo thành một nhóm, vì không có phần tử nghịch đảo.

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

Lưu ý: có thể cài đặt cây Fenwick hỗ trợ truy vấn giá trị nhỏ nhất tùy ý trên đoạn và cập nhật tùy ý. Bài báo [Efficient Range Minimum Queries using Binary Indexed Trees](http://ioinformatics.org/oi/pdf/v9_2015_39_44.pdf) trình bày cách tiếp cận đó. Tuy nhiên, cần duy trì thêm một cây chỉ số nhị phân thứ hai trên dữ liệu, có cấu trúc hơi khác; một cây không đủ để lưu giá trị của mọi phần tử trong mảng. Cách cài đặt này cũng phức tạp hơn nhiều so với cài đặt thông thường cho truy vấn tổng.

### Tính tổng trên mảng hai chiều

Như đã nêu, việc cài đặt cây Fenwick cho mảng nhiều chiều rất dễ dàng.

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

### Cách tiếp cận dùng chỉ số bắt đầu từ 1

Với cách này, ta thay đổi đôi chút yêu cầu và định nghĩa của $T[]$ và $g()$. Ta muốn $T[i]$ lưu tổng trên $[g(i)+1; i]$. Điều này làm thay đổi một chút cách cài đặt và cho phép định nghĩa $g(i)$ tương tự một cách thuận tiện:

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

Ta tính $g(i)$ bằng cách đảo bit $1$ cuối cùng trong biểu diễn nhị phân của $i$:

$$\begin{align}
g(7) = g(111_2) = 110_2 &= 6 \\\\
g(6) = g(110_2) = 100_2 &= 4 \\\\
g(4) = g(100_2) = 000_2 &= 0 \\\\
\end{align}$$

Có thể tách bit $1$ cuối cùng bằng biểu thức $i ~\&~ (-i)$, nên phép toán được viết thành:

$$g(i) = i - (i ~\&~ (-i)).$$

Ta cũng dễ thấy khi cập nhật $A[j]$, cần thay đổi mọi giá trị $T[j]$ trong dãy $i,~ h(i),~ h(h(i)),~ \dots$, trong đó:

$$h(i) = i + (i ~\&~ (-i)).$$

Ưu điểm chính của cách này là các phép toán nhị phân bổ trợ cho nhau rất thuận tiện.

Có thể dùng cài đặt sau giống các cài đặt khác, nhưng bên trong cấu trúc sử dụng chỉ số bắt đầu từ $1$.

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

## Các thao tác trên đoạn

Cây Fenwick có thể hỗ trợ các thao tác trên đoạn sau:

1. Cập nhật một điểm, truy vấn trên đoạn.
2. Cập nhật trên đoạn, truy vấn một điểm.
3. Cập nhật trên đoạn, truy vấn trên đoạn.

### 1. Cập nhật một điểm, truy vấn trên đoạn

Đây chính là cây Fenwick thông thường đã trình bày ở trên.

### 2. Cập nhật trên đoạn, truy vấn một điểm

Bằng một số thủ thuật đơn giản, ta có thể thực hiện các thao tác ngược lại: tăng giá trị trên một đoạn và truy vấn một giá trị đơn lẻ.

Khởi tạo cây Fenwick bằng các số $0$. Giả sử cần tăng đoạn $[l,r]$ thêm $x$. Ta thực hiện hai cập nhật điểm trên cây Fenwick: `add(l, x)` và `add(r+1, -x)`.

Để lấy giá trị $A[i]$, ta chỉ cần tính tổng tiền tố bằng cách thông thường. Có thể thấy điều này đúng bằng cách xét lại thao tác tăng vừa nêu. Nếu $i<l$, hai lần cập nhật không ảnh hưởng đến truy vấn nên tổng nhận được là $0$. Nếu $i \in [l,r]$, kết quả là $x$ do lần cập nhật thứ nhất. Nếu $i>r$, lần cập nhật thứ hai triệt tiêu ảnh hưởng của lần thứ nhất.

Cài đặt dưới đây dùng chỉ số bắt đầu từ $1$.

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

Lưu ý: dĩ nhiên, cũng có thể tăng một điểm duy nhất $A[i]$ bằng `range_add(i, i, val)`.

### 3. Cập nhật trên đoạn, truy vấn trên đoạn

Để hỗ trợ cả cập nhật trên đoạn lẫn truy vấn trên đoạn, ta dùng hai cây BIT là $B_1[]$ và $B_2[]$, ban đầu đều bằng $0$.

Giả sử cần tăng đoạn $[l,r]$ thêm giá trị $x$. Tương tự phương pháp trước, ta thực hiện hai cập nhật điểm trên $B_1$: `add(B1, l, x)` và `add(B1, r+1, -x)`. Ta cũng cập nhật $B_2$; chi tiết sẽ được giải thích sau.

```python
def range_add(l, r, x):
    add(B1, l, x)
    add(B1, r+1, -x)
    add(B2, l, x*(l-1))
    add(B2, r+1, -x*r)
```

Sau khi cập nhật đoạn $(l,r,x)$, truy vấn tổng đoạn cần trả về các giá trị sau:

$$
sum[0, i]=
\begin{cases}
0 & i < l \\\\
x \cdot (i-(l-1)) & l \le i \le r \\\\
x \cdot (r-l+1) & i > r \\\\
\end{cases}
$$

Ta có thể viết tổng đoạn thành hiệu của hai số hạng, trong đó dùng $B_1$ cho số hạng thứ nhất và $B_2$ cho số hạng thứ hai. Hiệu của các truy vấn sẽ cho tổng tiền tố trên $[0,i]$:

$$\begin{align}
sum[0, i] &= sum(B_1, i) \cdot i - sum(B_2, i) \\\\
&= \begin{cases}
0 \cdot i - 0 & i < l\\\\
x \cdot i - x \cdot (l-1) & l \le i \le r \\\\
0 \cdot i - (x \cdot (l-1) - x \cdot r) & i > r \\\\
\end{cases}
\end{align}
$$

Biểu thức cuối đúng bằng các giá trị cần tìm. Vì vậy, ta có thể dùng $B_2$ để loại bỏ phần thừa khi nhân $B_1[i] \times i$.

Có thể tính tổng trên đoạn bất kỳ bằng cách tính tổng tiền tố tại $l-1$ và $r$, rồi lấy hiệu:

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

## Bài tập thực hành

* [UVA 12086 - Potentiometers](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&category=24&page=show_problem&problem=3238)
* [LOJ 1112 - Curious Robin Hood](http://www.lightoj.com/volume_showproblem.php?problem=1112)
* [LOJ 1266 - Points in Rectangle](http://www.lightoj.com/volume_showproblem.php?problem=1266 "2D Fenwick Tree")
* [CodeChef - SPREAD](http://www.codechef.com/problems/SPREAD)
* [SPOJ - CTRICK](http://www.spoj.com/problems/CTRICK/)
* [SPOJ - MATSUM](http://www.spoj.com/problems/MATSUM/)
* [SPOJ - DQUERY](http://www.spoj.com/problems/DQUERY/)
* [SPOJ - NKTEAM](http://www.spoj.com/problems/NKTEAM/)
* [SPOJ - YODANESS](http://www.spoj.com/problems/YODANESS/)
* [SRM 310 - FloatingMedian](https://community.topcoder.com/stat?c=problem_statement&pm=6551&rd=9990)
* [SPOJ - Ada and Behives](http://www.spoj.com/problems/ADABEHIVE/)
* [HackerEarth - Counting in Byteland](https://www.hackerearth.com/practice/data-structures/advanced-data-structures/fenwick-binary-indexed-trees/practice-problems/algorithm/counting-in-byteland/)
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

## Nguồn tham khảo khác

* [Cây Fenwick trên Wikipedia](http://en.wikipedia.org/wiki/Fenwick_tree)
* [Hướng dẫn về cây chỉ số nhị phân trên TopCoder](https://www.topcoder.com/community/data-science/data-science-tutorials/binary-indexed-trees/)
* [Cập nhật và truy vấn trên đoạn](https://programmingcontests.quora.com/Tutorial-Range-Updates-in-Fenwick-Tree)
