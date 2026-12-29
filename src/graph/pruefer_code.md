---
tags:
  - Translated
e_maxx_link: prufer_code_cayley_formula
---

# Prüfer code { #prufer-code }

Trong bài viết này ta sẽ xem xét cái gọi là **Prüfer code** (hay dãy Prüfer), một cách mã hóa cây có nhãn thành một dãy số một cách duy nhất.

Nhờ Prüfer code, ta sẽ chứng minh **công thức Cayley** (cho biết số cây khung của đồ thị đầy đủ).
Đồng thời ta cũng trình bày lời giải cho bài toán đếm số cách thêm cạnh vào một đồ thị để làm nó liên thông.

**Lưu ý:** ta sẽ không xét các cây chỉ gồm một đỉnh — đây là trường hợp đặc biệt khiến nhiều khẳng định bị xung đột.

## Prüfer code { #prufer-code_1 }

Prüfer code là cách mã hóa một cây có nhãn gồm $n$ đỉnh bằng một dãy gồm $n - 2$ số nguyên trong khoảng $[0; n-1]$.
Phép mã hóa này cũng là một **song ánh** giữa mọi cây khung của đồ thị đầy đủ và các dãy số.

Tuy việc dùng Prüfer code để lưu trữ và thao tác trên cây là không thực tế do dạng biểu diễn của nó, Prüfer code vẫn được dùng thường xuyên: chủ yếu trong các bài toán tổ hợp.

Người đề xuất — Heinz Prüfer — đưa ra mã này năm 1918 như một chứng minh cho công thức Cayley.

### Dựng Prüfer code cho một cây cho trước { #building-the-prufer-code-for-a-given-tree }

Prüfer code được dựng như sau.
Ta lặp lại thủ tục sau $n - 2$ lần:
chọn lá của cây có số nhỏ nhất, xóa nó khỏi cây, và ghi lại số của đỉnh đã nối với nó.
Sau $n - 2$ lần lặp chỉ còn lại $2$ đỉnh, và thuật toán kết thúc.

Như vậy, Prüfer code của một cây cho trước là một dãy $n - 2$ số, trong đó mỗi số là số của đỉnh kề, tức số đó nằm trong khoảng $[0, n-1]$.

Thuật toán tính Prüfer code có thể cài đặt dễ dàng với độ phức tạp $O(n \log n)$, chỉ cần dùng một cấu trúc dữ liệu để lấy phần tử nhỏ nhất (chẳng hạn `set` hoặc `priority_queue` trong C++), chứa danh sách tất cả các lá hiện tại.

```{.cpp file=pruefer_code_slow}
vector<vector<int>> adj;

vector<int> pruefer_code() {
    int n = adj.size();
    set<int> leafs;
    vector<int> degree(n);
    vector<bool> killed(n, false);
    for (int i = 0; i < n; i++) {
        degree[i] = adj[i].size();
        if (degree[i] == 1)
            leafs.insert(i);
    }

    vector<int> code(n - 2);
    for (int i = 0; i < n - 2; i++) {
        int leaf = *leafs.begin();
        leafs.erase(leafs.begin());
        killed[leaf] = true;

        int v;
        for (int u : adj[leaf]) {
            if (!killed[u])
                v = u;
        }

        code[i] = v;
        if (--degree[v] == 1)
            leafs.insert(v);
    }

    return code;
}
```

Tuy nhiên cách dựng này cũng có thể cài đặt trong thời gian tuyến tính.
Cách tiếp cận đó được mô tả ở mục tiếp theo.

### Dựng Prüfer code cho một cây cho trước trong thời gian tuyến tính { #building-the-prufer-code-for-a-given-tree-in-linear-time }

Bản chất của thuật toán là dùng một **con trỏ di chuyển**, luôn trỏ tới đỉnh lá hiện tại mà ta muốn xóa.

Thoạt nhìn có vẻ không thể, vì trong quá trình dựng Prüfer code, số của lá có thể tăng rồi giảm.
Nhưng nhìn kỹ hơn thì thực ra không đúng.
Số lượng lá sẽ không tăng. Hoặc nó giảm đi một (ta xóa một đỉnh lá và không có lá mới), hoặc giữ nguyên (ta xóa một đỉnh lá và có một lá khác thay thế).
Trong trường hợp thứ nhất, không còn cách nào khác ngoài tìm đỉnh lá nhỏ nhất tiếp theo.
Trong trường hợp thứ hai, ta có thể quyết định trong $O(1)$ xem có thể tiếp tục dùng đỉnh vừa trở thành lá mới hay phải tìm đỉnh lá nhỏ nhất tiếp theo.
Và khá nhiều lần ta có thể tiếp tục với đỉnh lá mới.

Để làm việc này, ta dùng một biến $\text{ptr}$, cho biết trong tập các đỉnh từ $0$ đến $\text{ptr}$ có tối đa một đỉnh lá, chính là đỉnh hiện tại.
Mọi đỉnh khác trong khoảng đó hoặc đã bị xóa khỏi cây, hoặc vẫn còn nhiều hơn một đỉnh kề.
Đồng thời ta nói rằng, ta chưa xóa đỉnh lá nào lớn hơn $\text{ptr}$.

Biến này đã rất hữu ích trong trường hợp thứ nhất.
Sau khi xóa đỉnh lá hiện tại, ta biết rằng không thể có đỉnh lá nào trong khoảng từ $0$ đến $\text{ptr}$, nên ta có thể bắt đầu tìm đỉnh tiếp theo ngay tại $\text{ptr} + 1$, không cần quay lại tìm từ đỉnh $0$.
Còn trong trường hợp thứ hai, ta lại phân biệt thêm hai trường hợp:
Hoặc đỉnh lá mới có được nhỏ hơn $\text{ptr}$, khi đó nó chính là đỉnh lá tiếp theo, vì ta biết không còn đỉnh nào nhỏ hơn $\text{ptr}$ khác.
Hoặc đỉnh lá mới có được lớn hơn.
Nhưng khi đó ta cũng biết nó phải lớn hơn $\text{ptr}$, và có thể bắt đầu tìm lại từ $\text{ptr} + 1$.

Tuy ta có thể phải thực hiện nhiều lần tìm kiếm tuyến tính cho đỉnh lá tiếp theo, con trỏ $\text{ptr}$ chỉ tăng và do đó độ phức tạp tổng thể là $O(n)$.

```{.cpp file=pruefer_code_fast}
vector<vector<int>> adj;
vector<int> parent;

void dfs(int v) {
    for (int u : adj[v]) {
        if (u != parent[v]) {
            parent[u] = v;
            dfs(u);
        }
    }
}

vector<int> pruefer_code() {
    int n = adj.size();
    parent.resize(n);
    parent[n-1] = -1;
    dfs(n-1);

    int ptr = -1;
    vector<int> degree(n);
    for (int i = 0; i < n; i++) {
        degree[i] = adj[i].size();
        if (degree[i] == 1 && ptr == -1)
            ptr = i;
    }

    vector<int> code(n - 2);
    int leaf = ptr;
    for (int i = 0; i < n - 2; i++) {
        int next = parent[leaf];
        code[i] = next;
        if (--degree[next] == 1 && next < ptr) {
            leaf = next;
        } else {
            ptr++;
            while (degree[ptr] != 1)
                ptr++;
            leaf = ptr;
        }
    }

    return code;
}
```

Trong code, trước tiên ta tìm cho mỗi đỉnh tổ tiên `parent[i]` của nó, tức tổ tiên mà đỉnh đó sẽ có sau khi ta xóa nó khỏi cây.
Ta có thể tìm tổ tiên này bằng cách lấy gốc cây tại đỉnh $n-1$.
Điều này khả thi vì đỉnh $n-1$ sẽ không bao giờ bị xóa khỏi cây.
Ta cũng tính bậc của từng đỉnh.
`ptr` là con trỏ chỉ ra kích thước nhỏ nhất còn lại của các đỉnh lá (ngoại trừ đỉnh hiện tại `leaf`).
Ta sẽ gán cho đỉnh lá hiện tại giá trị `next`, nếu đỉnh đó cũng là lá và nhỏ hơn `ptr`, hoặc bắt đầu tìm kiếm tuyến tính đỉnh lá nhỏ nhất bằng cách tăng con trỏ.

Dễ thấy code này có độ phức tạp $O(n)$.

### Một số tính chất của Prüfer code { #some-properties-of-the-prufer-code }

- Sau khi dựng Prüfer code sẽ còn lại hai đỉnh.
  Một trong số đó là đỉnh lớn nhất $n-1$, nhưng không thể nói gì thêm về đỉnh còn lại.
- Mỗi đỉnh xuất hiện trong Prüfer code đúng một số lần cố định — bằng bậc của nó trừ đi một.
  Điều này dễ kiểm tra, vì bậc sẽ giảm đi mỗi lần ta ghi nhãn của nó vào code, và ta xóa nó khi bậc bằng $1$.
  Với hai đỉnh còn lại, khẳng định này cũng đúng.

### Khôi phục cây từ Prüfer code { #restoring-the-tree-using-the-prufer-code }

Để khôi phục cây, ta chỉ cần tập trung vào tính chất đã bàn ở mục trước.
Ta đã biết bậc của mọi đỉnh trong cây mong muốn.
Do đó ta có thể tìm tất cả các đỉnh lá, và cả đỉnh lá đầu tiên bị xóa ở bước đầu (nó phải là lá nhỏ nhất).
Đỉnh lá này đã nối với đỉnh tương ứng với số ở ô đầu tiên của Prüfer code.

Như vậy ta đã tìm được cạnh đầu tiên bị xóa khi Prüfer code được tạo ra.
Ta có thể thêm cạnh này vào đáp án và giảm bậc ở cả hai đầu mút của cạnh.

Ta lặp lại thao tác này cho đến khi dùng hết mọi số của Prüfer code:
tìm đỉnh nhỏ nhất có bậc bằng $1$, nối nó với đỉnh tiếp theo trong Prüfer code, và giảm bậc.

Cuối cùng chỉ còn hai đỉnh có bậc bằng $1$.
Đây là các đỉnh không bị quá trình Prüfer code xóa.
Ta nối chúng để có cạnh cuối cùng của cây.
Một trong hai sẽ luôn là đỉnh $n-1$.

Thuật toán này có thể **cài đặt** dễ dàng trong $O(n \log n)$: ta dùng cấu trúc dữ liệu hỗ trợ lấy phần tử nhỏ nhất (chẳng hạn `set<>` hoặc `priority_queue<>` trong C++) để lưu tất cả các đỉnh lá.

Cài đặt sau trả về danh sách các cạnh tương ứng với cây.

```{.cpp file=pruefer_decode_slow}
vector<pair<int, int>> pruefer_decode(vector<int> const& code) {
    int n = code.size() + 2;
    vector<int> degree(n, 1);
    for (int i : code)
        degree[i]++;

    set<int> leaves;
    for (int i = 0; i < n; i++) {
        if (degree[i] == 1)
            leaves.insert(i);
    }

    vector<pair<int, int>> edges;
    for (int v : code) {
        int leaf = *leaves.begin();
        leaves.erase(leaves.begin());

        edges.emplace_back(leaf, v);
        if (--degree[v] == 1)
            leaves.insert(v);
    }
    edges.emplace_back(*leaves.begin(), n-1);
    return edges;
}
```

### Khôi phục cây từ Prüfer code trong thời gian tuyến tính { #restoring-the-tree-using-the-prufer-code-in-linear-time }

Để có được cây trong thời gian tuyến tính, ta có thể áp dụng cùng kỹ thuật đã dùng để có Prüfer code trong thời gian tuyến tính.

Ta không cần cấu trúc dữ liệu để lấy phần tử nhỏ nhất.
Thay vào đó ta nhận ra rằng, sau khi xử lý cạnh hiện tại, chỉ có một đỉnh trở thành lá.
Do đó ta có thể tiếp tục với đỉnh đó, hoặc tìm một đỉnh nhỏ hơn bằng tìm kiếm tuyến tính với con trỏ di chuyển.

```{.cpp file=pruefer_decode_fast}
vector<pair<int, int>> pruefer_decode(vector<int> const& code) {
    int n = code.size() + 2;
    vector<int> degree(n, 1);
    for (int i : code)
        degree[i]++;

    int ptr = 0;
    while (degree[ptr] != 1)
        ptr++;
    int leaf = ptr;

    vector<pair<int, int>> edges;
    for (int v : code) {
        edges.emplace_back(leaf, v);
        if (--degree[v] == 1 && v < ptr) {
            leaf = v;
        } else {
            ptr++;
            while (degree[ptr] != 1)
                ptr++;
            leaf = ptr;
        }
    }
    edges.emplace_back(leaf, n-1);
    return edges;
}
```

### Song ánh giữa cây và Prüfer code { #bijection-between-trees-and-prufer-codes }

Với mỗi cây tồn tại một Prüfer code tương ứng.
Và với mỗi Prüfer code ta có thể khôi phục cây ban đầu.

Suy ra rằng mọi Prüfer code (tức một dãy $n-2$ số trong khoảng $[0; n - 1]$) cũng tương ứng với một cây.

Do đó tất cả các cây và tất cả các Prüfer code tạo thành một song ánh (tương ứng **một-một**).

## Công thức Cayley { #cayleys-formula }

Công thức Cayley khẳng định rằng **số cây khung của đồ thị đầy đủ có nhãn** với $n$ đỉnh bằng:

$$n^{n-2}$$

Có nhiều chứng minh cho công thức này.
Nhờ khái niệm Prüfer code, khẳng định này trở nên không có gì bất ngờ.

Thật vậy, bất kỳ Prüfer code nào gồm $n-2$ số trong khoảng $[0; n-1]$ đều tương ứng với một cây nào đó có $n$ đỉnh.
Vậy ta có $n^{n-2}$ Prüfer code khác nhau như vậy.
Vì mỗi cây như vậy là một cây khung của đồ thị đầy đủ $n$ đỉnh, số cây khung như vậy cũng là $n^{n-2}$.

## Số cách làm cho đồ thị liên thông { #number-of-ways-to-make-a-graph-connected }

Khái niệm Prüfer code còn mạnh hơn nữa.
Nó cho phép tạo ra nhiều công thức tổng quát hơn hẳn công thức Cayley.

Trong bài toán này, ta được cho một đồ thị có $n$ đỉnh và $m$ cạnh.
Đồ thị hiện có $k$ thành phần liên thông.
Ta muốn tính số cách thêm $k-1$ cạnh để đồ thị trở nên liên thông (hiển nhiên $k-1$ là số tối thiểu cần thiết để đồ thị liên thông).

Hãy lập công thức cho bài toán này.

Ta dùng $s_1, \dots, s_k$ cho kích thước của các thành phần liên thông trong đồ thị.
Ta không thể thêm cạnh bên trong một thành phần liên thông.
Do đó hóa ra bài toán này rất giống với bài toán tìm số cây khung của đồ thị đầy đủ có $k$ đỉnh.
Khác biệt duy nhất là mỗi đỉnh thực chất có kích thước $s_i$: mỗi cạnh nối với đỉnh $i$ thực tế nhân đáp án với $s_i$.

Vậy để tính số cách có thể, điều quan trọng là đếm xem mỗi đỉnh trong $k$ đỉnh được dùng bao nhiêu lần trong cây nối.
Để có công thức cho bài toán, ta cần tổng đáp án trên mọi cách chọn bậc có thể.

Gọi $d_1, \dots, d_k$ là bậc của các đỉnh trong cây sau khi nối các đỉnh.
Tổng các bậc bằng hai lần số cạnh:

$$\sum_{i=1}^k d_i = 2k - 2$$

Nếu đỉnh $i$ có bậc $d_i$, thì nó xuất hiện $d_i - 1$ lần trong Prüfer code.
Prüfer code của cây có $k$ đỉnh có độ dài $k-2$.
Vậy số cách chọn một code gồm $k-2$ số mà số $i$ xuất hiện đúng $d_i - 1$ lần bằng **hệ số đa thức**

$$\binom{k-2}{d_1-1, d_2-1, \dots, d_k-1} = \frac{(k-2)!}{(d_1-1)! (d_2-1)! \cdots (d_k-1)!}.$$

Vì mỗi cạnh kề với đỉnh $i$ nhân đáp án với $s_i$, ta nhận được đáp án, giả sử các đỉnh có bậc $d_1, \dots, d_k$:

$$s_1^{d_1} \cdot s_2^{d_2} \cdots s_k^{d_k} \cdot \binom{k-2}{d_1-1, d_2-1, \dots, d_k-1}$$

Để có đáp án cuối cùng, ta cần tổng biểu thức này trên mọi cách chọn bậc có thể:

$$\sum_{\substack{d_i \ge 1 \\\\ \sum_{i=1}^k d_i = 2k -2}} s_1^{d_1} \cdot s_2^{d_2} \cdots s_k^{d_k} \cdot \binom{k-2}{d_1-1, d_2-1, \dots, d_k-1}$$

Hiện tại đáp án này trông khá kinh khủng, tuy nhiên ta có thể dùng **định lý đa thức**, phát biểu rằng:

$$(x_1 + \dots + x_m)^p = \sum_{\substack{c_i \ge 0 \\\\ \sum_{i=1}^m c_i = p}} x_1^{c_1} \cdot x_2^{c_2} \cdots x_m^{c_m} \cdot \binom{p}{c_1, c_2, \dots c_m}$$

Biểu thức này trông đã khá giống.
Để dùng nó, ta chỉ cần thay $e_i = d_i - 1$:

$$\sum_{\substack{e_i \ge 0 \\\\ \sum_{i=1}^k e_i = k - 2}} s_1^{e_1+1} \cdot s_2^{e_2+1} \cdots s_k^{e_k+1} \cdot \binom{k-2}{e_1, e_2, \dots, e_k}$$

Sau khi áp dụng định lý đa thức, ta có được **đáp án của bài toán**:

$$s_1 \cdot s_2 \cdots s_k \cdot (s_1 + s_2 + \dots + s_k)^{k-2} = s_1 \cdot s_2 \cdots s_k \cdot n^{k-2}$$

Tình cờ công thức này cũng đúng với $k = 1$.

## Bài tập luyện tập { #practice-problems }

- [UVA #10843 - Anne's game](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&category=20&page=show_problem&problem=1784)
- [Timus #1069 - Prufer Code](http://acm.timus.ru/problem.aspx?space=1&num=1069)
- [Codeforces - Clues](http://codeforces.com/contest/156/problem/D)
- [Topcoder - TheCitiesAndRoadsDivTwo](https://community.topcoder.com/stat?c=problem_statement&pm=10774&rd=14146)
