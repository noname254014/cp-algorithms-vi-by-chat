---
tags:
  - Translated
e_maxx_link: lca_simpler
---

# Tổ tiên chung thấp nhất - Binary Lifting { #lowest-common-ancestor-binary-lifting }

Cho $G$ là một cây.
Với mỗi truy vấn có dạng `(u, v)` ta muốn tìm tổ tiên chung thấp nhất của các nút `u` và `v`, tức là tìm một nút `w` nằm trên đường từ `u` đến nút gốc, nằm trên đường từ `v` đến nút gốc, và nếu có nhiều nút thì chọn nút xa gốc nhất.
Nói cách khác, nút mong muốn `w` là tổ tiên thấp nhất của `u` và `v`.
Cụ thể nếu `u` là tổ tiên của `v`, thì `u` là tổ tiên chung thấp nhất của chúng.

Thuật toán mô tả trong bài này cần $O(N \log N)$ để tiền xử lý cây, và sau đó $O(\log N)$ cho mỗi truy vấn LCA.

## Thuật toán { #algorithm }

Với mỗi nút, ta sẽ tính trước tổ tiên ngay trên nó, tổ tiên cách nó hai bậc, tổ tiên cách nó bốn bậc, v.v.
Ta lưu chúng trong mảng `up`, tức là `up[i][j]` là tổ tiên thứ `2^j` phía trên nút `i` với `i=1...N`, `j=0...ceil(log(N))`.
Thông tin này cho phép ta nhảy từ bất kỳ nút nào đến bất kỳ tổ tiên nào phía trên nó trong thời gian $O(\log N)$.
Ta có thể tính mảng này bằng cách duyệt cây bằng [DFS](depth-first-search.md).

Với mỗi nút ta cũng sẽ ghi nhớ thời điểm thăm nút lần đầu (tức thời điểm DFS phát hiện nút), và thời điểm rời nó (tức sau khi ta đã thăm tất cả các con và thoát hàm DFS).
Ta có thể dùng thông tin này để xác định trong thời gian hằng số xem một nút có phải là tổ tiên của nút khác hay không.

Giả sử bây giờ ta nhận được truy vấn `(u, v)`.
Ta có thể kiểm tra ngay xem một nút có phải tổ tiên của nút kia không.
Trong trường hợp này, nút đó chính là LCA.
Nếu `u` không phải tổ tiên của `v`, và `v` không phải tổ tiên của `u`, ta leo lên các tổ tiên của `u` cho đến khi tìm được nút cao nhất (tức gần gốc nhất) không phải tổ tiên của `v` (tức một nút `x` sao cho `x` không phải tổ tiên của `v`, nhưng `up[x][0]` thì có).
Ta có thể tìm nút `x` này trong thời gian $O(\log N)$ bằng mảng `up`.

Ta sẽ mô tả quá trình này chi tiết hơn.
Gọi `L = ceil(log(N))`.
Trước tiên giả sử `i = L`.
Nếu `up[u][i]` không phải tổ tiên của `v`, thì ta gán `u = up[u][i]` và giảm `i`.
Nếu `up[u][i]` là tổ tiên, ta chỉ giảm `i`.
Rõ ràng sau khi làm điều này cho mọi `i` không âm, nút `u` sẽ là nút mong muốn — tức là `u` vẫn không phải tổ tiên của `v`, nhưng `up[u][0]` thì có.

Bây giờ, rõ ràng, đáp án LCA sẽ là `up[u][0]` — tức là nút nhỏ nhất trong số các tổ tiên của nút `u`, mà cũng là tổ tiên của `v`.

Như vậy trả lời một truy vấn LCA sẽ duyệt `i` từ `ceil(log(N))` đến `0` và kiểm tra ở mỗi lần lặp xem một nút có phải tổ tiên của nút kia không.
Do đó mỗi truy vấn có thể được trả lời trong $O(\log N)$.

## Cài đặt { #implementation }

```cpp
int n, l;
vector<vector<int>> adj;

int timer;
vector<int> tin, tout;
vector<vector<int>> up;

void dfs(int v, int p)
{
    tin[v] = ++timer;
    up[v][0] = p;
    for (int i = 1; i <= l; ++i)
        up[v][i] = up[up[v][i-1]][i-1];

    for (int u : adj[v]) {
        if (u != p)
            dfs(u, v);
    }

    tout[v] = ++timer;
}

bool is_ancestor(int u, int v)
{
    return tin[u] <= tin[v] && tout[u] >= tout[v];
}

int lca(int u, int v)
{
    if (is_ancestor(u, v))
        return u;
    if (is_ancestor(v, u))
        return v;
    for (int i = l; i >= 0; --i) {
        if (!is_ancestor(up[u][i], v))
            u = up[u][i];
    }
    return up[u][0];
}

void preprocess(int root) {
    tin.resize(n);
    tout.resize(n);
    timer = 0;
    l = ceil(log2(n));
    up.assign(n, vector<int>(l + 1));
    dfs(root, root);
}
```

## Binary Lifting trên cây động { #binary-lifting-on-a-dynamic-tree }
Đây là một phương pháp khác để làm LCA, cũng chấp nhận thêm một nút lá vào nút `v`.

Phương pháp trước gặp khó khăn với các cập nhật này, vì thêm một nút lá có thể sửa đổi thời điểm vào và ra của toàn bộ đồ thị.

Ta tạo mảng `depth[u]`, chứa khoảng cách của nút `u` từ gốc. Điều này có thể làm bằng duyệt DFS của cây. Tương tự cách tiếp cận trước, ta tính trước mảng `up[u][j]`.

Ta xử lý truy vấn LCA như sau: Cho `(u, v)` là cặp mà ta muốn tìm đáp án. Từ giờ cho `depth[u] ≥ depth[v]` (nếu `depth[v] > depth[u]`, ta chỉ cần hoán đổi `u` và `v`). Bây giờ hãy cố làm cho `depth[u] = depth[v]`, bằng cách đưa `u` lên tổ tiên.
Tổ tiên của `u` thỏa mãn yêu cầu này chính xác là nút cao hơn `depth[u]-depth[v]` bậc. Vậy dùng bảng `up[u][j]` và biểu diễn nhị phân của `depth[u]-depth[v]`, ta đổi giá trị `u` thành tổ tiên chỉ định đó.

Bây giờ ta có một bài toán khác: Tìm LCA của hai đỉnh `(u, v)` có cùng độ sâu. Trước tiên, hãy kiểm tra trường hợp tầm thường nếu `u = v`, khi đó LCA của hai giá trị là `u`. Nếu không, ta tìm đỉnh cao nhất không phải tổ tiên chung của `(u, v)`.

Giả sử `L=ceil(log(N))`, trong đó `N` là số đỉnh tối đa mà đồ thị sẽ có. Gọi `i = L`. Nếu `up[u][i]=up[v][i]`, ta chỉ giảm `i`. Nếu không phải trường hợp đó, ta gán `u = up[u][i]` và `v = up[v][i]`, rồi giảm `i`.
Sau tất cả các phép toán này, ta có hai đỉnh `u` và `v` không phải LCA của cặp ban đầu, nhưng `up[u][0]` và `up[v][0]` thì có. Ta lại sử dụng độ phức tạp tiền xử lý $O(N \log N)$ và độ phức tạp truy vấn $O( \log N)$.

Tại sao nó hoạt động tốt trong môi trường động này? Trong thuật toán ta chỉ cần biết mảng `up[u][j]` cho tất cả các đỉnh và khoảng cách của mỗi nút từ gốc, cả hai đều có thể lấy dễ dàng từ truy vấn thêm lá trong thời gian $O(\log n)$.

Đánh đổi là tốc độ truy vấn. Phương pháp trước trả lời một truy vấn trong một vòng lặp giảm dần duy nhất, vì phép thử tổ tiên của nó xử lý đồng thời hiệu số độ sâu và điểm rẽ. Cách này cần hai vòng lặp, và vòng thứ hai leo cả hai đỉnh, nên nó đọc `up` nhiều hơn khoảng ba lần: trên một cây có $10^6$ đỉnh, 64 lần đọc mỗi truy vấn so với 22.

### Cài đặt { #implementation_1 }

```cpp
int n, l;
vector<vector<int>> adj;

vector<int> depth;
vector<vector<int>> up;

void dfs(int v, int p, int dist)
{
    depth[v]=dist;
    up[v][0] = p;
    for (int i = 1; i <= l; ++i)
        up[v][i] = up[up[v][i-1]][i-1];

    for (int u : adj[v]) {
        if (u != p)
            dfs(u, v, dist+1);
    }
}

int lca(int u, int v)
{
    if (depth[u] < depth[v]) swap(u,v);
    for (int j = l; j >= 0; --j) {
        if (depth[up[u][j]] >= depth[v]) {
            u = up[u][j];
        }
    }

    if(u == v) return u;

    for (int i = l; i >= 0; --i) {
        if (up[u][i] != up[v][i]) {
            u = up[u][i];
            v = up[v][i];
        }
    }
    return up[u][0];
}

void add_leaf(int to)
{
    int v = adj.size();
    adj[to].push_back(v);
    adj.push_back({to});
    depth.push_back(depth[to]+1);
    up.push_back(vector<int>(l + 1));
    up[v][0] = to;
    for (int i = 1; i <= l; ++i)
        up[v][i] = up[up[v][i-1]][i-1];
}

//Set max_nodes to the maximum size of the graph
void preprocess(int root, int max_nodes)
{
    depth.resize(n);
    l = ceil(log2(max_nodes));
    up.assign(n, vector<int>(l + 1));
    dfs(root, root, 0);
}
```

## LCA với không gian và thời gian tiền xử lý $O(n)$ { #lca-with-on-space-and-preprocessing-time }

Phương pháp này cho phép ta tính LCA trong khi chỉ dùng $O(n)$ không gian. Cũng có thể mở rộng nó để hoạt động với cây động. Phương pháp này được Harel và Tarjan đề xuất lần đầu năm 1984.

Tạo mảng `depth[]` sẽ lưu độ sâu của mỗi nút trong cây.
Với mỗi nút ta chỉ định nghĩa nhảy **nhỏ** và **lớn**. Các nhảy nhỏ luôn trỏ tới tổ tiên ngay (trừ gốc, sẽ trỏ tới chính nó). Các nhảy lớn có định nghĩa phức tạp hơn. Ký hiệu `big[v]` là nút mà ta sẽ ở sau khi thực hiện một nhảy lớn từ nút `v`. Gọi `big[root] = root`.

Sau đó ta tạo một định nghĩa đệ quy. Viết $\ell(v) = \mathtt{depth}[v] - \mathtt{depth}[\mathtt{big}[v]]$ cho kích thước nhảy lớn từ $v$, và gọi $p$ là cha của $u$.

$$\mathtt{big}[u] = \begin{cases} \mathtt{big}[\mathtt{big}[p]] & \text{nếu } \ell(p) = \ell(\mathtt{big}[p]) \\
p & \text{ngược lại}\end{cases}$$

<figure style="margin:1.2em auto">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 26 700 134" width="700" height="134" style="max-width:100%;height:auto" font-family="Georgia,'Times New Roman',serif" role="img" aria-label="Two equal big jumps, one from p and one from big of p, combine into a single jump of size two ell plus one for u">
  <defs>
    <marker id="lcaA" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#9575cd"/></marker>
    <marker id="lcaB" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#ec407a"/></marker>
  </defs>
  <g stroke="currentColor" fill="currentColor">
    <line x1="60" y1="100" x2="660" y2="100" stroke-width="2" opacity=".4"/>
    <g stroke="none" opacity=".62"><circle cx="140" cy="100" r="4"/><circle cx="260" cy="100" r="4"/><circle cx="320" cy="100" r="4"/><circle cx="440" cy="100" r="4"/><circle cx="500" cy="100" r="4"/></g>
    <g stroke="none"><circle cx="200" cy="100" r="6.5"/><circle cx="380" cy="100" r="6.5"/><circle cx="560" cy="100" r="6.5"/><circle cx="620" cy="100" r="6.5"/></g>
    <g font-size="16" text-anchor="middle" stroke="none" font-family="ui-monospace,'DejaVu Sans Mono',monospace">
      <text x="200" y="152">big[big[p]]</text><text x="380" y="152">big[p]</text><text x="560" y="152">p</text><text x="620" y="152">u</text>
    </g>
  </g>
  <g fill="none" stroke-width="2.2">
    <path d="M556 110 Q470 162 388 110" stroke="#9575cd" marker-end="url(#lcaA)"/>
    <path d="M376 110 Q290 162 208 110" stroke="#9575cd" marker-end="url(#lcaA)"/>
    <path d="M618 90 Q410 22 206 90" stroke="#ec407a" marker-end="url(#lcaB)"/>
  </g>
  <g font-size="17" font-style="italic" text-anchor="middle">
    <text x="470" y="127" fill="#9575cd">&#8467;</text><text x="290" y="127" fill="#9575cd">&#8467;</text>
    <text x="410" y="46" fill="#ec407a">2&#8467; + 1</text>
  </g>
</svg>
<figcaption>Hai nhảy bằng nhau gộp lại, nên mọi nhảy bỏ qua ít hơn một bậc lũy thừa hai một.</figcaption>
</figure>

Ta phải đánh giá mảng này theo một thứ tự sao cho với mọi nút, ta đã tính giá trị cho tất cả tổ tiên của nó. Ta có thể dùng thứ tự tiền duyệt ở đây, vì nó thỏa mãn tính chất này.

Bây giờ sau tất cả tiền xử lý đó, trả lời truy vấn là dễ dàng. Trước tiên ta cân bằng các nút về cùng độ sâu rồi cố tìm nút thấp nhất không phải tổ tiên chung. Điều này rất giống những gì đã làm trong thuật toán Dynamic LCA, nhưng bây giờ ta chỉ kiểm tra xem có thể thực hiện nhảy lớn không, và nếu không thì ta làm nhảy nhỏ. Độ phức tạp thời gian là logarit, như Harel và Tarjan đã chứng minh trong bài báo của họ rằng ta sẽ dùng tối đa $6\lfloor{\log(d+1)}\rfloor-4$ nhảy. Độ phức tạp không gian là tuyến tính.

<figure style="margin:1.2em auto">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 12 700 200" width="700" height="200" style="max-width:100%;height:auto" font-family="Georgia,'Times New Roman',serif" role="img" aria-label="The big jump of every vertex on a path of 17 vertices; sizes 1, 3, 7 and 15 alternate above and below the path">
  <g stroke="currentColor" fill="currentColor">
    <line x1="46" y1="134" x2="654" y2="134" stroke-width="2" opacity=".4"/>
    <g stroke="none"><circle cx="46" cy="134" r="4.5"/><circle cx="84" cy="134" r="4.5"/><circle cx="122" cy="134" r="4.5"/><circle cx="160" cy="134" r="4.5"/><circle cx="198" cy="134" r="4.5"/><circle cx="236" cy="134" r="4.5"/><circle cx="274" cy="134" r="4.5"/><circle cx="312" cy="134" r="4.5"/><circle cx="350" cy="134" r="4.5"/><circle cx="388" cy="134" r="4.5"/><circle cx="426" cy="134" r="4.5"/><circle cx="464" cy="134" r="4.5"/><circle cx="502" cy="134" r="4.5"/><circle cx="540" cy="134" r="4.5"/><circle cx="578" cy="134" r="4.5"/><circle cx="616" cy="134" r="4.5"/><circle cx="654" cy="134" r="4.5"/></g>
  </g>
  <g fill="none" stroke="#9575cd" stroke-width="1.8">
    <path d="M46 141 A19 14 0 0 0 84 141"/>
    <path d="M84 141 A19 14 0 0 0 122 141"/>
    <path d="M46 127 A57 34 0 0 1 160 127"/>
    <path d="M160 141 A19 14 0 0 0 198 141"/>
    <path d="M198 141 A19 14 0 0 0 236 141"/>
    <path d="M160 127 A57 34 0 0 1 274 127"/>
    <path d="M46 141 A133 46 0 0 0 312 141"/>
    <path d="M312 141 A19 14 0 0 0 350 141"/>
    <path d="M350 141 A19 14 0 0 0 388 141"/>
    <path d="M312 127 A57 34 0 0 1 426 127"/>
    <path d="M426 141 A19 14 0 0 0 464 141"/>
    <path d="M464 141 A19 14 0 0 0 502 141"/>
    <path d="M426 127 A57 34 0 0 1 540 127"/>
    <path d="M312 141 A133 46 0 0 0 578 141"/>
    <path d="M46 127 A285 92 0 0 1 616 127"/>
    <path d="M616 141 A19 14 0 0 0 654 141"/>
  </g>
  <g fill="#9575cd" font-size="15" font-style="italic" text-anchor="middle"><text x="179" y="205">7</text><text x="483" y="85">3</text><text x="331" y="27">15</text><text x="635" y="173">1</text></g>
</svg>
<figcaption>Mọi nhảy lớn trên một đường. Các kích thước lồng nhau, nên vài nhảy tới gốc từ bất kỳ đâu.</figcaption>
</figure>

Thêm một lá rẻ hơn ở đây so với mục trước. Cả hai con trỏ của một đỉnh mới đều được xác định chỉ bởi cha của nó, và không đỉnh nào hiện có thay đổi, nên chèn mới tốn $O(1)$ và không có bảng nào cần mở rộng.

### Cài đặt { #implementation_2 }

```cpp
int n, l;
vector<vector<int>> adj;

vector<int> depth;
vector<int> small, big;

void dfs(int v, int p, int dist)
{
    depth[v] = dist;
    small[v] = p;
    
    if(depth[p] - depth[big[p]] == depth[big[p]] - depth[big[big[p]]]){
        big[v]= big[big[p]];
    }
    else{
        big[v]=p;
    }

    for (int u : adj[v]) {
        if (u != p)
            dfs(u, v, dist+1);
    }
}

int lca(int u, int v)
{
    if (depth[u] < depth[v]) swap(u,v);
    while(depth[u] != depth[v]) {
        if (depth[big[u]] >= depth[v]) {
            u = big[u];
        }
        else{
            u = small[u];
        }
    }

    while(u != v) {
        if (big[u] != big[v]) {
            u = big[u];
            v = big[v];
        }
        else{
            u = small[u];
            v = small[v];
        }
    }
    return u;
}

void add_leaf(int to)
{
    int v = adj.size();
    adj[to].push_back(v);
    adj.push_back({to});
    depth.push_back(depth[to] + 1);
    small.push_back(to);

    if(depth[to] - depth[big[to]] == depth[big[to]] - depth[big[big[to]]]){
        big.push_back(big[big[to]]);
    }
    else{
        big.push_back(to);
    }
}

void preprocess(int root)
{
    depth.resize(n);
    small.resize(n);
    big.resize(n);
    big[root] = root;
    dfs(root, root, 0);
}
```

## Bài tập { #practice-problems }

* [LeetCode -  Kth Ancestor of a Tree Node](https://leetcode.com/problems/kth-ancestor-of-a-tree-node)
* [Codechef - Longest Good Segment](https://www.codechef.com/problems/LGSEG)
* [HackerEarth - Optimal Connectivity](https://www.hackerearth.com/practice/algorithms/graphs/graph-representation/practice-problems/algorithm/optimal-connectivity-c6ae79ca/)
