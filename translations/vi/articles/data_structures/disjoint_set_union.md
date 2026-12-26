---
tags:
  - Translated
e_maxx_link: dsu
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/data_structures/disjoint_set_union.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Cấu trúc hợp nhất tập rời nhau

Bài viết này trình bày cấu trúc dữ liệu **Disjoint Set Union**, viết tắt là **DSU**. Cấu trúc này còn thường được gọi là **Union Find**, theo tên hai thao tác chính.

DSU hỗ trợ các thao tác sau. Ban đầu, ta có một số phần tử, mỗi phần tử thuộc một tập riêng biệt. DSU cho phép gộp hai tập bất kỳ và xác định một phần tử cụ thể thuộc tập nào. Phiên bản cổ điển còn có thao tác thứ ba để tạo tập mới từ một phần tử mới.

Do đó, giao diện cơ bản của cấu trúc dữ liệu này chỉ gồm ba thao tác:

- `make_set(v)` — tạo một tập mới chỉ chứa phần tử mới `v`.
- `union_sets(a, b)` — gộp hai tập được chỉ định: tập chứa `a` và tập chứa `b`.
- `find_set(v)` — trả về đại diện (còn gọi là thủ lĩnh) của tập chứa `v`. Đại diện là một phần tử thuộc tập đó, do cấu trúc dữ liệu lựa chọn; đại diện có thể thay đổi theo thời gian, cụ thể là sau các lời gọi `union_sets`. Có thể dùng đại diện để kiểm tra hai phần tử có thuộc cùng tập hay không: `a` và `b` thuộc cùng một tập khi và chỉ khi `find_set(a) == find_set(b)`.

Như sẽ trình bày chi tiết hơn ở phần sau, DSU cho phép thực hiện mỗi thao tác này trong thời gian trung bình gần $O(1)$.

Một tiểu mục cũng trình bày cấu trúc DSU thay thế. Cấu trúc này có độ phức tạp trung bình chậm hơn, $O(\log n)$, nhưng có thể mạnh hơn DSU thông thường.

## Xây dựng cấu trúc dữ liệu hiệu quả

Ta biểu diễn các tập bằng **cây**, mỗi cây tương ứng với một tập; gốc cây là đại diện/thủ lĩnh của tập.

Hình dưới đây minh họa cách biểu diễn các cây này.

![Ví dụ biểu diễn các tập bằng cây](DSU_example.png)

Ban đầu, mỗi phần tử là một tập riêng, nên mỗi đỉnh tạo thành một cây riêng. Sau đó, ta gộp tập chứa phần tử $1$ với tập chứa phần tử $2$; gộp tập chứa phần tử $3$ với tập chứa phần tử $4$; cuối cùng gộp tập chứa phần tử $1$ với tập chứa phần tử $3$.

Về mặt cài đặt, ta cần duy trì mảng `parent` lưu tham chiếu đến cha trực tiếp của mỗi đỉnh trong cây.

### Cài đặt ngây thơ

Ta có thể viết cài đặt đầu tiên của cấu trúc dữ liệu DSU. Ban đầu, cài đặt này khá kém hiệu quả, nhưng sau đó có thể cải thiện bằng hai phép tối ưu để mỗi lời gọi hàm chỉ tốn thời gian gần hằng số.

Như đã nói, mọi thông tin về các tập được lưu trong mảng `parent`.

Để tạo tập mới (`make_set(v)`), ta tạo cây có gốc là đỉnh `v`, tức là đặt `v` làm cha của chính nó.

Để gộp hai tập (`union_sets(a, b)`), trước hết tìm đại diện của tập chứa `a` và đại diện của tập chứa `b`. Nếu hai đại diện trùng nhau thì không cần làm gì vì hai tập đã được gộp. Nếu không, ta có thể đặt đại diện của một tập làm cha của đại diện tập kia, qua đó gộp hai cây.

Cuối cùng là hàm tìm đại diện (`find_set(v)`): ta lần theo các nút cha của đỉnh `v` cho đến khi đến gốc, tức đỉnh có cha là chính nó. Thao tác này có thể cài đặt đệ quy như sau:

```cpp
void make_set(int v) {
    parent[v] = v;
}

int find_set(int v) {
    if (v == parent[v])
        return v;
    return find_set(parent[v]);
}

void union_sets(int a, int b) {
    a = find_set(a);
    b = find_set(b);
    if (a != b)
        parent[b] = a;
}
```

Tuy nhiên, cài đặt này kém hiệu quả. Ta có thể dễ dàng tạo ví dụ khiến các cây suy biến thành những chuỗi dài. Khi đó, mỗi lời gọi `find_set(v)` có thể tốn $O(n)$ thời gian.

Đây còn cách rất xa độ phức tạp mong muốn (gần hằng số). Vì vậy, ta sẽ xét hai phép tối ưu giúp tăng tốc đáng kể.

### Tối ưu nén đường đi

Phép tối ưu này giúp tăng tốc `find_set`.

Khi gọi `find_set(v)` với một đỉnh `v`, ta tìm được đại diện `p` cho mọi đỉnh đã đi qua trên đường từ `v` đến đại diện thực sự `p`. Mẹo ở đây là rút ngắn đường đi của tất cả các nút đó bằng cách đặt cha của từng đỉnh đã thăm trực tiếp thành `p`.

Hình dưới minh họa thao tác này. Cây bên trái được nén thành cây bên phải sau khi gọi `find_set(7)`, qua đó rút ngắn đường đi của các nút đã thăm `7`, `5`, `3` và `2`.

![Nén đường đi khi gọi find_set(7)](DSU_path_compression.png)

Cài đặt mới của `find_set`:

```cpp
int find_set(int v) {
    if (v == parent[v])
        return v;
    return parent[v] = find_set(parent[v]);
}
```

Cài đặt đơn giản này thực hiện đúng mục tiêu: trước tiên tìm đại diện của tập (đỉnh gốc), sau đó khi đệ quy quay lui, gắn trực tiếp các nút đã thăm vào đại diện.

Chỉ thay đổi đơn giản này đã giúp mỗi lời gọi chạy trong thời gian trung bình $O(\log n)$ (không kèm chứng minh ở đây). Còn một phép tối ưu thứ hai giúp thuật toán nhanh hơn nữa.

### Gộp theo kích thước / thứ hạng

Với phép tối ưu này, ta thay đổi thao tác `union_sets`; chính xác hơn là thay đổi cây nào được gắn vào cây nào. Trong cài đặt ngây thơ, cây thứ hai luôn được gắn vào cây thứ nhất. Trên thực tế, cách đó có thể tạo ra cây chứa chuỗi dài $O(n)$. Phép tối ưu này tránh tình trạng đó bằng cách lựa chọn cẩn thận cây sẽ được gắn.

Có nhiều heuristic có thể dùng. Hai cách phổ biến nhất là dùng kích thước cây làm thứ hạng, hoặc dùng độ sâu của cây (chính xác hơn là cận trên của độ sâu, vì nén đường đi có thể làm độ sâu giảm).

Trong cả hai cách, nguyên tắc là gắn cây có thứ hạng thấp hơn vào cây có thứ hạng cao hơn.

Cài đặt gộp theo kích thước:

```cpp
void make_set(int v) {
    parent[v] = v;
    size[v] = 1;
}

void union_sets(int a, int b) {
    a = find_set(a);
    b = find_set(b);
    if (a != b) {
        if (size[a] < size[b])
            swap(a, b);
        parent[b] = a;
        size[a] += size[b];
    }
}
```

Cài đặt gộp theo thứ hạng, dựa trên độ sâu của cây:

```cpp
void make_set(int v) {
    parent[v] = v;
    rank[v] = 0;
}

void union_sets(int a, int b) {
    a = find_set(a);
    b = find_set(b);
    if (a != b) {
        if (rank[a] < rank[b])
            swap(a, b);
        parent[b] = a;
        if (rank[a] == rank[b])
            rank[a]++;
    }
}
```

Hai phép tối ưu này tương đương về độ phức tạp thời gian và bộ nhớ. Vì vậy, trên thực tế có thể dùng cách nào cũng được.

### Độ phức tạp thời gian

Như đã đề cập, kết hợp hai phép tối ưu — nén đường đi và gộp theo kích thước/thứ hạng — giúp truy vấn có thời gian gần hằng số. Độ phức tạp khấu hao cuối cùng là $O(\alpha(n))$, trong đó $\alpha(n)$ là hàm Ackermann nghịch đảo, tăng rất chậm. Thực tế, với mọi $n$ hợp lý (xấp xỉ $n < 10^{600}$), giá trị hàm này không vượt quá $4$.

Độ phức tạp khấu hao là tổng thời gian thực hiện một chuỗi thao tác chia cho số thao tác. Mục tiêu là bảo đảm tổng thời gian của cả chuỗi, dù một thao tác riêng lẻ có thể chậm hơn thời gian khấu hao. Chẳng hạn, trong trường hợp này, một lời gọi có thể mất $O(\log n)$ ở trường hợp xấu nhất; nhưng nếu thực hiện liên tiếp $m$ lời gọi, thời gian trung bình trên mỗi lời gọi là $O(\alpha(n))$.

Ta không trình bày chứng minh độ phức tạp này vì chứng minh khá dài và phức tạp.

Ngoài ra, cần lưu ý DSU dùng gộp theo kích thước/thứ hạng nhưng không nén đường đi có thời gian $O(\log n)$ cho mỗi truy vấn.

### Gộp theo chỉ số / gộp bằng tung đồng xu

Cả gộp theo thứ hạng lẫn theo kích thước đều cần lưu thêm dữ liệu cho mỗi tập và cập nhật các giá trị đó trong mỗi thao tác gộp. Ngoài ra còn có thuật toán ngẫu nhiên giúp thao tác gộp đơn giản hơn: gộp theo chỉ số.

Ta gán cho mỗi tập một giá trị ngẫu nhiên gọi là chỉ số, rồi gắn tập có chỉ số nhỏ hơn vào tập có chỉ số lớn hơn. Có khả năng tập lớn hơn sẽ có chỉ số lớn hơn tập nhỏ hơn, nên cách làm này gần với gộp theo kích thước. Thực tế, có thể chứng minh phương pháp này có cùng độ phức tạp với gộp theo kích thước. Tuy nhiên, khi chạy thực tế, nó chậm hơn một chút.

Có thể xem chứng minh độ phức tạp và thêm các phương pháp gộp [tại đây](http://www.cis.upenn.edu/~sanjeev/papers/soda14_disjoint_set_union.pdf).

```cpp
void make_set(int v) {
    parent[v] = v;
    index[v] = rand();
}

void union_sets(int a, int b) {
    a = find_set(a);
    b = find_set(b);
    if (a != b) {
        if (index[a] < index[b])
            swap(a, b);
        parent[b] = a;
    }
}
```

Một hiểu lầm phổ biến là chỉ cần tung đồng xu để quyết định gắn tập nào vào tập nào thì sẽ có cùng độ phức tạp. Điều đó không đúng. Bài nghiên cứu được liên kết ở trên phỏng đoán rằng gộp bằng tung đồng xu kết hợp với nén đường đi có độ phức tạp $\Omega\left(n \frac{\log n}{\log \log n}\right)$. Trong các phép đo, cách này cũng kém hơn nhiều so với gộp theo kích thước/thứ hạng hoặc gộp theo chỉ số.

```cpp
void union_sets(int a, int b) {
    a = find_set(a);
    b = find_set(b);
    if (a != b) {
        if (rand() % 2)
            swap(a, b);
        parent[b] = a;
    }
}
```

## Ứng dụng và các cải tiến khác

Phần này trình bày một số ứng dụng của DSU, từ những ứng dụng trực tiếp đến các cải tiến cho cấu trúc dữ liệu.

### Thành phần liên thông trong đồ thị

Đây là một trong những ứng dụng hiển nhiên của DSU.

Bài toán được phát biểu chính thức như sau: ban đầu ta có một đồ thị rỗng. Ta cần thêm các đỉnh và cạnh vô hướng, đồng thời trả lời truy vấn dạng $(a, b)$: “Hai đỉnh $a$ và $b$ có nằm trong cùng một thành phần liên thông không?”

Có thể áp dụng DSU trực tiếp để xử lý thao tác thêm đỉnh, thêm cạnh và truy vấn trong thời gian trung bình gần hằng số.

Ứng dụng này rất quan trọng vì một bài toán gần như tương tự xuất hiện trong [thuật toán Kruskal tìm cây khung nhỏ nhất](../graph/mst_kruskal.md). Dùng DSU, ta có thể [cải thiện](../graph/mst_kruskal_with_dsu.md) độ phức tạp từ $O(m \log n + n^2)$ xuống $O(m \log n)$.

### Tìm thành phần liên thông trong ảnh

Một ứng dụng khác của DSU là bài toán sau: có một ảnh gồm $n \times m$ pixel, ban đầu tất cả đều màu trắng, sau đó một số pixel được tô đen. Cần xác định kích thước của mỗi thành phần liên thông màu trắng trong ảnh cuối cùng.

Để giải bài toán, ta duyệt mọi pixel trắng trong ảnh, xét bốn ô lân cận của mỗi ô và gọi `union_sets` nếu ô lân cận cũng màu trắng. Khi đó, DSU có $nm$ nút tương ứng với các pixel. Các cây trong DSU chính là các thành phần liên thông cần tìm.

Bài toán cũng có thể giải bằng [DFS](../graph/depth-first-search.md) hoặc [BFS](../graph/breadth-first-search.md), nhưng cách làm trên có ưu điểm là xử lý ma trận từng hàng một: khi xử lý một hàng, chỉ cần hàng trước, hàng hiện tại và DSU cho các phần tử của một hàng. Nhờ đó, bộ nhớ cần dùng là $O(\min(n, m))$.

### Lưu thông tin bổ sung cho mỗi tập

DSU cho phép lưu dễ dàng thông tin bổ sung trong các tập.

Một ví dụ đơn giản là kích thước tập: như đã trình bày trong phần gộp theo kích thước, ta lưu kích thước tại đại diện hiện tại của tập.

Tương tự, có thể lưu thông tin khác về tập tại các nút đại diện.

### Nén bước nhảy trên đoạn / Tô các đoạn con ngoại tuyến

Một ứng dụng phổ biến của DSU là bài toán sau: ta có một tập đỉnh, mỗi đỉnh có một cạnh đi ra đến một đỉnh khác. Với DSU, có thể tìm đỉnh cuối cùng đến được khi lần theo các cạnh từ một đỉnh bắt đầu trong thời gian gần hằng số.

Ví dụ tiêu biểu là **bài toán tô các đoạn con**. Ta có một đoạn độ dài $L$, ban đầu mỗi phần tử có màu $0$. Với mỗi truy vấn $(l, r, c)$, cần tô lại đoạn con $[l, r]$ bằng màu $c$. Cuối cùng, ta cần tìm màu của từng ô. Giả sử biết trước mọi truy vấn, tức đây là bài toán ngoại tuyến.

Ta có thể tạo DSU sao cho mỗi ô lưu liên kết đến ô chưa tô tiếp theo. Ban đầu, mỗi ô trỏ đến chính nó. Sau khi tô một đoạn theo truy vấn, mọi ô trong đoạn đó sẽ trỏ đến ô ngay sau đoạn.

Để giải bài toán, ta xét các truy vấn **theo thứ tự ngược lại**, từ cuối về đầu. Như vậy, khi xử lý một truy vấn, ta chỉ cần tô những ô chưa tô trong đoạn $[l, r]$; các ô còn lại đã có màu cuối cùng. Để duyệt nhanh các ô chưa tô, ta dùng DSU: tìm ô chưa tô ngoài cùng bên trái trong đoạn, tô nó rồi dùng con trỏ chuyển đến ô trống tiếp theo bên phải.

Ở đây có thể dùng DSU với nén đường đi, nhưng không thể dùng gộp theo thứ hạng/kích thước vì cần giữ quyền quyết định nút nào trở thành thủ lĩnh sau khi gộp. Do đó, độ phức tạp là $O(\log n)$ cho mỗi lần gộp, vẫn khá nhanh.

Cài đặt:

```cpp
for (int i = 0; i <= L; i++) {
    make_set(i);
}

for (int i = m-1; i >= 0; i--) {
    int l = query[i].l;
    int r = query[i].r;
    int c = query[i].c;
    for (int v = find_set(l); v <= r; v = find_set(v)) {
        answer[v] = c;
        parent[v] = v + 1;
    }
}
```

Có thể tối ưu bằng cách dùng gộp theo thứ hạng/kích thước nếu lưu ô chưa tô tiếp theo trong một mảng phụ `end[]`. Khi đó, ta gộp hai tập theo heuristic tương ứng và đạt độ phức tạp $O(\alpha(n))$.

### Duy trì khoảng cách đến đại diện

Trong một số ứng dụng DSU, ta cần duy trì khoảng cách từ một đỉnh đến đại diện của tập (tức độ dài đường đi trong cây từ nút hiện tại đến gốc).

Nếu không dùng nén đường đi, khoảng cách chỉ là số lời gọi đệ quy, nhưng cách đó không hiệu quả.

Ta vẫn có thể nén đường đi nếu lưu thêm khoảng cách đến nút cha cho mỗi nút.

Khi cài đặt, có thể dùng mảng các cặp cho `parent[]`; hàm `find_set` lúc này trả về hai giá trị: đại diện của tập và khoảng cách đến đại diện đó.

```cpp
void make_set(int v) {
    parent[v] = make_pair(v, 0);
    rank[v] = 0;
}

pair<int, int> find_set(int v) {
    if (v != parent[v].first) {
        int len = parent[v].second;
        parent[v] = find_set(parent[v].first);
        parent[v].second += len;
    }
    return parent[v];
}

void union_sets(int a, int b) {
    a = find_set(a).first;
    b = find_set(b).first;
    if (a != b) {
        if (rank[a] < rank[b])
            swap(a, b);
        parent[b] = make_pair(a, 1);
        if (rank[a] == rank[b])
            rank[a]++;
    }
}
```

### Duy trì tính chẵn lẻ của độ dài đường đi / Kiểm tra tính hai phía trực tuyến

Tương tự cách tính độ dài đường đi đến thủ lĩnh, ta cũng có thể duy trì tính chẵn lẻ của độ dài đường đi đó.

Vì sao ứng dụng này được tách thành một đoạn riêng?

Yêu cầu ít gặp về việc lưu tính chẵn lẻ của đường đi xuất hiện trong bài toán sau: ban đầu có một đồ thị rỗng, ta lần lượt thêm cạnh và cần trả lời truy vấn: “Thành phần liên thông chứa đỉnh này có **hai phía** hay không?”

Để giải bài toán, ta dùng DSU lưu các thành phần và lưu tính chẵn lẻ của đường đi từ mỗi đỉnh đến đại diện. Nhờ đó, ta có thể nhanh chóng kiểm tra việc thêm một cạnh có làm mất tính hai phía hay không. Cụ thể, nếu hai đầu cạnh nằm trong cùng một thành phần liên thông và có cùng tính chẵn lẻ của khoảng cách đến thủ lĩnh, việc thêm cạnh sẽ tạo chu trình độ dài lẻ, khiến thành phần không còn hai phía.

Khó khăn duy nhất là tính tính chẵn lẻ trong phương thức `union_find`.

Khi thêm cạnh $(a, b)$ nối hai thành phần liên thông, ta cần điều chỉnh tính chẵn lẻ khi gắn cây này vào cây kia.

Ta suy ra công thức tính tính chẵn lẻ cần gán cho thủ lĩnh của tập sẽ được gắn vào tập kia. Gọi $x$ là tính chẵn lẻ của độ dài đường đi từ đỉnh $a$ đến thủ lĩnh $A$, $y$ là tính chẵn lẻ của độ dài đường đi từ đỉnh $b$ đến thủ lĩnh $B$, và $t$ là tính chẵn lẻ cần gán cho $B$ sau khi gộp. Đường đi gồm ba phần: từ $B$ đến $b$, từ $b$ đến $a$ (qua một cạnh nên có tính chẵn lẻ bằng $1$), và từ $a$ đến $A$. Do đó, ta có công thức sau (ký hiệu $\oplus$ là phép XOR):

$$t = x \oplus y \oplus 1$$

Như vậy, dù thực hiện bao nhiêu lần gộp, tính chẵn lẻ của các cạnh vẫn được truyền từ thủ lĩnh này sang thủ lĩnh khác.

Cài đặt DSU hỗ trợ tính chẵn lẻ. Như phần trước, ta dùng một cặp để lưu nút cha và tính chẵn lẻ. Ngoài ra, với mỗi tập, mảng `bipartite[]` lưu trạng thái tập đó còn hai phía hay không.

```cpp
void make_set(int v) {
    parent[v] = make_pair(v, 0);
    rank[v] = 0;
    bipartite[v] = true;
}

pair<int, int> find_set(int v) {
    if (v != parent[v].first) {
        int parity = parent[v].second;
        parent[v] = find_set(parent[v].first);
        parent[v].second ^= parity;
    }
    return parent[v];
}

void add_edge(int a, int b) {
    pair<int, int> pa = find_set(a);
    a = pa.first;
    int x = pa.second;

    pair<int, int> pb = find_set(b);
    b = pb.first;
    int y = pb.second;

    if (a == b) {
        if (x == y)
            bipartite[a] = false;
    } else {
        if (rank[a] < rank[b])
            swap (a, b);
        parent[b] = make_pair(a, x^y^1);
        bipartite[a] &= bipartite[b];
        if (rank[a] == rank[b])
            ++rank[a];
    }
}

bool is_bipartite(int v) {
    return bipartite[find_set(v).first];
}
```

### RMQ ngoại tuyến (truy vấn giá trị nhỏ nhất trên đoạn) trong $O(\alpha(n))$ trung bình / thủ thuật Arpa { #arpa data-toc-label="RMQ ngoại tuyến / thủ thuật Arpa"}

Cho một mảng `a[]`; cần tìm giá trị nhỏ nhất trên một số đoạn đã cho.

Ý tưởng giải bài toán bằng DSU như sau: duyệt mảng và khi đến phần tử thứ `i`, trả lời mọi truy vấn $(L, R)$ có $R == i$. Để làm hiệu quả, ta duy trì DSU trên $i$ phần tử đầu với cấu trúc sao cho cha của một phần tử là phần tử nhỏ hơn tiếp theo ở bên phải. Khi đó, đáp án cho truy vấn là `a[find_set(L)]`, tức giá trị nhỏ nhất ở bên phải $L$.

Cách tiếp cận này chỉ dùng được ngoại tuyến, nghĩa là ta phải biết trước mọi truy vấn.

Rõ ràng có thể áp dụng nén đường đi. Ta cũng có thể dùng gộp theo thứ hạng nếu lưu thủ lĩnh thực sự trong một mảng riêng.

```cpp
struct Query {
    int L, R, idx;
};

vector<int> answer;
vector<vector<Query>> container;
```

`container[i]` chứa mọi truy vấn có `R == i`.

```cpp
stack<int> s;
for (int i = 0; i < n; i++) {
    while (!s.empty() && a[s.top()] > a[i]) {
        parent[s.top()] = i;
        s.pop();
    }
    s.push(i);
    for (Query q : container[i]) {
        answer[q.idx] = a[find_set(q.L)];
    }
}
```

Ngày nay, thuật toán này được gọi là thủ thuật Arpa. Thuật toán được đặt theo tên AmirReza Poorakhavan, người độc lập phát hiện và phổ biến kỹ thuật này, dù thuật toán đã tồn tại trước đó.

### LCA ngoại tuyến (tổ tiên chung thấp nhất trong cây) trong $O(\alpha(n))$ trung bình {data-toc-label="LCA ngoại tuyến"}

Thuật toán tìm LCA được trình bày trong bài [Tổ tiên chung thấp nhất — thuật toán ngoại tuyến của Tarjan](../graph/lca_tarjan.md). Thuật toán này có ưu điểm hơn các thuật toán tìm LCA khác nhờ tính đơn giản, đặc biệt khi so với thuật toán tối ưu như [Farach-Colton và Bender](../graph/lca_farachcoltonbender.md).

### Lưu DSU tường minh dưới dạng danh sách tập / Ứng dụng khi gộp các cấu trúc dữ liệu

Một cách khác để lưu DSU là biểu diễn mỗi tập bằng một **danh sách tường minh các phần tử**. Đồng thời, mỗi phần tử lưu tham chiếu đến đại diện của tập chứa nó.

Thoạt nhìn, đây có vẻ là cấu trúc dữ liệu kém hiệu quả: khi gộp hai tập, ta phải nối một danh sách vào cuối danh sách kia và cập nhật đại diện cho mọi phần tử trong một danh sách.

Tuy nhiên, dùng **heuristic theo trọng số** (tương tự gộp theo kích thước) có thể giảm đáng kể độ phức tạp tiệm cận: thực hiện $m$ truy vấn trên $n$ phần tử mất $O(m + n \log n)$.

Heuristic theo trọng số nghĩa là luôn **thêm tập nhỏ hơn vào tập lớn hơn**. Trong `union_sets`, việc thêm một tập vào tập kia khá đơn giản và mất thời gian tỷ lệ với kích thước tập được thêm. Với cách lưu này, thao tác `find_set` tìm thủ lĩnh mất $O(1)$.

Ta chứng minh độ phức tạp $O(m + n \log n)$ khi thực hiện $m$ truy vấn. Cố định một phần tử bất kỳ $x$ và đếm số lần nó bị xử lý trong thao tác gộp `union_sets`. Lần đầu $x$ được xử lý, kích thước tập mới ít nhất bằng $2$. Lần thứ hai, tập kết quả có kích thước ít nhất bằng $4$, vì tập nhỏ hơn được thêm vào tập lớn hơn. Cứ tiếp tục như vậy, nên $x$ chỉ có thể được chuyển trong nhiều nhất $\log n$ thao tác gộp. Cộng trên mọi đỉnh, ta được $O(n \log n)$, cộng thêm $O(1)$ cho mỗi truy vấn.

Cài đặt:

```cpp
vector<int> lst[MAXN];
int parent[MAXN];

void make_set(int v) {
    lst[v] = vector<int>(1, v);
    parent[v] = v;
}

int find_set(int v) {
    return parent[v];
}

void union_sets(int a, int b) {
    a = find_set(a);
    b = find_set(b);
    if (a != b) {
        if (lst[a].size() < lst[b].size())
            swap(a, b);
        while (!lst[b].empty()) {
            int v = lst[b].back();
            lst[b].pop_back();
            parent[v] = a;
            lst[a].push_back (v);
        }
    }
}
```

Ý tưởng thêm phần nhỏ hơn vào phần lớn hơn còn được dùng trong nhiều lời giải không liên quan đến DSU.

Chẳng hạn, xét bài toán sau: cho một cây, mỗi lá được gán một số (các lá khác nhau có thể mang cùng số). Với mỗi nút, cần tính số lượng giá trị phân biệt trong cây con của nút đó.

Có thể áp dụng cùng ý tưởng: cài đặt [DFS](../graph/depth-first-search.md) trả về con trỏ đến một tập số nguyên — danh sách các số trong cây con. Để tính đáp án cho nút hiện tại (nếu nút đó không phải lá), gọi DFS cho mọi nút con rồi gộp các tập nhận được. Kích thước tập kết quả chính là đáp án cho nút hiện tại.

Để gộp nhiều tập hiệu quả, ta thêm các tập nhỏ hơn vào tập lớn hơn. Kết quả là lời giải $O(n \log^2 n)$, nhưng cần cẩn trọng khi chứng minh như sau. Ta dễ nghĩ rằng mỗi số chỉ được thêm vào tập $O(\log n)$ lần vì kích thước tập chứa nó tăng gấp đôi sau mỗi lần chuyển. Nhưng lập luận này không đúng khi tập lưu các **giá trị phân biệt**: gộp tập kích thước $k$ vào tập lớn hơn có thể không làm tăng kích thước kết quả, nên không có gì tăng gấp đôi.

Thay vào đó, ta có thể đếm số *lần thử chèn*, vì phần tử trùng lặp vẫn cần được tra cứu. Tập của một cây con có không quá số phần tử bằng số đỉnh của cây con; chi phí gộp vào nút con có nhiều giá trị phân biệt nhất không lớn hơn chi phí gộp vào nút con có cây con lớn nhất. Với quy tắc đó, lập luận tăng gấp đôi vẫn đúng nếu xét các đỉnh thay vì các giá trị: một đỉnh nằm trong cây con nhỏ hơn nhiều nhất $O(\log n)$ lần, vì cây con sau khi gộp có kích thước ít nhất gấp đôi cây con nhỏ hơn. Do đó, có $O(n \log n)$ lần thử chèn, mỗi lần tốn $O(\log n)$ trong một `set`.

### Lưu DSU bằng cách duy trì cấu trúc cây rõ ràng / Tìm cầu trực tuyến trong $O(\alpha(n))$ trung bình {data-toc-label="Duy trì cấu trúc cây rõ ràng / Tìm cầu trực tuyến"}

Một trong những ứng dụng mạnh nhất của DSU là cho phép lưu cây ở cả dạng **đã nén và chưa nén**. Dạng đã nén dùng để gộp cây và kiểm tra hai đỉnh có nằm trong cùng cây hay không; dạng chưa nén có thể dùng, chẳng hạn, để tìm đường đi giữa hai đỉnh hoặc duyệt cấu trúc cây theo cách khác.

Về mặt cài đặt, ngoài mảng cha đã nén `parent[]`, ta cần lưu mảng cha chưa nén `real_parent[]`. Việc duy trì mảng bổ sung này không làm tăng độ phức tạp: chỉ một phần tử trong mảng thay đổi khi gộp hai cây.

Mặt khác, trong thực tế, ta thường cần nối hai cây bằng một cạnh được chỉ định, chứ không phải bằng hai nút gốc. Vì vậy, ta buộc phải đổi gốc một cây (đặt hai đầu của cạnh làm gốc mới của cây).

Thoạt nhìn, việc đổi gốc có vẻ rất tốn kém và làm độ phức tạp tăng đáng kể. Thật vậy, để đặt đỉnh $v$ làm gốc, ta phải đi từ đỉnh đó đến gốc cũ và đổi hướng trong `parent[]` cùng `real_parent[]` cho mọi nút trên đường đi.

Tuy nhiên, chi phí không quá lớn: ta chỉ cần đổi gốc cây nhỏ hơn, tương tự ý tưởng ở các phần trước, và đạt $O(\log n)$ trung bình.

Có thể xem thêm chi tiết, bao gồm chứng minh độ phức tạp, trong bài [Tìm cầu trực tuyến](../graph/bridge-searching-online.md).

## Nhìn lại lịch sử

Cấu trúc dữ liệu DSU đã được biết đến từ lâu.

Cách biểu diễn cấu trúc dưới dạng **rừng các cây** này dường như được Galler và Fisher mô tả lần đầu vào năm 1964 (Galler, Fisher, “An Improved Equivalence Algorithm”), nhưng việc phân tích đầy đủ độ phức tạp thời gian chỉ được thực hiện muộn hơn nhiều.

Các phép tối ưu nén đường đi và gộp theo thứ hạng được phát triển bởi McIlroy và Morris; Tritter cũng phát triển chúng một cách độc lập.

Năm 1973, Hopcroft và Ullman chứng minh độ phức tạp thời gian $O(\log^\star n)$ (Hopcroft, Ullman, “Set-merging algorithms”). Ở đây, $\log^\star$ là **logarit lặp** — một hàm tăng chậm nhưng vẫn tăng nhanh hơn hàm Ackermann nghịch đảo.

Đánh giá $O(\alpha(n))$ lần đầu được đưa ra vào năm 1975 (Tarjan, “Efficiency of a Good But Not Linear Set Union Algorithm”). Sau đó, năm 1985, ông cùng Leeuwen công bố nhiều phân tích độ phức tạp cho các heuristic thứ hạng và cách nén đường đi khác nhau (Tarjan, Leeuwen, “Worst-case Analysis of Set Union Algorithms”).

Cuối cùng, năm 1989, Fredman và Sachs chứng minh rằng trong mô hình tính toán được chấp nhận, **mọi** thuật toán giải bài toán hợp nhất tập rời nhau đều cần ít nhất $O(\alpha(n))$ thời gian trung bình (Fredman, Saks, “The cell probe complexity of dynamic data structures”).

## Bài tập

* [TIMUS - Anansi's Cobweb](http://acm.timus.ru/problem.aspx?space=1&num=1671)
* [Codeforces - Roads not only in Berland](http://codeforces.com/contest/25/problem/D)
* [TIMUS - Parity](http://acm.timus.ru/problem.aspx?space=1&num=1003)
* [SPOJ - Strange Food Chain](http://www.spoj.com/problems/CHAIN/)
* [SPOJ - COLORFUL ARRAY](https://www.spoj.com/problems/CLFLARR/)
* [SPOJ - Consecutive Letters](https://www.spoj.com/problems/CONSEC/)
* [Toph - Unbelievable Array](https://toph.co/p/unbelievable-array)
* [HackerEarth - Lexicographically minimal string](https://www.hackerearth.com/practice/data-structures/disjoint-data-strutures/basics-of-disjoint-data-structures/practice-problems/algorithm/lexicographically-minimal-string-6edc1406/description/)
* [HackerEarth - Fight in Ninja World](https://www.hackerearth.com/practice/algorithms/graphs/breadth-first-search/practice-problems/algorithm/containers-of-choclates-1/)
