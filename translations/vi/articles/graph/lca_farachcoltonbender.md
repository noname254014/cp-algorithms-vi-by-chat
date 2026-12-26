---
tags:
  - Translated
e_maxx_link: lca_linear
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/lca_farachcoltonbender.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Tổ tiên chung thấp nhất - Thuật toán Farach-Colton và Bender

Gọi $G$ là một cây.
Với mỗi truy vấn có dạng $(u, v)$ ta muốn tìm tổ tiên chung thấp nhất của các nút $u$ và $v$, tức là ta muốn tìm một nút $w$ nằm trên đường đi từ $u$ đến nút gốc, nằm trên đường đi từ $v$ đến nút gốc, và nếu có nhiều nút ta chọn nút ở xa gốc nhất.
Nói cách khác, nút mong muốn $w$ là tổ tiên thấp nhất của $u$ và $v$.
Đặc biệt nếu $u$ là tổ tiên của $v$, thì $u$ là tổ tiên chung thấp nhất của chúng.

Thuật toán sẽ được mô tả trong bài viết này được phát triển bởi Farach-Colton và Bender.
Nó tối ưu về tiệm cận.

## Thuật toán

Ta dùng phép rút gọn cổ điển của bài toán LCA thành bài toán RMQ.
Ta duyệt tất cả các nút của cây bằng [DFS](depth-first-search.md) và giữ một mảng với tất cả các nút đã ghé thăm và độ cao của các nút này.
LCA của hai nút $u$ và $v$ là nút nằm giữa các lần xuất hiện của $u$ và $v$ trong tour, có độ cao nhỏ nhất.

Trong hình sau bạn có thể thấy một Euler-Tour có thể của một cây và trong danh sách bên dưới bạn có thể thấy các nút đã ghé thăm và độ cao của chúng.

<div style="text-align: center;">
  <img src="LCA_Euler.png" alt="LCA_Euler_Tour">
</div>

$$\begin{array}{|l|c|c|c|c|c|c|c|c|c|c|c|c|c|}
\hline
\text{Nodes:}   & 1 & 2 & 5 & 2 & 6 & 2 & 1 & 3 & 1 & 4 & 7 & 4 & 1 \\ \hline
\text{Heights:} & 1 & 2 & 3 & 2 & 3 & 2 & 1 & 2 & 1 & 2 & 3 & 2 & 1 \\ \hline
\end{array}$$

Bạn có thể đọc thêm về phép rút gọn này trong bài viết [Tổ tiên chung thấp nhất](lca.md).
Trong bài viết đó, giá trị tối thiểu của một khoảng được tìm bằng sqrt-decomposition trong $O(\sqrt{N})$ hoặc trong $O(\log N)$ bằng cách dùng Cây đoạn.
Trong bài viết này ta xem cách giải các truy vấn giá trị nhỏ nhất trên khoảng đã cho trong $O(1)$ thời gian, trong khi vẫn chỉ mất $O(N)$ thời gian cho tiền xử lý.

Lưu ý rằng bài toán RMQ đã rút gọn rất đặc biệt:
bất kỳ hai phần tử kề nhau trong mảng khác nhau đúng bằng một (vì các phần tử của mảng không gì khác hơn là độ cao của các nút được ghé thăm theo thứ tự duyệt, và ta hoặc đi đến một đứa con, trong trường hợp đó phần tử tiếp theo lớn hơn một, hoặc quay lại tổ tiên, trong trường hợp đó phần tử tiếp theo nhỏ hơn một).
Thuật toán Farach-Colton và Bender mô tả một lời giải cho đúng bài toán RMQ chuyên biệt này.

Hãy ký hiệu bằng $A$ mảng mà ta muốn thực hiện các truy vấn giá trị nhỏ nhất trên khoảng.
Và $N$ sẽ là kích thước của $A$.

Có một cấu trúc dữ liệu đơn giản mà ta có thể dùng để giải bài toán RMQ với tiền xử lý $O(N \log N)$ và $O(1)$ cho mỗi truy vấn: [Sparse Table](../data_structures/sparse-table.md).
Ta tạo một bảng $T$ trong đó mỗi phần tử $T[i][j]$ bằng giá trị tối thiểu của $A$ trong khoảng $[i, i + 2^j - 1]$.
Hiển nhiên $0 \leq j \leq \lceil \log N \rceil$, và do đó kích thước của Sparse Table sẽ là $O(N \log N)$.
Bạn có thể xây dựng bảng dễ dàng trong $O(N \log N)$ bằng cách lưu ý rằng $T[i][j] = \min(T[i][j-1], T[i+2^{j-1}][j-1])$.

Làm sao ta có thể trả lời một truy vấn RMQ trong $O(1)$ bằng cấu trúc dữ liệu này?
Gọi truy vấn nhận được là $[l, r]$, sau đó đáp án là $\min(T[l][\text{sz}], T[r-2^{\text{sz}}+1][\text{sz}])$, trong đó $\text{sz}$ là số mũ lớn nhất sao cho $2^{\text{sz}}$ không lớn hơn độ dài khoảng $r-l+1$.
Thực tế ta có thể lấy khoảng $[l, r]$ và phủ nó bằng hai đoạn có độ dài $2^{\text{sz}}$ - một bắt đầu tại $l$ và một kết thúc tại $r$.
Các đoạn này chồng lấn, nhưng điều này không cản trở phép tính của ta.
Để thực sự đạt được độ phức tạp thời gian $O(1)$ cho mỗi truy vấn, ta cần biết các giá trị của $\text{sz}$ cho tất cả các độ dài có thể từ $1$ đến $N$.
Nhưng điều này có thể được tiền tính dễ dàng.

Bây giờ ta muốn cải thiện độ phức tạp của tiền xử lý xuống $O(N)$.

Ta chia mảng $A$ thành các khối có kích thước $K = 0.5 \log N$ với $\log$ là logarit cơ số 2.
Với mỗi khối ta tính phần tử tối thiểu và lưu chúng trong một mảng $B$.
$B$ có kích thước $\frac{N}{K}$.
Ta xây dựng một sparse table từ mảng $B$.
Kích thước và độ phức tạp thời gian của nó sẽ là:

$$\frac{N}{K}\log\left(\frac{N}{K}\right) = \frac{2N}{\log(N)} \log\left(\frac{2N}{\log(N)}\right) =$$

$$= \frac{2N}{\log(N)} \left(1 + \log\left(\frac{N}{\log(N)}\right)\right) \leq \frac{2N}{\log(N)} + 2N = O(N)$$

Bây giờ ta chỉ cần học cách trả lời nhanh các truy vấn giá trị nhỏ nhất trên khoảng trong mỗi khối.
Thực tế nếu truy vấn giá trị nhỏ nhất trên khoảng nhận được là $[l, r]$ và $l$ và $r$ nằm trong các khối khác nhau thì đáp án là giá trị tối thiểu của ba giá trị sau:
giá trị tối thiểu của hậu tố của khối chứa $l$ bắt đầu tại $l$, giá trị tối thiểu của tiền tố của khối chứa $r$ kết thúc tại $r$, và giá trị tối thiểu của các khối nằm giữa chúng.
Giá trị tối thiểu của các khối ở giữa có thể được trả lời trong $O(1)$ bằng cách dùng Sparse Table.
Vậy điều này chỉ để lại cho ta các truy vấn giá trị nhỏ nhất trên khoảng bên trong các khối.

Ở đây ta sẽ khai thác tính chất của mảng.
Nhớ rằng các giá trị trong mảng - chỉ là các giá trị độ cao trong cây - sẽ luôn khác nhau đúng một.
Nếu ta xóa phần tử đầu tiên của một khối, và trừ nó khỏi mọi phần tử khác trong khối, mỗi khối có thể được định danh bởi một dãy có độ dài $K - 1$ gồm các số $+1$ và $-1$.
Vì các khối này rất nhỏ, chỉ có một số ít các dãy khác nhau có thể xảy ra.
Số các dãy có thể là:

$$2^{K-1} = 2^{0.5 \log(N) - 1} = 0.5 \left(2^{\log(N)}\right)^{0.5} = 0.5 \sqrt{N}$$

Vậy số các khối khác nhau là $O(\sqrt{N})$, và do đó ta có thể tiền tính các kết quả của truy vấn giá trị nhỏ nhất trên khoảng bên trong tất cả các khối khác nhau trong $O(\sqrt{N} K^2) = O(\sqrt{N} \log^2(N)) = O(N)$ thời gian.
Đối với cài đặt, ta có thể đặc trưng một khối bởi một bitmask có độ dài $K-1$ (sẽ vừa trong một int chuẩn) và lưu chỉ số của giá trị tối thiểu trong một mảng $\text{block}[\text{mask}][l][r]$ có kích thước $O(\sqrt{N} \log^2(N))$.

Vậy ta đã học cách tiền tính truy vấn giá trị nhỏ nhất trên khoảng trong mỗi khối, cũng như truy vấn giá trị nhỏ nhất trên khoảng trên một dải các khối, tất cả trong $O(N)$.
Với các phép tiền tính này ta có thể trả lời mỗi truy vấn trong $O(1)$, bằng cách dùng tối đa bốn giá trị đã tiền tính: giá trị tối thiểu của khối chứa `l`, giá trị tối thiểu của khối chứa `r`, và hai giá trị tối thiểu của các đoạn chồng lấn của các khối nằm giữa chúng.

## Cài đặt

```cpp
int n;
vector<vector<int>> adj;

int block_size, block_cnt;
vector<int> first_visit;
vector<int> euler_tour;
vector<int> height;
vector<int> log_2;
vector<vector<int>> st;
vector<vector<vector<int>>> blocks;
vector<int> block_mask;

void dfs(int v, int p, int h) {
    first_visit[v] = euler_tour.size();
    euler_tour.push_back(v);
    height[v] = h;
    
    for (int u : adj[v]) {
        if (u == p)
            continue;
        dfs(u, v, h + 1);
        euler_tour.push_back(v);
    }
}

int min_by_h(int i, int j) {
    return height[euler_tour[i]] < height[euler_tour[j]] ? i : j;
}

void precompute_lca(int root) {
    // get euler tour & indices of first occurrences
    first_visit.assign(n, -1);
    height.assign(n, 0);
    euler_tour.reserve(2 * n);
    dfs(root, -1, 0);

    // precompute all log values
    int m = euler_tour.size();
    log_2.reserve(m + 1);
    log_2.push_back(-1);
    for (int i = 1; i <= m; i++)
        log_2.push_back(log_2[i / 2] + 1);

    block_size = max(1, log_2[m] / 2);
    block_cnt = (m + block_size - 1) / block_size;

    // precompute minimum of each block and build sparse table
    st.assign(block_cnt, vector<int>(log_2[block_cnt] + 1));
    for (int i = 0, j = 0, b = 0; i < m; i++, j++) {
        if (j == block_size)
            j = 0, b++;
        if (j == 0 || min_by_h(i, st[b][0]) == i)
            st[b][0] = i;
    }
    for (int l = 1; l <= log_2[block_cnt]; l++) {
        for (int i = 0; i < block_cnt; i++) {
            int ni = i + (1 << (l - 1));
            if (ni >= block_cnt)
                st[i][l] = st[i][l-1];
            else
                st[i][l] = min_by_h(st[i][l-1], st[ni][l-1]);
        }
    }

    // precompute mask for each block
    block_mask.assign(block_cnt, 0);
    for (int i = 0, j = 0, b = 0; i < m; i++, j++) {
        if (j == block_size)
            j = 0, b++;
        if (j > 0 && (i >= m || min_by_h(i - 1, i) == i - 1))
            block_mask[b] += 1 << (j - 1);
    }

    // precompute RMQ for each unique block
    int possibilities = 1 << (block_size - 1);
    blocks.resize(possibilities);
    for (int b = 0; b < block_cnt; b++) {
        int mask = block_mask[b];
        if (!blocks[mask].empty())
            continue;
        blocks[mask].assign(block_size, vector<int>(block_size));
        for (int l = 0; l < block_size; l++) {
            blocks[mask][l][l] = l;
            for (int r = l + 1; r < block_size; r++) {
                blocks[mask][l][r] = blocks[mask][l][r - 1];
                if (b * block_size + r < m)
                    blocks[mask][l][r] = min_by_h(b * block_size + blocks[mask][l][r], 
                            b * block_size + r) - b * block_size;
            }
        }
    }
}

int lca_in_block(int b, int l, int r) {
    return blocks[block_mask[b]][l][r] + b * block_size;
}

int lca(int v, int u) {
    int l = first_visit[v];
    int r = first_visit[u];
    if (l > r)
        swap(l, r);
    int bl = l / block_size;
    int br = r / block_size;
    if (bl == br)
        return euler_tour[lca_in_block(bl, l % block_size, r % block_size)];
    int ans1 = lca_in_block(bl, l % block_size, block_size - 1);
    int ans2 = lca_in_block(br, 0, r % block_size);
    int ans = min_by_h(ans1, ans2);
    if (bl + 1 < br) {
        int l = log_2[br - bl - 1];
        int ans3 = st[bl+1][l];
        int ans4 = st[br - (1 << l)][l];
        ans = min_by_h(ans, min_by_h(ans3, ans4));
    }
    return euler_tour[ans];
}
```
