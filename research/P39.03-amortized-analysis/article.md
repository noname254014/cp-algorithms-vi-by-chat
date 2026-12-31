# Phân tích khấu hao và cấu trúc dữ liệu tự điều chỉnh

**P39.03** · Bài tổng hợp kiến thức đã biết, không đề xuất thuật toán mới.
**Trạng thái:** bản nháp do AI (Claude) soạn; mã mẫu đã chạy kiểm thử; **chưa được người hay AI độc lập phản biện**.

## Tóm tắt

Một thao tác có thể rất đắt trong khi cả dãy thao tác vẫn rẻ. Bài này định nghĩa chi phí khấu hao và trình bày ba cách chứng minh (gộp, kế toán, thế năng) trên mảng động và bộ đếm nhị phân. Sau đó phương pháp thế năng được dùng để chứng minh đầy đủ Bổ đề truy cập của cây splay. Hai ranh giới cần nhớ: khấu hao không phải trung bình theo xác suất, và một cận khấu hao chỉ đúng cho tập thao tác đã phân tích. Phần cuối tóm tắt tình trạng giả thuyết tối ưu động. Giới hạn: không chứng minh cận của DSU hay của heap Fibonacci.

## 1. Vấn đề

`std::vector::push_back` đôi khi phải xin vùng nhớ lớn hơn và chép toàn bộ phần tử sang đó. Lần gọi đó tốn thời gian tỉ lệ với số phần tử. Nhưng tài liệu thư viện vẫn ghi độ phức tạp là **hằng số khấu hao** [cppreference]. Câu hỏi của bài:

- **RQ1.** Chi phí khấu hao được định nghĩa thế nào, và khác gì chi phí trung bình hay kỳ vọng?
- **RQ2.** Các phương pháp chứng minh liên hệ với nhau ra sao?
- **RQ3.** Vì sao cây splay đạt $O(\log n)$ khấu hao, còn cách "quay nút vừa tìm lên gốc" thì không?

## 2. Chi phí khấu hao

Xét một cấu trúc dữ liệu ở trạng thái đầu $D_0$ và một dãy $m$ thao tác. Ký hiệu:

| Ký hiệu | Ý nghĩa |
|---|---|
| $D_i$ | trạng thái sau thao tác thứ $i$ |
| $c_i$ | chi phí thật của thao tác thứ $i$ |
| $a_i$ | chi phí khấu hao gán cho thao tác thứ $i$ |
| $\Phi$ | hàm thế năng: gán cho mỗi trạng thái một số thực |
| $\lg$ | logarit cơ số 2 |

**Định nghĩa.** Các số $a_i$ là chi phí khấu hao hợp lệ nếu với **mọi** dãy thao tác được phép và mọi $k \le m$:
$$\sum_{i=1}^{k} c_i \le \sum_{i=1}^{k} a_i.$$

Định nghĩa không có xác suất. Đó là bảo đảm cho trường hợp xấu nhất của **tổng**, không phải của từng thao tác. Bốn khái niệm dễ lẫn:

| Khái niệm | Lấy trung bình theo | Bảo đảm cho | Cần giả thiết |
|---|---|---|---|
| Xấu nhất từng thao tác | không lấy | mỗi thao tác | không |
| Khấu hao | các thao tác trong một dãy | tổng của mọi dãy | tập thao tác cố định |
| Kỳ vọng (ngẫu nhiên hóa) | bit ngẫu nhiên của thuật toán | giá trị kỳ vọng, mọi đầu vào | có nguồn ngẫu nhiên |
| Trung bình (average-case) | phân phối đầu vào | đầu vào lấy từ phân phối đó | đúng phân phối |

## 3. Phương pháp gộp: mảng động

**Mô hình chi phí.** Ghi một phần tử (mới hoặc chép sang chỗ khác) tốn 1 đơn vị. Ta giả thiết xin vùng nhớ không khởi tạo tốn $O(1)$.

Mảng bắt đầu với dung lượng 1 và **gấp đôi** khi đầy. Chín lần đẩy đầu tiên:

| Lần đẩy $m$ | Dung lượng sau | Số phần tử chép | $c_m$ | Tổng chi phí | Số dư ($3m$ − tổng) |
|---|---|---|---|---|---|
| 1 | 1 | 0 | 1 | 1 | 2 |
| 2 | 2 | 1 | 2 | 3 | 3 |
| 3 | 4 | 2 | 3 | 6 | 3 |
| 4 | 4 | 0 | 1 | 7 | 5 |
| 5 | 8 | 4 | 5 | 12 | 3 |
| 6 | 8 | 0 | 1 | 13 | 5 |
| 7 | 8 | 0 | 1 | 14 | 7 |
| 8 | 8 | 0 | 1 | 15 | 9 |
| 9 | 16 | 8 | 9 | 24 | 3 |

**Gộp** nghĩa là tính thẳng tổng. Sau $m$ lần đẩy, dung lượng $C$ là lũy thừa của 2 nhỏ nhất không bé hơn $m$, nên $C < 2m$. Các lần chép có cỡ $1, 2, 4, \dots, C/2$. Vậy
$$\sum_{i=1}^{m} c_i = m + (1 + 2 + \dots + C/2) = m + C - 1 < 3m.$$
Mỗi lần đẩy có chi phí khấu hao 3.

**Vì sao phải gấp đôi?** Nếu mỗi lần đầy chỉ tăng thêm $k$ ô, các lần chép có cỡ $k, 2k, 3k, \dots$. Tổng là $\Theta(m^2/k)$, tức $\Theta(m/k)$ mỗi lần đẩy. Với hệ số tăng $\alpha > 1$ cố định (bỏ qua làm tròn), tổng số phần tử chép nhỏ hơn $m\,\alpha/(\alpha-1)$, vẫn tuyến tính.

## 4. Phương pháp kế toán

Phương pháp gộp cần tính được tổng. Phương pháp **kế toán** (còn gọi là phương pháp người giữ ngân hàng) chỉ cần lập luận cục bộ. Mỗi lần đẩy nộp 3 đồng:

- 1 đồng trả cho việc ghi phần tử mới;
- 2 đồng gửi vào tài khoản để trả cho các lần chép sau này.

**Bất biến.** Gọi $s$ là số phần tử. Sau mỗi lần đẩy, số dư bằng $2s - C + 1$.

**Chứng minh** bằng quy nạp. Sau lần đẩy đầu, $s = C = 1$ và số dư là 2. Nếu lần đẩy không đổi dung lượng, $s$ tăng 1 và số dư tăng 2. Nếu mảng đầy ($s = C$), số dư đang là $C + 1$, đủ trả $C$ lần chép và còn 1. Cộng thêm 2 được 3, đúng bằng $2(C+1) - 2C + 1$. $\square$

Vì $C < 2s$ khi $s \ge 1$, số dư luôn dương. Do đó tổng chi phí thật không vượt tổng số đồng đã nộp, là $3m$. Đồng tiền chỉ tồn tại trong chứng minh; chương trình không lưu chúng.

## 5. Phương pháp thế năng

Thay vì theo dõi từng đồng, ta mô tả số dư bằng một hàm của trạng thái. Đặt
$$a_i = c_i + \Phi(D_i) - \Phi(D_{i-1}).$$

**Định lý 1.** $\sum_{i=1}^{m} c_i = \sum_{i=1}^{m} a_i + \Phi(D_0) - \Phi(D_m)$.

**Chứng minh.** Cộng các đẳng thức định nghĩa; các số hạng $\Phi$ ở giữa triệt tiêu. $\square$

Hệ quả: nếu $\Phi(D_k) \ge \Phi(D_0)$ với mọi $k$ thì các $a_i$ là chi phí khấu hao hợp lệ. Cách thường dùng là chọn $\Phi(D_0) = 0$ và $\Phi \ge 0$. Hai cách nhìn "người giữ ngân hàng" (kế toán) và "nhà vật lý" (thế năng) tương đương nhau [tarjan1985]: số dư chính là thế năng.

**Ví dụ: bộ đếm nhị phân.** Bộ đếm bắt đầu từ 0, chi phí là số bit bị lật. Chọn $\Phi$ = số bit 1. Một phép tăng lật $t$ bit 1 ở cuối về 0, rồi lật một bit 0 thành 1:

- chi phí thật $c = t + 1$;
- thế năng đổi $\Delta\Phi = 1 - t$;
- chi phí khấu hao $a = c + \Delta\Phi = 2$.

Theo Định lý 1, sau $m$ phép tăng, tổng số lần lật đúng bằng $2m - b(m)$, trong đó $b(m)$ là số bit 1 của $m$. Ví dụ $m = 8$ cần 15 lần lật.

**Thêm phép giảm thì sao?** Đặt bộ đếm ở $2^k - 1$ rồi tăng, giảm, tăng, giảm. Mỗi phép lật $k + 1$ bit, lặp mãi. Vậy "$O(1)$ khấu hao" là tính chất của cấu trúc **cùng với** tập thao tác, không phải của riêng cấu trúc.

## 6. Thêm phép xóa: chọn ngưỡng và thế năng

Cách tự nhiên là gấp đôi khi đầy và giảm một nửa khi chỉ còn đầy một nửa. Cách này hỏng. Khi $s = C$, một lần đẩy làm dung lượng thành $2C$. Lấy ra ngay sau đó lại làm mảng còn đúng một nửa và phải co về $C$. Hai thao tác xen kẽ, mỗi lần tốn $\Theta(C)$.

Cách sửa: chỉ co khi còn đầy **một phần tư**.

**Định lý 2.** Với $\Phi = |2s - C|$, mọi phép đẩy và lấy đều có chi phí khấu hao không quá 3.

**Chứng minh.** Chi phí của phép lấy là 1 (bỏ phần tử) cộng số phần tử phải chép.

| Trường hợp | $c$ | $\Phi$ trước → sau | $c + \Delta\Phi$ |
|---|---|---|---|
| đẩy, không đổi dung lượng | 1 | tăng nhiều nhất 2 | $\le 3$ |
| đẩy khi $s = C$ | $C + 1$ | $C \to 2$ | 3 |
| lấy, không đổi dung lượng | 1 | tăng nhiều nhất 2 | $\le 3$ |
| lấy làm $s$ còn $C/4$, với $C \ge 4$ | $C/4 + 1$ | $C/2 - 2 \to 0$ | $3 - C/4$ |
| lấy làm mảng rỗng, với $C = 2$ | 1 | $0 \to 1$ | 2 |

Sau mỗi thao tác, $C = 1$ hoặc $C/4 < s \le C$, nên các trường hợp trên là đủ. $\square$

Trạng thái đầu có $\Phi = |0 - 1| = 1$. Theo Định lý 1, $m$ thao tác bất kỳ tốn tổng cộng không quá $3m + 1$.

```cpp
#pragma once
#include <algorithm>
#include <cassert>
#include <cstddef>
#include <cstdint>
#include <memory>
#include <vector>

// Mảng động: gấp đôi khi đầy, giảm một nửa khi chỉ còn đầy 1/4.
// cost() đếm số lần ghi hoặc xóa một phần tử, kể cả khi chép sang vùng nhớ mới.
class DynArray {
public:
    void push(int value) {
        if (size_ == capacity_) reallocate(2 * capacity_);
        data_[size_++] = value;
        ++cost_;
    }
    void pop() {
        assert(size_ > 0);
        --size_;
        ++cost_;
        if (capacity_ > 1 && size_ <= capacity_ / 4) reallocate(capacity_ / 2);
    }
    int operator[](std::size_t i) const {
        assert(i < size_);
        return data_[i];
    }
    std::size_t size() const { return size_; }
    std::size_t capacity() const { return capacity_; }
    std::uint64_t cost() const { return cost_; }

private:
    void reallocate(std::size_t new_capacity) {
        std::unique_ptr<int[]> next(new int[new_capacity]);
        std::copy(data_.get(), data_.get() + size_, next.get());
        cost_ += size_;
        data_ = std::move(next);
        capacity_ = new_capacity;
    }
    std::unique_ptr<int[]> data_{new int[1]};
    std::size_t size_ = 0, capacity_ = 1;
    std::uint64_t cost_ = 0;
};

// Bộ đếm nhị phân dài tùy ý. flips() đếm số bit đã bị lật.
class BinaryCounter {
public:
    void increment() {
        std::size_t i = 0;
        while (i < bits_.size() && bits_[i]) flip(i++);
        if (i == bits_.size()) bits_.push_back(false);
        flip(i);
    }
    void decrement() {
        assert(ones_ > 0);
        std::size_t i = 0;
        while (!bits_[i]) flip(i++);
        flip(i);
    }
    std::uint64_t value() const {  // chỉ đúng khi giá trị vừa 64 bit
        std::uint64_t v = 0;
        for (std::size_t i = 0; i < bits_.size() && i < 64; ++i)
            if (bits_[i]) v |= std::uint64_t{1} << i;
        return v;
    }
    std::size_t ones() const { return ones_; }
    std::uint64_t flips() const { return flips_; }

private:
    void flip(std::size_t i) {
        bits_[i] = !bits_[i];
        if (bits_[i]) ++ones_;
        else --ones_;
        ++flips_;
    }
    std::vector<bool> bits_;
    std::size_t ones_ = 0;
    std::uint64_t flips_ = 0;
};
```

Kỹ thuật nhân đôi và co bảng là nội dung giáo trình; xem chương phân tích khấu hao của CLRS [clrs2022].

## 7. Cấu trúc tự điều chỉnh: cây splay

Cây tìm kiếm cân bằng (AVL, đỏ-đen) giữ thêm thông tin để chiều cao luôn là $O(\log n)$. Cấu trúc **tự điều chỉnh** không giữ thông tin đó. Nó sửa hình dạng cây mỗi lần truy cập, và chấp nhận một số thao tác đắt. Chi phí ở đây là số phép quay.

Phép quay đưa nút $x$ lên trên cha $p$ và giữ nguyên thứ tự khóa:

```
    p            x
   / \          / \
  x   C  -->   A   p
 / \              / \
A   B            B   C
```

### 7.1. Cách tự nhiên: quay lên gốc

Ý đầu tiên: tìm thấy $x$ thì quay $x$ với cha nó, lặp đến khi $x$ là gốc. Cách này tên là **move-to-root**. Allen và Munro đã phân tích nó: tốt khi các truy cập độc lập theo một phân phối cố định [allen1978], nhưng không tốt theo nghĩa khấu hao [sleator1985].

**Định lý 3.** Chèn $1, 2, \dots, n$ để được một đường thẳng, rồi truy cập lần lượt $1, 2, \dots, n$ bằng move-to-root. Tổng số phép quay đúng bằng $n(n-1)/2 + n - 1$.

**Chứng minh.** Cây ban đầu có gốc $n$, mỗi nút chỉ có con trái. Truy cập 1 tốn $n - 1$ phép quay. Sau khi truy cập $k < n$, gốc là $k$; hai bên là hai dây chỉ gồm con trái: bên trái là $k-1, \dots, 1$, bên phải là $n, n-1, \dots, k+1$. Điều này đúng với $k = 1$. Nút $k+1$ ở độ sâu $n - k$. Quay nó lên gốc biến dây $n, \dots, k+2$ thành cây con phải và gốc cũ $k$ thành con trái, tức là hình dạng trên với $k+1$. Cộng lại được $(n-1) + \sum_{k=1}^{n-1}(n-k)$. $\square$

Sau lượt truy cập trên, cây trở lại đúng đường thẳng ban đầu. Lặp lại mãi, mỗi truy cập tốn trung bình khoảng $n/2$ phép quay.

### 7.2. Splay

Sleator và Tarjan sửa đúng một chỗ [sleator1985]. Gọi $p$ là cha, $g$ là ông của $x$. Lặp ba bước sau đến khi $x$ là gốc:

- **zig** ($p$ là gốc): quay $x$.
- **zig-zig** ($x$ và $p$ cùng phía): quay **$p$ trước**, rồi quay $x$.
- **zig-zag** ($x$ và $p$ khác phía): quay $x$ hai lần.

Zig-zig:

```
      g              x
     / \            / \
    p   D          A   p
   / \      -->       / \
  x   C              B   g
 / \                    / \
A   B                  C   D
```

Zig-zag:

```
    g               x
   / \            /   \
  p   D          p     g
 / \     -->    / \   / \
A   x          A   B C   D
   / \
  B   C
```

Trong mã, khác biệt với move-to-root chỉ là một dòng trong hàm `splay`. Tham số `ZigZig = false` cho lại move-to-root để so sánh.

```cpp
#pragma once
#include <cstddef>
#include <cstdint>
#include <vector>

// Cây splay lưu một tập số nguyên. Chỉ số 0 nghĩa là "không có nút".
// ZigZig = false biến splay thành "move-to-root" (chỉ để so sánh).
template <bool ZigZig = true>
class SplayTree {
public:
    struct Node { int key = 0, left = 0, right = 0, parent = 0; };

    // Tìm khóa. Nút cuối cùng đi qua luôn được splay, kể cả khi không tìm thấy.
    bool contains(int key) {
        int v = root_, last = 0;
        while (v) {
            last = v;
            if (key == nodes_[v].key) break;
            v = key < nodes_[v].key ? nodes_[v].left : nodes_[v].right;
        }
        if (last) splay(last);
        return v != 0;
    }

    // Chèn bằng cách splay rồi tách cây tại gốc; khóa mới trở thành gốc.
    void insert(int key) {
        if (contains(key)) return;
        const int v = static_cast<int>(nodes_.size());
        nodes_.push_back({key, 0, 0, 0});
        const int r = root_;
        root_ = v;
        if (!r) return;
        const bool below = key < nodes_[r].key;  // khóa mới đứng ngay trước r
        const int moved = below ? nodes_[r].left : nodes_[r].right;
        (below ? nodes_[v].right : nodes_[v].left) = r;
        (below ? nodes_[v].left : nodes_[v].right) = moved;
        (below ? nodes_[r].left : nodes_[r].right) = 0;
        nodes_[r].parent = v;
        if (moved) nodes_[moved].parent = v;
    }

    int root() const { return root_; }
    const Node& node(int v) const { return nodes_[v]; }
    std::size_t node_count() const { return nodes_.size() - 1; }
    std::uint64_t rotations() const { return rotations_; }

private:
    // Đưa x lên trên cha của nó, giữ nguyên thứ tự giữa.
    void rotate(int x) {
        const int p = nodes_[x].parent, g = nodes_[p].parent;
        const bool left = nodes_[p].left == x;
        const int middle = left ? nodes_[x].right : nodes_[x].left;
        (left ? nodes_[p].left : nodes_[p].right) = middle;
        if (middle) nodes_[middle].parent = p;
        (left ? nodes_[x].right : nodes_[x].left) = p;
        nodes_[p].parent = x;
        nodes_[x].parent = g;
        if (g) (nodes_[g].left == p ? nodes_[g].left : nodes_[g].right) = x;
        ++rotations_;
    }

    void splay(int x) {
        while (nodes_[x].parent) {
            const int p = nodes_[x].parent, g = nodes_[p].parent;
            if (g) {
                const bool zig_zig = (nodes_[g].left == p) == (nodes_[p].left == x);
                rotate(ZigZig && zig_zig ? p : x);  // zig-zig: quay cha trước
            }
            rotate(x);
        }
        root_ = x;
    }

    std::vector<Node> nodes_ = std::vector<Node>(1);
    int root_ = 0;
    std::uint64_t rotations_ = 0;
};
```

Phép chèn splay nút cuối cùng trên đường tìm. Nút đó đứng ngay trước hoặc ngay sau khóa mới, nên khóa mới có thể làm gốc và chia cây tại đó.

### 7.3. Bổ đề truy cập

Gọi $s(v)$ là số nút trong cây con gốc $v$, và $r(v) = \lg s(v)$ là **hạng** của $v$. Chọn $\Phi = \sum_v r(v)$. Chi phí của một lần splay là số phép quay, hoặc 1 nếu không quay [sleator1985].

**Bổ đề truy cập** [sleator1985]. Chi phí khấu hao để splay $x$ trong cây gốc $t$ không quá $3\,(r(t) - r(x)) + 1$.

**Chứng minh.** Sự kiện cần dùng: nếu $a, b > 0$ và $a + b \le c$ thì $\lg a + \lg b \le 2\lg c - 2$, vì $ab \le \big((a+b)/2\big)^2 \le c^2/4$. Xét một bước, ký hiệu $r, s$ trước bước và $r', s'$ sau bước. Chỉ $x, p, g$ đổi hạng.

- **zig.** $a = 1 + r'(x) + r'(p) - r(x) - r(p)$. Vì $r'(x) = r(p)$ và $r'(p) \le r'(x)$, ta có $a \le 1 + r'(x) - r(x) \le 1 + 3\,(r'(x) - r(x))$.
- **zig-zig.** $a = 2 + r'(x) + r'(p) + r'(g) - r(x) - r(p) - r(g)$. Vì $r'(x) = r(g)$, $r'(p) \le r'(x)$ và $r(p) \ge r(x)$, ta có $a \le 2 + r'(x) + r'(g) - 2r(x)$. Cây con cũ của $x$ (gồm $x, A, B$) và cây con mới của $g$ (gồm $g, C, D$) rời nhau và đều nằm trong cây con mới của $x$. Vậy $r(x) + r'(g) \le 2r'(x) - 2$. Thay vào được $a \le 3\,(r'(x) - r(x))$.
- **zig-zag.** Tương tự, $a \le 2 + r'(p) + r'(g) - 2r(x)$. Cây con mới của $p$ và của $g$ rời nhau, nên $r'(p) + r'(g) \le 2r'(x) - 2$. Vậy $a \le 2\,(r'(x) - r(x)) \le 3\,(r'(x) - r(x))$.

Cộng qua mọi bước, các hạng trung gian của $x$ triệt tiêu. Cuối cùng $x$ là gốc nên hạng của nó là $r(t)$. Chỉ bước cuối có thể là zig, đóng góp thêm 1. $\square$

**Chỗ move-to-root hỏng.** Ở trường hợp cùng phía, move-to-root quay $x$ hai lần. Cây con mới của $g$ khi đó gồm $g, p, B, C, D$. Nó chứa $B$, nên không rời cây con cũ của $x$, và bước dùng sự kiện ở trên không còn đúng.

### 7.4. Hệ quả

Với $n$ khóa: $r(t) = \lg n$ và $r(x) \ge 0$, nên mỗi truy cập có chi phí khấu hao không quá $3\lg n + 1$. Vì $0 \le \Phi \le n\lg n$, $m$ truy cập tốn không quá
$$m\,(3\lg n + 1) + n\lg n \quad \text{phép quay}.$$

Phép chèn làm thế năng tăng thêm nhiều nhất $\lg(n+1)$ cho gốc mới, nên cũng là $O(\log n)$ khấu hao.

**Phải splay cả khi tìm không thấy.** Nếu không, việc tìm lặp lại một khóa vắng nằm dưới một đường dài sẽ tốn $\Theta(n)$ mỗi lần, vì cây không đổi.

### 7.5. Các tính chất khác

Đổi trọng số của nút trong Bổ đề truy cập cho ra những cận mạnh hơn [sleator1985]. Đánh số khóa $1..n$ theo thứ tự và gọi $i_j$ là khóa của truy cập thứ $j$. Bốn kết quả sau được phát biểu, không chứng minh lại ở đây:

| Tính chất | Tổng chi phí cho $m$ truy cập trên $n$ khóa | Ghi chú |
|---|---|---|
| Tối ưu tĩnh | $O\big(m + \sum_i q(i)\lg(m/q(i))\big)$ | $q(i) \ge 1$ là số lần truy cập khóa $i$ |
| Ngón tay tĩnh | $O\big(n\lg n + m + \sum_j \lg(\lvert i_j - f\rvert + 1)\big)$ | $f$ là một khóa cố định bất kỳ |
| Tập làm việc | $O\big(n\lg n + m + \sum_j \lg(t(j) + 1)\big)$ | $t(j)$ là số khóa khác nhau đã truy cập từ lần trước của $i_j$ |
| Truy cập tuần tự | $O(n)$ khi truy cập mỗi khóa một lần theo thứ tự | chứng minh riêng [tarjan1985seq] |

Chương trình đếm số phép quay khi truy cập $1..n$ từ cây đường thẳng ở mục 7.1. Đây là số đếm xác định, không phải đo thời gian:

| $n$ | splay | move-to-root |
|---|---|---|
| 1 000 | 4 374 | 500 499 |
| 4 000 | 17 620 | 8 001 999 |
| 16 000 | 70 594 | 128 007 999 |

Truy cập đầu tiên tốn đúng $n - 1$ phép quay ở cả hai. Khác biệt nằm ở các truy cập sau.

## 8. Tối ưu động

Sleator và Tarjan giả thuyết rằng, với mọi dãy truy cập, splay chỉ tốn hơn thuật toán cây tìm kiếm ngoại tuyến tốt nhất một hằng số nhân, cộng thêm $O(n)$ [sleator1985]. Thuật toán ngoại tuyến biết trước cả dãy và được phép quay giữa các truy cập. Giả thuyết này **chưa được chứng minh**.

| Kết quả | Tỉ số cạnh tranh | Tình trạng |
|---|---|---|
| Cây cân bằng bất kỳ | $O(\log n)$ | hiển nhiên |
| Tango tree [demaine2007] | $O(\log\log n)$ | đã công bố |
| Splay [chmel2026] | $O\big(\log\log n \cdot \log^2\log\log n\big)$ | **bản thảo** arXiv tháng 7/2026 |

Theo tóm tắt của [chmel2026], trước đó chưa biết tỉ số $o(\log n)$ nào cho splay. Bài này chỉ đọc tóm tắt, không kiểm chứng minh. Chưa thấy thông tin bản thảo đã qua bình duyệt (tra ngày 31/12/2026).

## 9. Khấu hao ở nơi khác

- **Hàng đợi bằng hai ngăn xếp.** Mỗi phần tử vào ngăn thứ nhất, chuyển sang ngăn thứ hai nhiều nhất một lần, rồi ra. Vậy mỗi thao tác là $O(1)$ khấu hao. Xem [hàng đợi tìm min](../../src/data_structures/stack_queue_modification.md).
- **Hợp tập rời nhau.** Với $m \ge n$ phép find xen $n - 1$ phép union, hợp theo trọng số kèm nén đường đi tốn $\Theta(m\,\alpha(m,n))$ trong trường hợp xấu nhất [tarjan1975]. Xem [bài DSU](../../src/data_structures/disjoint_set_union.md) và cận dưới cell-probe ở [P39.01](../P39.01-models-of-computation/article.md).
- **Heap Fibonacci.** Chèn và giảm khóa tốn $O(1)$ khấu hao, xóa min tốn $O(\log n)$ khấu hao [fredman1987]. Nhờ đó Dijkstra chạy trong $O(m + n\log n)$, với $n$ đỉnh và $m$ cạnh.

## 10. Giới hạn của cận khấu hao

- **Độ trễ.** Một thao tác riêng lẻ vẫn có thể tốn $\Theta(n)$. Hệ thời gian thực cần cận cho từng thao tác. Với mảng động, có thể **khử khấu hao**: giữ cả mảng cũ và mảng mới, mỗi lần đẩy chép thêm một phần tử cũ.
- **Cấu trúc bền (persistent).** Lập luận thế năng giả thiết mỗi phiên bản chỉ được dùng một lần. Giả sử hàng đợi hai ngăn xếp có $n$ phần tử ở ngăn vào và ngăn ra rỗng. Lấy $k$ lần **trên cùng phiên bản đó** tốn $\Theta(kn)$. Okasaki xử lý bằng tính toán lười [okasaki1998].
- **Thao tác ngoài phạm vi.** Thêm một loại thao tác có thể phá cận, như phép giảm của bộ đếm.
- **Cây splay sửa cây cả khi đọc.** Vì `contains` thay đổi cấu trúc, các luồng đọc đồng thời cần khóa. Mỗi lần đọc cũng ghi bộ nhớ.
- **Không phải số đo thời gian.** Bài không đo tốc độ và không so splay với `std::set`.

## 11. Kiểm chứng bằng chương trình

Hai tệp test trong `tests/` chạy với AddressSanitizer và UBSan:

| Phát biểu | Cách kiểm |
|---|---|
| Định lý 2 | tính $c + \Delta\Phi \le 3$ sau từng phép đẩy, lấy; so nội dung với `std::vector` |
| $\sum c_i = m + C - 1$ | $m \le 5000$ |
| Tổng số lần lật $= 2m - b(m)$ | $m \le 100\,000$ |
| Bổ đề truy cập | tính lại $\Phi$ từ cấu trúc cây sau mỗi truy cập, $n \le 200$ |
| Định lý 3 | đẳng thức với $n \le 60$ và với 1000, 4000, 16 000 |
| Nội dung cây | so với `std::set`, kiểm thứ tự giữa và con trỏ cha |

Test chỉ thử hữu hạn trường hợp. Chúng bắt lỗi cài đặt và lỗi tính toán, không thay cho chứng minh.

## 12. Lỗi thường gặp

- Hiểu "$O(1)$ khấu hao" thành "mỗi thao tác $O(1)$".
- Hiểu khấu hao thành trung bình ngẫu nhiên.
- Chọn thế năng có thể xuống dưới giá trị đầu mà không kiểm tra.
- Tăng dung lượng thêm một hằng số thay vì nhân với hệ số.
- Co mảng ngay khi còn đầy một nửa.
- Không splay khi tìm hụt.
- Quay $x$ trước trong trường hợp zig-zig, tức là viết nhầm thành move-to-root.

## 13. Kết luận

Phân tích khấu hao chuyển chi phí của thao tác đắt cho các thao tác rẻ đã đi trước. Phương pháp gộp dùng khi tổng tính được trực tiếp. Phương pháp kế toán và thế năng là hai cách nhìn của cùng một lập luận. Cây splay cho thấy chọn đúng phép tái cấu trúc quan trọng hơn việc đưa nút lên gốc.

## Tài liệu tham khảo

- [allen1978] B. Allen, J. I. Munro. Self-organizing binary search trees. *Journal of the ACM* 25(4), 526–535, 1978. <https://doi.org/10.1145/322092.322094>
- [chmel2026] P. Chmel, B. Haeupler, R. Hladík, M. Koucký, A. Roeyskoe, V. Rozhoň, O. Sladký, R. E. Tarjan. Splay trees are almost dynamically optimal. Bản thảo, arXiv:2607.18498v1, 2026. <https://arxiv.org/abs/2607.18498>
- [clrs2022] T. H. Cormen, C. E. Leiserson, R. L. Rivest, C. Stein. *Introduction to Algorithms*, 4th ed. MIT Press, 2022. ISBN 9780262046305.
- [cppreference] cppreference.com. `std::vector<T,Allocator>::push_back`, mục Complexity. <https://www.cppreference.com/cpp/container/vector/push_back>
- [demaine2007] E. D. Demaine, D. Harmon, J. Iacono, M. Pătrașcu. Dynamic optimality — almost. *SIAM Journal on Computing* 37(1), 240–251, 2007. <https://doi.org/10.1137/S0097539705447347>
- [fredman1987] M. L. Fredman, R. E. Tarjan. Fibonacci heaps and their uses in improved network optimization algorithms. *Journal of the ACM* 34(3), 596–615, 1987. <https://doi.org/10.1145/28869.28874>
- [okasaki1998] C. Okasaki. *Purely Functional Data Structures*. Cambridge University Press, 1998. ISBN 9780521663502.
- [sleator1985] D. D. Sleator, R. E. Tarjan. Self-adjusting binary search trees. *Journal of the ACM* 32(3), 652–686, 1985. <https://doi.org/10.1145/3828.3835>
- [tarjan1975] R. E. Tarjan. Efficiency of a good but not linear set union algorithm. *Journal of the ACM* 22(2), 215–225, 1975. <https://doi.org/10.1145/321879.321884>
- [tarjan1985] R. E. Tarjan. Amortized computational complexity. *SIAM Journal on Algebraic Discrete Methods* 6(2), 306–318, 1985. <https://doi.org/10.1137/0606031>
- [tarjan1985seq] R. E. Tarjan. Sequential access in splay trees takes linear time. *Combinatorica* 5(4), 367–378, 1985. <https://doi.org/10.1007/BF02579253>
