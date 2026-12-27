---
tags:
  - Translated
e_maxx_link: heavy_light
---

# Phân rã nặng-nhẹ { #heavy-light-decomposition }

**Phân rã nặng-nhẹ** là một kỹ thuật khá tổng quát cho phép ta giải hiệu quả nhiều bài toán quy về **các truy vấn trên cây**.


## Mô tả { #description }

Giả sử có một cây $G$ gồm $n$ đỉnh, với một gốc tùy ý.

Bản chất của phép phân rã cây này là **chia cây thành nhiều đường đi** sao cho ta có thể đi từ bất kỳ đỉnh $v$ nào đến đỉnh gốc bằng cách đi qua tối đa $\log n$ đường đi. Ngoài ra, không đường đi nào trong số này được giao nhau.

Rõ ràng rằng nếu ta tìm được một phép phân rã như vậy cho bất kỳ cây nào, nó sẽ cho phép ta rút gọn một số truy vấn đơn lẻ có dạng *"tính toán một giá trị nào đó trên đường đi từ $a$ đến $b$"* thành nhiều truy vấn thuộc dạng *"tính toán một giá trị nào đó trên đoạn $[l, r]$ của đường đi thứ $k$"*.


### Thuật toán xây dựng { #construction-algorithm }

Ta tính cho mỗi đỉnh $v$ kích thước của cây con của nó $s(v)$, tức là số đỉnh trong cây con của đỉnh $v$ bao gồm cả chính nó.

Tiếp theo, xét tất cả các cạnh dẫn đến các con của một đỉnh $v$. Ta gọi một cạnh là **nặng** nếu nó dẫn đến một đỉnh $c$ sao cho:

$$
s(c) \ge \frac{s(v)}{2} \iff \text{cạnh }(v, c)\text{ là nặng}
$$

Tất cả các cạnh khác được gán nhãn **nhẹ**.

Hiển nhiên rằng tối đa một cạnh nặng có thể đi ra từ một đỉnh xuống dưới, vì nếu không đỉnh $v$ sẽ có ít nhất hai con có kích thước $\ge \frac{s(v)}{2}$, và do đó kích thước của cây con của $v$ sẽ quá lớn, $s(v) \ge 1 + 2 \frac{s(v)}{2} > s(v)$, điều này dẫn đến mâu thuẫn.

Bây giờ ta sẽ phân rã cây thành các đường đi rời nhau. Xét tất cả các đỉnh mà không có cạnh nặng nào đi xuống từ chúng. Ta sẽ đi lên từ mỗi đỉnh như vậy cho đến khi ta đạt đến gốc của cây hoặc đi qua một cạnh nhẹ. Kết quả, ta sẽ thu được nhiều đường đi được tạo thành từ không hoặc nhiều cạnh nặng cộng một cạnh nhẹ. Đường đi có một đầu tại gốc là ngoại lệ cho điều này và sẽ không có cạnh nhẹ. Gọi các đường này là **đường đi nặng** - đây là các đường đi mong muốn của phân rã nặng-nhẹ.


### Chứng minh tính đúng đắn { #proof-of-correctness }

Trước tiên, ta lưu ý rằng các đường đi nặng thu được bởi thuật toán sẽ là **rời nhau**. Thực tế, nếu hai đường đi như vậy có một cạnh chung, điều đó sẽ ngụ ý rằng có hai cạnh nặng đi ra từ một đỉnh, điều là không thể.

Thứ hai, ta sẽ chứng minh rằng đi xuống từ gốc của cây đến một đỉnh tùy ý, ta sẽ **thay đổi không quá $\log n$ đường đi nặng trên đường đi**. Di chuyển xuống một cạnh nhẹ làm kích thước của cây con hiện tại giảm xuống một nửa hoặc thấp hơn:

$$
s(c) < \frac{s(v)}{2} \iff \text{cạnh }(v, c)\text{ là nhẹ}
$$


Vậy, ta có thể đi qua tối đa $\log n$ cạnh nhẹ trước khi kích thước cây con giảm xuống một.

Vì ta chỉ có thể di chuyển từ một đường đi nặng sang đường đi nặng khác qua một cạnh nhẹ (mỗi đường đi nặng, ngoại trừ đường bắt đầu tại gốc, có một cạnh nhẹ), ta không thể chuyển sang đường đi nặng khác quá $\log n$ lần dọc theo đường đi từ gốc đến bất kỳ đỉnh nào, như yêu cầu.


Hình ảnh sau minh họa phép phân rã của một cây mẫu. Các cạnh nặng dày hơn các cạnh nhẹ. Các đường đi nặng được đánh dấu bằng ranh giới chấm chấm.

<div style="text-align: center;">
  <img src="hld.png" alt="Hình ảnh của HLD">
</div>


## Các bài toán mẫu { #sample-problems }

Khi giải các bài toán, đôi khi tiện lợi hơn khi xem xét phân rã nặng-nhẹ như một tập hợp các đường đi **rời nhau về đỉnh** (thay vì các đường đi rời nhau về cạnh). Để làm điều này, chỉ cần loại bỏ cạnh cuối cùng khỏi mỗi đường đi nặng nếu nó là một cạnh nhẹ, sau đó không tính chất nào bị vi phạm, nhưng bây giờ mỗi đỉnh thuộc đúng một đường đi nặng.

Dưới đây ta sẽ xem xét một số bài toán điển hình có thể được giải bằng phân rã nặng-nhẹ.

Riêng biệt, đáng chú ý là bài toán **tổng các số trên đường đi**, vì đây là ví dụ về một bài toán có thể được giải bằng các kỹ thuật đơn giản hơn.


### Giá trị tối đa trên đường đi giữa hai đỉnh { #maximum-value-on-the-path-between-two-vertices }

Cho một cây, mỗi đỉnh được gán một giá trị. Có các truy vấn có dạng $(a, b)$, trong đó $a$ và $b$ là hai đỉnh trong cây, và yêu cầu tìm giá trị tối đa trên đường đi giữa các đỉnh $a$ và $b$.

Ta xây dựng trước một phân rã nặng-nhẹ của cây. Trên mỗi đường đi nặng ta sẽ xây dựng một [cây đoạn](../data_structures/segment_tree.md), cho phép ta tìm đỉnh có giá trị gán tối đa trong đoạn chỉ định của đường đi nặng chỉ định trong $\mathcal{O}(\log n)$. Mặc dù số đường đi nặng trong phân rã nặng-nhẹ có thể đạt đến $n - 1$, tổng kích thước của tất cả các đường đi bị chặn bởi $\mathcal{O}(n)$, do đó tổng kích thước của các cây đoạn cũng sẽ là tuyến tính.

Để trả lời một truy vấn $(a, b)$, ta tìm [tổ tiên chung thấp nhất](https://en.wikipedia.org/wiki/Lowest_common_ancestor) của $a$ và $b$ là $l$, bằng bất kỳ phương pháp ưa thích nào. Bây giờ bài toán đã được rút gọn thành hai truy vấn $(a, l)$ và $(b, l)$, cho mỗi truy vấn ta có thể làm như sau: tìm đường đi nặng mà đỉnh thấp hơn nằm trong, thực hiện truy vấn trên đường đi này, di chuyển đến đỉnh trên của đường đi này, lại xác định ta đang ở đường đi nặng nào và thực hiện truy vấn trên nó, và cứ thế, cho đến khi ta đến đường đi chứa $l$.

Cần cẩn thận với trường hợp khi, ví dụ, $a$ và $l$ nằm trên cùng một đường đi nặng - khi đó truy vấn tối đa trên đường đi này nên được thực hiện không phải trên bất kỳ tiền tố nào, mà trên phần bên trong giữa $a$ và $l$.

Trả lời các truy vấn con $(a, l)$ và $(b, l)$ mỗi cái yêu cầu đi qua $\mathcal{O}(\log n)$ đường đi nặng và cho mỗi đường đi một truy vấn tối đa được thực hiện trên một phần nào đó của đường đi, điều này lại yêu cầu $\mathcal{O}(\log n)$ phép toán trong cây đoạn.
Do đó, một truy vấn $(a, b)$ mất $\mathcal{O}(\log^2 n)$ thời gian.

Nếu bạn bổ sung tính và lưu các giá trị tối đa của tất cả các tiền tố cho mỗi đường đi nặng, thì bạn thu được một lời giải $\mathcal{O}(\log n)$ vì tất cả các truy vấn tối đa đều trên các tiền tố ngoại trừ tối đa một lần khi ta đạt đến tổ tiên $l$.


###  Tổng các số trên đường đi giữa hai đỉnh { #sum-of-the-numbers-on-the-path-between-two-vertices }

Cho một cây, mỗi đỉnh được gán một giá trị. Có các truy vấn có dạng $(a, b)$, trong đó $a$ và $b$ là hai đỉnh trong cây, và yêu cầu tìm tổng các giá trị trên đường đi giữa các đỉnh $a$ và $b$. Một biến thể của bài toán này có thể xảy ra trong đó bổ sung có các phép toán cập nhật thay đổi số được gán cho một hoặc nhiều đỉnh.

Bài toán này có thể được giải tương tự bài toán các giá trị tối đa trước đó với sự trợ giúp của phân rã nặng-nhẹ bằng cách xây dựng các cây đoạn trên các đường đi nặng. Các tổng tiền tố có thể được dùng thay thế nếu không có cập nhật. Tuy nhiên, bài toán này cũng có thể được giải bằng các kỹ thuật đơn giản hơn.

Nếu không có cập nhật, thì có thể tìm tổng trên đường đi giữa hai đỉnh song song với việc tìm LCA của hai đỉnh bằng [binary lifting](lca_binary_lifting.md) — cho việc này, cùng với các tổ tiên thứ $2^k$ của mỗi đỉnh ta cũng cần lưu tổng trên các đường đi đến các tổ tiên đó trong quá trình tiền xử lý.

Có một cách tiếp cận hoàn toàn khác cho bài toán này - xét [tour Euler](https://en.wikipedia.org/wiki/Euler_tour_technique) của cây, và xây dựng một cây đoạn trên nó. Thuật toán này được xét trong [bài viết về một bài toán tương tự](tree_painting.md). Lại nữa, nếu không có cập nhật, lưu các tổng tiền tố là đủ và cây đoạn không cần thiết.

Cả hai phương pháp này cung cấp các lời giải tương đối đơn giản mất $\mathcal{O}(\log n)$ cho một truy vấn.

### Tô lại các cạnh của đường đi giữa hai đỉnh { #repainting-the-edges-of-the-path-between-two-vertices }

Cho một cây, mỗi cạnh ban đầu được tô màu trắng. Có các cập nhật có dạng $(a, b, c)$, trong đó $a$ và $b$ là hai đỉnh và $c$ là một màu, chỉ thị rằng tất cả các cạnh trên đường đi từ $a$ đến $b$ phải được tô lại bằng màu $c$. Sau tất cả các lần tô lại, yêu cầu báo cáo có bao nhiêu cạnh của mỗi màu thu được.

Tương tự các bài toán trên, lời giải chỉ là áp dụng phân rã nặng-nhẹ và làm một [cây đoạn](../data_structures/segment_tree.md) trên mỗi đường đi nặng.

Mỗi lần tô lại trên đường đi $(a, b)$ sẽ chuyển thành hai cập nhật $(a, l)$ và $(b, l)$, trong đó $l$ là tổ tiên chung thấp nhất của các đỉnh $a$ và $b$.
$\mathcal{O}(\log n)$ cho mỗi đường đi với $\mathcal{O}(\log n)$ đường đi dẫn đến độ phức tạp $\mathcal{O}(\log^2 n)$ cho mỗi cập nhật.

## Cài đặt { #implementation }

Một số phần của cách tiếp cận đã thảo luận ở trên có thể được sửa đổi để làm cài đặt dễ hơn mà không mất hiệu quả.

* Định nghĩa **cạnh nặng** có thể được thay đổi thành **cạnh dẫn đến đứa con có cây con lớn nhất**, với các trường hợp hòa được phá tùy ý. Điều này có thể dẫn đến một số cạnh nhẹ được chuyển thành nặng, nghĩa là một số đường đi nặng sẽ kết hợp thành một đường đi duy nhất, nhưng tất cả các đường đi nặng vẫn sẽ rời nhau. Vẫn được đảm bảo rằng đi xuống một cạnh nhẹ làm kích thước cây con giảm xuống một nửa hoặc ít hơn.
* Thay vì xây dựng một cây đoạn trên mỗi đường đi nặng, có thể dùng một cây đoạn duy nhất với các đoạn rời nhau được cấp cho mỗi đường đi nặng.
* Đã đề cập rằng trả lời truy vấn yêu cầu tính LCA. Mặc dù LCA có thể được tính riêng, cũng có thể tích hợp việc tính LCA vào quá trình trả lời truy vấn.

Để thực hiện phân rã nặng-nhẹ:

```cpp
vector<int> parent, depth, heavy, head, pos;
int cur_pos;

int dfs(int v, vector<vector<int>> const& adj) {
    int size = 1;
    int max_c_size = 0;
    for (int c : adj[v]) {
        if (c != parent[v]) {
            parent[c] = v, depth[c] = depth[v] + 1;
            int c_size = dfs(c, adj);
            size += c_size;
            if (c_size > max_c_size)
                max_c_size = c_size, heavy[v] = c;
        }
    }
    return size;
}

void decompose(int v, int h, vector<vector<int>> const& adj) {
    head[v] = h, pos[v] = cur_pos++;
    if (heavy[v] != -1)
        decompose(heavy[v], h, adj);
    for (int c : adj[v]) {
        if (c != parent[v] && c != heavy[v])
            decompose(c, c, adj);
    }
}

void init(vector<vector<int>> const& adj) {
    int n = adj.size();
    parent = vector<int>(n);
    depth = vector<int>(n);
    heavy = vector<int>(n, -1);
    head = vector<int>(n);
    pos = vector<int>(n);
    cur_pos = 0;

    dfs(0, adj);
    decompose(0, 0, adj);
}
```

Danh sách kề của cây phải được truyền vào hàm `init`, và phép phân rã được thực hiện giả định đỉnh `0` là gốc.

Hàm `dfs` được dùng để tính `heavy[v]`, đứa con ở đầu kia của cạnh nặng từ `v`, cho mỗi đỉnh `v`. Bổ sung, `dfs` cũng lưu đỉnh cha và độ sâu của mỗi đỉnh, điều này sẽ hữu ích sau này trong các truy vấn.

Hàm `decompose` gán cho mỗi đỉnh `v` các giá trị `head[v]` và `pos[v]`, tương ứng là đầu của đường đi nặng mà `v` thuộc về và vị trí của `v` trên cây đoạn duy nhất bao phủ tất cả các đỉnh.

Để trả lời các truy vấn trên đường đi, ví dụ truy vấn tối đa đã thảo luận, ta có thể làm như thế này:

```cpp
int query(int a, int b) {
    int res = segment_tree_query(pos[a], pos[a]);
    for (; head[a] != head[b]; b = parent[head[b]]) {
        if (depth[head[a]] > depth[head[b]])
            swap(a, b);
        int cur_heavy_path_max = segment_tree_query(pos[head[b]], pos[b]);
        res = max(res, cur_heavy_path_max);
    }
    if (depth[a] > depth[b])
        swap(a, b);
    int last_heavy_path_max = segment_tree_query(pos[a], pos[b]);
    res = max(res, last_heavy_path_max);
    return res;
}
```

## Bài tập { #practice-problems }

- [SPOJ - QTREE - Query on a tree](https://www.spoj.com/problems/QTREE/)
- [CSES - Path Queries II](https://cses.fi/problemset/task/2134)
- [Codeforces - Subway Lines](https://codeforces.com/gym/101908/problem/L)
- [Codeforces - Tree Queries](https://codeforces.com/contest/1254/problem/D)
- [Codeforces - Tree or not Tree](https://codeforces.com/contest/117/problem/E)
- [Codeforces - The Tree](https://codeforces.com/contest/1017/problem/G)
- [Balkan OI 2018 - Min-max tree](https://oj.uz/problem/view/BOI18_minmaxtree)
