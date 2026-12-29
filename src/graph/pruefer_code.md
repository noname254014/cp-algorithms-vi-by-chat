---
tags:
  - Translated
e_maxx_link: prufer_code_cayley_formula
---

# Mã Prüfer { #prufer-code }

Trong bài viết này, ta sẽ xem xét cái gọi là **mã Prüfer** (hay dãy Prüfer), một cách mã hóa một cây có nhãn thành một dãy số một cách duy nhất.

Với sự trợ giúp của mã Prüfer, ta sẽ chứng minh **công thức Cayley** (công thức xác định số cây khung trong một đồ thị đầy đủ).
Đồng thời ta trình bày lời giải cho bài toán đếm số cách thêm cạnh vào một đồ thị để làm nó liên thông.

**Lưu ý**, ta sẽ không xét các cây chỉ gồm một đỉnh — đây là trường hợp đặc biệt mà nhiều phát biểu xung đột.

## Mã Prüfer { #prufer-code_1 }

Mã Prüfer là một cách mã hóa một cây có nhãn với $n$ đỉnh bằng một dãy $n - 2$ số nguyên trong khoảng $[0; n-1]$.
Phép mã hóa này cũng đóng vai trò là một **song ánh** giữa tất cả các cây khung của một đồ thị đầy đủ và các dãy số.

Mặc dù việc dùng mã Prüfer để lưu trữ và thao tác trên cây là không thực tế do cách biểu diễn của nó, các mã Prüfer vẫn được dùng thường xuyên: chủ yếu trong việc giải các bài toán tổ hợp.

Người phát minh — Heinz Prüfer — đề xuất mã này năm 1918 như một chứng minh cho công thức Cayley.

### Xây dựng mã Prüfer cho một cây cho trước { #building-the-prufer-code-for-a-given-tree }

Mã Prüfer được xây dựng như sau.
Ta sẽ lặp lại thủ tục sau $n - 2$ lần:
ta chọn lá của cây có số nhỏ nhất, xóa nó khỏi cây, và ghi lại số của đỉnh đã kết nối với nó.
Sau $n - 2$ lần lặp sẽ chỉ còn $2$ đỉnh, và thuật toán kết thúc.

Vậy mã Prüfer của một cây cho trước là một dãy $n - 2$ số, trong đó mỗi số là số của đỉnh được kết nối, tức là số này nằm trong khoảng $[0, n-1]$.

Thuật toán tính mã Prüfer có thể được cài đặt dễ dàng với độ phức tạp $O(n \log n)$, đơn giản bằng cách dùng một cấu trúc dữ liệu để trích xuất phần tử nhỏ nhất (ví dụ `set` hoặc `priority_queue` trong C++), cấu trúc này chứa danh sách tất cả các lá hiện tại.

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

Tuy nhiên, việc xây dựng cũng có thể được cài đặt trong thời gian tuyến tính.
Cách tiếp cận như vậy được mô tả trong phần tiếp theo.

### Xây dựng mã Prüfer cho một cây cho trước trong thời gian tuyến tính { #building-the-prufer-code-for-a-given-tree-in-linear-time }

Bản chất của thuật toán là dùng một **con trỏ di động** (moving pointer), con trỏ này sẽ luôn trỏ đến đỉnh lá hiện tại mà ta muốn xóa.

Thoạt nhìn điều này có vẻ bất khả thi, vì trong quá trình xây dựng mã Prüfer, số của lá có thể tăng và giảm.
Tuy nhiên, khi nhìn kỹ hơn, điều này thực ra không đúng.
Số lá sẽ không tăng. Hoặc số giảm đi một (ta xóa một đỉnh lá và không có thêm lá mới), hoặc nó giữ nguyên (ta xóa một đỉnh lá và có thêm một lá khác).
Trong trường hợp thứ nhất, không còn cách nào khác ngoài tìm đỉnh lá nhỏ nhất tiếp theo.
Trong trường hợp thứ hai, tuy nhiên, ta có thể quyết định trong thời gian $O(1)$ liệu ta có thể tiếp tục dùng đỉnh vừa trở thành lá mới, hay ta phải tìm đỉnh lá nhỏ nhất tiếp theo.
Và khá thường xuyên ta có thể tiếp tục với đỉnh lá mới.

Để làm điều này, ta sẽ dùng một biến $\text{ptr}$, biến này sẽ chỉ ra rằng trong tập các đỉnh từ $0$ đến $\text{ptr}$ có tối đa một đỉnh lá, cụ thể là đỉnh hiện tại.
Tất cả các đỉnh khác trong khoảng đó hoặc đã bị xóa khỏi cây, hoặc vẫn có nhiều hơn một đỉnh kề.
Đồng thời ta nói rằng, ta chưa xóa bất kỳ đỉnh lá nào lớn hơn $\text{ptr}$ nào.

Biến này đã rất hữu ích ngay trong trường hợp thứ nhất.
Sau khi xóa nút lá hiện tại, ta biết rằng không thể có nút lá nào giữa $0$ và $\text{ptr}$, do đó ta có thể bắt đầu tìm nút tiếp theo trực tiếp tại $\text{ptr} + 1$, và không phải bắt đầu tìm lại từ đỉnh $0$.
Và trong trường hợp thứ hai, ta có thể phân biệt thêm hai trường hợp:
Hoặc đỉnh lá mới có được nhỏ hơn $\text{ptr}$, khi đó đây phải là đỉnh lá tiếp theo, vì ta biết rằng không có đỉnh nào khác nhỏ hơn $\text{ptr}$.
Hoặc đỉnh lá mới có được lớn hơn.
Nhưng khi đó ta cũng biết rằng nó phải lớn hơn $\text{ptr}$, và có thể bắt đầu tìm lại tại $\text{ptr} + 1$.

Mặc dù ta có thể phải thực hiện nhiều lần tìm kiếm tuyến tính cho đỉnh lá tiếp theo, con trỏ $\text{ptr}$ chỉ tăng và do đó tổng độ phức tạp thời gian là $O(n)$.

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

Trong mã, trước tiên ta tìm cho mỗi đỉnh tổ tiên `parent[i]` của nó, tức là tổ tiên mà đỉnh này sẽ có một khi ta xóa nó khỏi cây.
Ta có thể tìm tổ tiên này bằng cách đặt gốc cây tại đỉnh $n-1$.
Điều này khả thi vì đỉnh $n-1$ sẽ không bao giờ bị xóa khỏi cây.
Ta cũng tính bậc cho mỗi đỉnh.
`ptr` là con trỏ chỉ ra kích thước tối thiểu của các đỉnh lá còn lại (ngoại trừ đỉnh hiện tại `leaf`).
Ta sẽ hoặc gán đỉnh lá hiện tại bằng `next`, nếu đỉnh này cũng là một đỉnh lá và nó nhỏ hơn `ptr`, hoặc ta bắt đầu một tìm kiếm tuyến tính cho đỉnh lá nhỏ nhất bằng cách tăng con trỏ.

Có thể dễ dàng thấy rằng mã này có độ phức tạp $O(n)$.

### Một số tính chất của mã Prüfer { #some-properties-of-the-prufer-code }

- Sau khi xây dựng mã Prüfer, hai đỉnh sẽ còn lại.
  Một trong số chúng là đỉnh cao nhất $n-1$, nhưng không thể nói thêm gì về đỉnh kia.
- Mỗi đỉnh xuất hiện trong mã Prüfer đúng một số lần cố định — bằng bậc của nó trừ một.
  Điều này có thể dễ dàng kiểm tra, vì bậc sẽ nhỏ hơn mỗi lần ta ghi nhãn của nó vào mã, và ta xóa nó một khi bậc bằng $1$.
  Với hai đỉnh còn lại, sự thật này cũng đúng.

### Khôi phục cây bằng mã Prüfer { #restoring-the-tree-using-the-prufer-code }

Để khôi phục cây, chỉ cần tập trung vào tính chất đã thảo luận trong phần trước.
Ta đã biết bậc của tất cả các đỉnh trong cây mong muốn.
Do đó ta có thể tìm tất cả các đỉnh lá, và cả lá đầu tiên đã bị xóa trong bước đầu tiên (nó phải là lá nhỏ nhất).
Đỉnh lá này đã kết nối với đỉnh tương ứng với số trong ô đầu tiên của mã Prüfer.

Vậy ta đã tìm được cạnh đầu tiên bị xóa khi mã Prüfer được sinh ra.
Ta có thể thêm cạnh này vào đáp án và giảm bậc ở cả hai đầu của cạnh.

Ta sẽ lặp lại phép toán này cho đến khi đã dùng hết tất cả các số của mã Prüfer:
ta tìm đỉnh có bậc bằng $1$ nhỏ nhất, kết nối nó với đỉnh tiếp theo từ mã Prüfer, và giảm bậc.

Cuối cùng ta chỉ còn hai đỉnh có bậc bằng $1$.
Đây là các đỉnh không bị quá trình mã Prüfer xóa.
Ta kết nối chúng để thu được cạnh cuối cùng của cây.
Một trong số chúng sẽ luôn là đỉnh $n-1$.

Thuật toán này có thể được **cài đặt** dễ dàng trong $O(n \log n)$: ta dùng một cấu trúc dữ liệu hỗ trợ trích xuất phần tử nhỏ nhất (ví dụ `set<>` hoặc `priority_queue<>` trong C++) để lưu tất cả các đỉnh lá.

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

### Khôi phục cây bằng mã Prüfer trong thời gian tuyến tính { #restoring-the-tree-using-the-prufer-code-in-linear-time }

Để thu được cây trong thời gian tuyến tính, ta có thể áp dụng cùng kỹ thuật đã dùng để thu được mã Prüfer trong thời gian tuyến tính.

Ta không cần cấu trúc dữ liệu để trích xuất phần tử nhỏ nhất.
Thay vào đó, ta có thể nhận ra rằng, sau khi xử lý cạnh hiện tại, chỉ có một đỉnh trở thành lá.
Do đó ta có thể hoặc tiếp tục với đỉnh này, hoặc ta tìm một đỉnh nhỏ hơn bằng tìm kiếm tuyến tính với một con trỏ di động.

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

### Song ánh giữa cây và mã Prüfer { #bijection-between-trees-and-prufer-codes }

Với mỗi cây, tồn tại một mã Prüfer tương ứng với nó.
Và với mỗi mã Prüfer, ta có thể khôi phục cây ban đầu.

Từ đó suy ra rằng cũng mọi mã Prüfer (tức là một dãy $n-2$ số trong khoảng $[0; n - 1]$) tương ứng với một cây.

Do đó tất cả các cây và tất cả các mã Prüfer tạo thành một song ánh (một **tương ứng một-một**).

## Công thức Cayley { #cayleys-formula }

Công thức Cayley phát biểu rằng **số cây khung trong một đồ thị đầy đủ có nhãn** với $n$ đỉnh bằng:

$$n^{n-2}$$

Có nhiều chứng minh cho công thức này.
Sử dụng khái niệm mã Prüfer, phát biểu này không có gì ngạc nhiên.

Thực tế, bất kỳ mã Prüfer nào với $n-2$ số từ khoảng $[0; n-1]$ tương ứng với một cây nào đó với $n$ đỉnh.
Vậy ta có $n^{n-2}$ mã Prüfer khác nhau như vậy.
Vì mỗi cây như vậy là một cây khung của một đồ thị đầy đủ với $n$ đỉnh, số cây khung như vậy cũng là $n^{n-2}$.

## Số cách làm một đồ thị liên thông { #number-of-ways-to-make-a-graph-connected }

Khái niệm mã Prüfer còn mạnh hơn nữa.
Nó cho phép tạo ra nhiều công thức tổng quát hơn nhiều so với công thức Cayley.

Trong bài toán này, ta được cho một đồ thị với $n$ đỉnh và $m$ cạnh.
Đồ thị hiện có $k$ thành phần.
Ta muốn tính số cách thêm $k-1$ cạnh sao cho đồ thị trở nên liên thông (hiển nhiên $k-1$ là số tối thiểu cần thiết để làm đồ thị liên thông).

Hãy suy ra một công thức để giải bài toán này.

Ta dùng $s_1, \dots, s_k$ cho kích thước của các thành phần liên thông trong đồ thị.
Ta không thể thêm cạnh bên trong một thành phần liên thông.
Do đó hóa ra bài toán này rất giống với việc tìm số cây khung của một đồ thị đầy đủ với $k$ đỉnh.
Sự khác biệt duy nhất là mỗi đỉnh thực tế có kích thước $s_i$: mỗi cạnh kết nối đỉnh $i$, thực tế nhân đáp án với $s_i$.

Vậy để tính số cách có thể, điều quan trọng là đếm xem mỗi đỉnh trong $k$ đỉnh được dùng bao nhiêu lần trong cây kết nối.
Để thu được một công thức cho bài toán, cần cộng đáp án trên tất cả các bậc có thể.

Gọi $d_1, \dots, d_k$ là các bậc của các đỉnh trong cây sau khi kết nối các đỉnh.
Tổng các bậc bằng hai lần số cạnh:

$$\sum_{i=1}^k d_i = 2k - 2$$

Nếu đỉnh $i$ có bậc $d_i$, thì nó xuất hiện $d_i - 1$ lần trong mã Prüfer.
Mã Prüfer của một cây với $k$ đỉnh có độ dài $k-2$.
Vậy số cách chọn một mã với $k-2$ số trong đó số $i$ xuất hiện đúng $d_i - 1$ lần bằng **hệ số đa thức** (multinomial coefficient)

$$\binom{k-2}{d_1-1, d_2-1, \dots, d_k-1} = \frac{(k-2)!}{(d_1-1)! (d_2-1)! \cdots (d_k-1)!}.$$

Do thực tế mỗi cạnh kề với đỉnh $i$ nhân đáp án với $s_i$, ta thu được đáp án, giả sử các bậc của các đỉnh là $d_1, \dots, d_k$:

$$s_1^{d_1} \cdot s_2^{d_2} \cdots s_k^{d_k} \cdot \binom{k-2}{d_1-1, d_2-1, \dots, d_k-1}$$

Để có đáp án cuối cùng, ta cần cộng biểu thức này trên tất cả các cách chọn bậc có thể:

$$\sum_{\substack{d_i \ge 1 \\\\ \sum_{i=1}^k d_i = 2k -2}} s_1^{d_1} \cdot s_2^{d_2} \cdots s_k^{d_k} \cdot \binom{k-2}{d_1-1, d_2-1, \dots, d_k-1}$$

Hiện tại điều này trông như một đáp án thật kinh khủng, tuy nhiên ta có thể dùng **định lý đa thức** (multinomial theorem), phát biểu rằng:

$$(x_1 + \dots + x_m)^p = \sum_{\substack{c_i \ge 0 \\\\ \sum_{i=1}^m c_i = p}} x_1^{c_1} \cdot x_2^{c_2} \cdots x_m^{c_m} \cdot \binom{p}{c_1, c_2, \dots c_m}$$

Biểu thức này đã trông khá giống.
Để dùng nó, ta chỉ cần thay $e_i = d_i - 1$:

$$\sum_{\substack{e_i \ge 0 \\\\ \sum_{i=1}^k e_i = k - 2}} s_1^{e_1+1} \cdot s_2^{e_2+1} \cdots s_k^{e_k+1} \cdot \binom{k-2}{e_1, e_2, \dots, e_k}$$

Sau khi áp dụng định lý đa thức, ta thu được **đáp án của bài toán**:

$$s_1 \cdot s_2 \cdots s_k \cdot (s_1 + s_2 + \dots + s_k)^{k-2} = s_1 \cdot s_2 \cdots s_k \cdot n^{k-2}$$

Tình cờ, công thức này cũng đúng với $k = 1$.

## Bài tập { #practice-problems }

- [UVA #10843 - Anne's game](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&category=20&page=show_problem&problem=1784)
- [Timus #1069 - Prufer Code](http://acm.timus.ru/problem.aspx?space=1&num=1069)
- [Codeforces - Clues](http://codeforces.com/contest/156/problem/D)
- [Topcoder - TheCitiesAndRoadsDivTwo](https://community.topcoder.com/stat?c=problem_statement&pm=10774&rd=14146)
