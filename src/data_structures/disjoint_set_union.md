---
tags:
  - Translated
e_maxx_link: dsu
---

# Các tập rời nhau { #disjoint-set-union }

Bài này thảo luận cấu trúc dữ liệu **Các tập rời nhau** (Disjoint Set Union) hay **DSU**.
Thường nó cũng được gọi là **Union Find** vì hai thao tác chính của nó.

Cấu trúc dữ liệu này cung cấp các khả năng sau.
Ta được cho nhiều phần tử, mỗi phần tử là một tập riêng.
Một DSU sẽ có thao tác kết hợp bất kỳ hai tập, và có thể cho biết một phần tử cụ thể nằm trong tập nào.
Phiên bản cổ điển còn giới thiệu thao tác thứ ba, nó có thể tạo một tập từ một phần tử mới.

Như vậy giao diện cơ bản của cấu trúc dữ liệu này chỉ gồm ba thao tác:

- `make_set(v)` - tạo một tập mới gồm phần tử mới `v`
- `union_sets(a, b)` - gộp hai tập được chỉ định (tập chứa phần tử `a` và tập chứa phần tử `b`)
- `find_set(v)` - trả về đại diện (còn gọi là leader) của tập chứa phần tử `v`.
Đại diện này là một phần tử của tập tương ứng.
Nó được chọn trong mỗi tập bởi chính cấu trúc dữ liệu (và có thể thay đổi theo thời gian, cụ thể sau các lời gọi `union_sets`).
Đại diện này có thể dùng để kiểm tra hai phần tử có thuộc cùng một tập hay không.
`a` và `b` đúng là cùng một tập nếu `find_set(a) == find_set(b)`.
Ngược lại chúng ở các tập khác nhau.

Như mô tả chi tiết hơn sau, cấu trúc dữ liệu cho phép thực hiện mỗi thao tác này trong thời gian gần như $O(1)$ trung bình.

Cũng trong một mục con, một cấu trúc thay thế của DSU được giải thích, đạt độ phức tạp trung bình chậm hơn $O(\log n)$, nhưng có thể mạnh hơn cấu trúc DSU thông thường.

## Xây dựng cấu trúc dữ liệu hiệu quả { #build-an-efficient-data-structure }

Ta sẽ lưu các tập dưới dạng **cây**: mỗi cây tương ứng với một tập.
Và gốc của cây sẽ là đại diện/leader của tập.

Trong hình sau bạn có thể thấy cách biểu diễn các cây như vậy.

![Hình ví dụ biểu diễn tập bằng cây](DSU_example.png)

Ban đầu, mỗi phần tử bắt đầu như một tập đơn, do đó mỗi đỉnh là cây của chính nó.
Sau đó ta gộp tập chứa phần tử 1 và tập chứa phần tử 2.
Sau đó ta gộp tập chứa phần tử 3 và tập chứa phần tử 4.
Và ở bước cuối, ta gộp tập chứa phần tử 1 và tập chứa phần tử 3.

Với cài đặt điều này có nghĩa ta sẽ phải duy trì một mảng `parent` lưu tham chiếu đến tổ tiên trực tiếp của nó trong cây.

### Cài đặt trực tiếp { #naive-implementation }

Ta đã có thể viết cài đặt đầu tiên của cấu trúc dữ liệu Các tập rời nhau.
Nó sẽ khá không hiệu quả lúc đầu, nhưng sau đó ta có thể cải thiện bằng hai tối ưu, để mỗi lời gọi hàm mất gần như thời gian hằng số.

Như đã nói, mọi thông tin về các tập phần tử sẽ được giữ trong mảng `parent`.

Để tạo một tập mới (thao tác `make_set(v)`), ta đơn giản tạo một cây có gốc tại đỉnh `v`, nghĩa là nó là tổ tiên của chính nó.

Để gộp hai tập (thao tác `union_sets(a, b)`), trước tiên ta tìm đại diện của tập chứa `a`, và đại diện của tập chứa `b`.
Nếu các đại diện giống nhau, thì ta không cần làm gì, các tập đã được gộp.
Ngược lại, ta có thể đơn giản chỉ định một trong các đại diện là cha của đại diện kia - từ đó gộp hai cây.

Cuối cùng cài đặt hàm tìm đại diện (thao tác `find_set(v)`):
ta đơn giản leo lên các tổ tiên của đỉnh `v` cho đến khi đến gốc, tức là một đỉnh sao cho tham chiếu đến tổ tiên dẫn về chính nó.
Thao tác này dễ dàng cài đặt đệ quy.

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

Tuy nhiên cài đặt này không hiệu quả.
Dễ dàng xây dựng một ví dụ sao cho các cây suy biến thành các chuỗi dài.
Trong trường hợp đó mỗi lời gọi `find_set(v)` có thể mất thời gian $O(n)$.

Điều này còn xa độ phức tạp ta muốn có (gần thời gian hằng số).
Do đó ta sẽ xét hai tối ưu cho phép tăng tốc đáng kể công việc.

### Tối ưu nén đường { #path-compression-optimization }

Tối ưu này được thiết kế để tăng tốc `find_set`.

Nếu ta gọi `find_set(v)` cho một đỉnh `v` nào đó, thực ra ta tìm đại diện `p` cho mọi đỉnh ta ghé thăm trên đường từ `v` đến đại diện thực sự `p`.
Mẹo là làm cho các đường của mọi nút đó ngắn hơn, bằng cách đặt cha của mỗi đỉnh đã ghé trực tiếp thành `p`.

Bạn có thể thấy thao tác trong hình sau.
Bên trái là một cây, và bên phải là cây đã nén sau khi gọi `find_set(7)`, rút ngắn các đường cho các nút đã ghé 7, 5, 3 và 2.

![Nén đường của lời gọi find_set(7)](DSU_path_compression.png)

Cài đặt mới của `find_set` như sau:

```cpp
int find_set(int v) {
    if (v == parent[v])
        return v;
    return parent[v] = find_set(parent[v]);
}
```

Cài đặt đơn giản thực hiện đúng ý định:
trước tiên tìm đại diện của tập (đỉnh gốc), rồi trong quá trình giải stack các nút đã ghé được gắn trực tiếp vào đại diện.

Sửa đổi đơn giản này của thao tác đã đạt độ phức tạp thời gian $O(\log n)$ mỗi lời gọi trung bình (ở đây không chứng minh).
Có một sửa đổi thứ hai, sẽ làm nó còn nhanh hơn.

### Gộp theo kích thước / hạng { #union-by-size-rank }
Trong tối ưu này ta sẽ thay đổi thao tác `union_set`.
Cụ thể, ta sẽ thay đổi cây nào được gắn vào cây kia.
Trong cài đặt trực tiếp cây thứ hai luôn được gắn vào cây thứ nhất.
Trong thực tế điều đó có thể dẫn đến các cây chứa các chuỗi độ dài $O(n)$.
Với tối ưu này ta sẽ tránh điều đó bằng cách chọn rất cẩn thận cây nào được gắn.

Có nhiều heuristic có thể dùng.
Phổ biến nhất là hai cách sau:
Trong cách thứ nhất ta dùng kích thước của các cây làm hạng, và trong cách thứ hai ta dùng độ sâu của cây (chính xác hơn, cận trên của độ sâu cây, vì độ sâu sẽ nhỏ đi khi áp dụng nén đường).

Trong cả hai cách bản chất của tối ưu là giống nhau: ta gắn cây có hạng thấp hơn vào cây có hạng cao hơn.

Đây là cài đặt gộp theo kích thước:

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

Và đây là cài đặt gộp theo hạng dựa trên độ sâu của các cây:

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
Cả hai tối ưu tương đương về độ phức tạp thời gian và không gian. Nên trong thực tế bạn có thể dùng cái nào cũng được.

### Độ phức tạp thời gian { #time-complexity }

Như đã đề cập trước, nếu ta kết hợp cả hai tối ưu - nén đường với gộp theo kích thước / hạng - ta sẽ đạt các truy vấn gần thời gian hằng số.
Hóa ra độ phức tạp thời gian khấu hao cuối cùng là $O(\alpha(n))$, trong đó $\alpha(n)$ là hàm Ackermann nghịch đảo, tăng rất chậm.
Thực tế nó tăng chậm đến mức không vượt quá $4$ với mọi $n$ hợp lý (xấp xỉ $n < 10^{600}$).

Độ phức tạp khấu hao là tổng thời gian mỗi thao tác, đánh giá trên một dãy nhiều thao tác.
Ý tưởng là đảm bảo tổng thời gian của toàn bộ dãy, đồng thời cho phép các thao tác đơn lẻ chậm hơn nhiều so với thời gian khấu hao.
Ví dụ trong trường hợp của ta một lời gọi đơn có thể mất $O(\log n)$ trong trường hợp xấu nhất, nhưng nếu ta làm $m$ lời gọi liên tiếp ta sẽ có thời gian trung bình $O(\alpha(n))$.

Ta cũng sẽ không trình bày chứng minh cho độ phức tạp thời gian này, vì nó khá dài và phức tạp.

Cũng đáng nhắc rằng DSU với gộp theo kích thước / hạng, nhưng không có nén đường hoạt động trong thời gian $O(\log n)$ mỗi truy vấn.

### Liên kết theo chỉ số / liên kết tung đồng xu { #linking-by-index-coin-flip-linking }

Cả gộp theo hạng và gộp theo kích thước đều yêu cầu lưu dữ liệu bổ sung cho mỗi tập, và duy trì các giá trị này trong mỗi thao tác gộp.
Cũng tồn tại một thuật toán ngẫu nhiên, đơn giản hóa thao tác gộp một chút: liên kết theo chỉ số.

Ta gán mỗi tập một giá trị ngẫu nhiên gọi là chỉ số, và ta gắn tập có chỉ số nhỏ hơn vào tập có chỉ số lớn hơn.
Có khả năng một tập lớn hơn sẽ có chỉ số lớn hơn tập nhỏ hơn, do đó thao tác này liên quan chặt chẽ với gộp theo kích thước.
Thực tế có thể chứng minh rằng thao tác này có cùng độ phức tạp thời gian như gộp theo kích thước.
Tuy nhiên trong thực tế nó hơi chậm hơn gộp theo kích thước.

Bạn có thể tìm chứng minh độ phức tạp và thậm chí nhiều kỹ thuật gộp hơn [ở đây](http://www.cis.upenn.edu/~sanjeev/papers/soda14_disjoint_set_union.pdf).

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

Một quan niệm sai phổ biến là chỉ tung đồng xu để quyết định gắn tập nào vào tập kia có cùng độ phức tạp.
Tuy nhiên điều đó không đúng.
Bài báo liên kết ở trên phỏng đoán rằng liên kết tung đồng xu kết hợp với nén đường có độ phức tạp $\Omega\left(n \frac{\log n}{\log \log n}\right)$.
Và trong các benchmark nó hoạt động kém hơn nhiều so với gộp theo kích thước/hạng hoặc liên kết theo chỉ số.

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

## Ứng dụng và các cải tiến khác { #applications-and-various-improvements }

Trong mục này ta xét một số ứng dụng của cấu trúc dữ liệu, cả các dùng trực tiếp và một số cải tiến cho cấu trúc dữ liệu.

### Thành phần liên thông trong đồ thị { #connected-components-in-a-graph }

Đây là một trong những ứng dụng hiển nhiên của DSU.

Về mặt hình thức bài toán được định nghĩa như sau:
Ban đầu ta có một đồ thị rỗng.
Ta phải thêm các đỉnh và các cạnh vô hướng, và trả lời các truy vấn dạng $(a, b)$ - "các đỉnh $a$ và $b$ có ở cùng một thành phần liên thông của đồ thị không?"

Ở đây ta có thể áp dụng trực tiếp cấu trúc dữ liệu, và nhận được lời giải xử lý việc thêm một đỉnh hoặc một cạnh và một truy vấn trong thời gian gần hằng số trung bình.

Ứng dụng này khá quan trọng, vì gần như cùng bài toán xuất hiện trong [thuật toán Kruskal để tìm cây khung nhỏ nhất](../graph/mst_kruskal.md).
Dùng DSU ta có thể [cải thiện](../graph/mst_kruskal_with_dsu.md) độ phức tạp $O(m \log n + n^2)$ thành $O(m \log n)$.

### Tìm thành phần liên thông trong một ảnh { #search-for-connected-components-in-an-image }

Một trong những ứng dụng của DSU là bài toán sau:
có một ảnh $n \times m$ pixel.
Ban đầu tất cả là trắng, nhưng sau đó một vài pixel đen được vẽ.
Bạn muốn xác định kích thước của mỗi thành phần liên thông trắng trong ảnh cuối cùng.

Với lời giải ta đơn giản duyệt mọi pixel trắng trong ảnh, với mỗi ô duyệt bốn ô láng giềng, và nếu ô láng giềng trắng thì gọi `union_sets`.
Như vậy ta sẽ có một DSU với $n m$ nút tương ứng với các pixel ảnh.
Các cây kết quả trong DSU là các thành phần liên thông mong muốn.

Bài toán cũng có thể giải bằng [DFS](../graph/depth-first-search.md) hoặc [BFS](../graph/breadth-first-search.md), nhưng phương pháp mô tả ở đây có một ưu điểm:
nó có thể xử lý ma trận theo từng hàng (tức là để xử lý một hàng ta chỉ cần hàng trước và hàng hiện tại, và chỉ cần một DSU xây cho các phần tử của một hàng) trong bộ nhớ $O(\min(n, m))$.

### Lưu thông tin bổ sung cho mỗi tập { #store-additional-information-for-each-set }

DSU cho phép bạn dễ dàng lưu thông tin bổ sung trong các tập.

Một ví dụ đơn giản là kích thước của các tập:
việc lưu kích thước đã được mô tả trong mục Gộp theo kích thước (thông tin được lưu bởi đại diện hiện tại của tập).

Cùng cách - bằng cách lưu ở các nút đại diện - bạn cũng có thể lưu bất kỳ thông tin nào khác về các tập.

### Nén các bước nhảy dọc một đoạn / Tô màu các đoạn con ngoại tuyến { #compress-jumps-along-a-segment-painting-subarrays-offline }

Một ứng dụng phổ biến của DSU là sau:
Có một tập các đỉnh, và mỗi đỉnh có một cạnh đi ra đến một đỉnh khác.
Với DSU bạn có thể tìm điểm cuối, đến đó sau khi đi theo mọi cạnh từ một điểm bắt đầu cho trước, trong thời gian gần hằng số.

Một ví dụ tốt của ứng dụng này là **bài toán tô màu các đoạn con**.
Ta có một đoạn độ dài $L$, mỗi phần tử ban đầu có màu 0.
Ta phải tô lại đoạn con $[l, r]$ bằng màu $c$ cho mỗi truy vấn $(l, r, c)$.
Cuối cùng ta muốn tìm màu cuối cùng của mỗi ô.
Ta giả định biết trước mọi truy vấn, tức là bài toán ngoại tuyến (offline).

Với lời giải ta có thể tạo một DSU, mà với mỗi ô lưu một liên kết đến ô chưa tô tiếp theo.
Như vậy ban đầu mỗi ô trỏ về chính nó.
Sau khi tô một yêu cầu tô lại của một đoạn, mọi ô từ đoạn đó sẽ trỏ đến ô sau đoạn.

Bây giờ để giải bài toán này, ta xét các truy vấn **theo thứ tự ngược**: từ cuối đến đầu.
Như vậy khi ta thực hiện một truy vấn, ta chỉ phải tô đúng các ô chưa tô trong đoạn con $[l, r]$.
Mọi ô khác đã chứa màu cuối cùng của chúng.
Để duyệt nhanh mọi ô chưa tô, ta dùng DSU.
Ta tìm ô chưa tô trái nhất bên trong một đoạn, tô lại nó, và với con trỏ ta di chuyển đến ô trống tiếp theo bên phải.

Ở đây ta có thể dùng DSU với nén đường, nhưng không thể dùng gộp theo hạng / kích thước (vì quan trọng ai trở thành leader sau khi gộp).
Do đó độ phức tạp sẽ là $O(\log n)$ mỗi gộp (cũng khá nhanh).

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

Có một tối ưu:
Ta có thể dùng gộp theo hạng / kích thước, nếu ta lưu ô chưa tô tiếp theo trong một mảng bổ sung `end[]`.
Khi đó ta có thể gộp hai tập thành một theo heuristic của chúng, và ta nhận được lời giải trong $O(\alpha(n))$.

### Hỗ trợ khoảng cách đến đại diện { #support-distances-up-to-representative }

Đôi khi trong các ứng dụng cụ thể của DSU bạn cần duy trì khoảng cách giữa một đỉnh và đại diện của tập của nó (tức là độ dài đường trong cây từ nút hiện tại đến gốc của cây).

Nếu ta không dùng nén đường, khoảng cách chỉ là số lần gọi đệ quy.
Nhưng điều này sẽ không hiệu quả.

Tuy nhiên có thể thực hiện nén đường, nếu ta lưu **khoảng cách đến cha** như thông tin bổ sung cho mỗi nút.

Trong cài đặt thuận tiện dùng một mảng các cặp cho `parent[]` và hàm `find_set` bây giờ trả về hai số: đại diện của tập, và khoảng cách đến nó.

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

### Hỗ trợ tính chẵn lẻ của độ dài đường / Kiểm tra tính hai phía trực tuyến { #support-the-parity-of-the-path-length-checking-bipartiteness-online }

Cùng cách như tính độ dài đường đến leader, có thể duy trì tính chẵn lẻ của độ dài đường trước đó.
Tại sao ứng dụng này ở một đoạn riêng?

Yêu cầu bất thường lưu tính chẵn lẻ của đường xuất hiện trong bài toán sau:
ban đầu ta được cho một đồ thị rỗng, có thể thêm các cạnh, và ta phải trả lời các truy vấn dạng "thành phần liên thông chứa đỉnh này có **hai phía** không?".

Để giải bài toán này, ta tạo một DSU để lưu các thành phần và lưu tính chẵn lẻ của đường đến đại diện cho mỗi đỉnh.
Như vậy ta có thể kiểm tra nhanh liệu thêm một cạnh có dẫn đến vi phạm tính hai phía hay không:
cụ thể nếu các đầu của cạnh nằm trong cùng một thành phần liên thông và có cùng tính chẵn lẻ độ dài đến leader, thì thêm cạnh này sẽ tạo một chu trình độ dài lẻ, và thành phần sẽ mất tính chất hai phía.

Khó khăn duy nhất ta đối mặt là tính tính chẵn lẻ trong phương thức `union_find`.

Nếu ta thêm một cạnh $(a, b)$ nối hai thành phần liên thông thành một, thì khi gắn một cây vào cây khác ta cần điều chỉnh tính chẵn lẻ.

Hãy suy ra một công thức, tính tính chẵn lẻ được gán cho leader của tập sẽ được gắn vào tập khác.
Gọi $x$ là tính chẵn lẻ của độ dài đường từ đỉnh $a$ đến leader $A$ của nó, và $y$ là tính chẵn lẻ của độ dài đường từ đỉnh $b$ đến leader $B$ của nó, và $t$ tính chẵn lẻ mong muốn ta phải gán cho $B$ sau khi gộp.
Đường gồm ba phần:
từ $B$ đến $b$, từ $b$ đến $a$, được nối bởi một cạnh và do đó có tính chẵn lẻ $1$, và từ $a$ đến $A$.
Do đó ta nhận công thức ($\oplus$ biểu thị phép XOR):

$$t = x \oplus y \oplus 1$$

Như vậy bất kể ta thực hiện bao nhiêu lần nối, tính chẵn lẻ của các cạnh được mang từ một leader sang leader khác.

Ta đưa cài đặt của DSU hỗ trợ tính chẵn lẻ. Như trong mục trước ta dùng một cặp để lưu tổ tiên và tính chẵn lẻ. Ngoài ra với mỗi tập ta lưu trong mảng `bipartite[]` liệu nó còn hai phía hay không.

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

### RMQ ngoại tuyến (truy vấn cực tiểu trên đoạn) trong $O(\alpha(n))$ trung bình / Mẹo của Arpa { #arpa data-toc-label="Offline RMQ / Arpa's trick"}

Ta được cho một mảng `a[]` và phải tính một số cực tiểu trong các đoạn cho trước của mảng.

Ý tưởng giải bài toán này bằng DSU như sau:
Ta sẽ duyệt mảng và khi ở phần tử thứ `i` ta sẽ trả lời mọi truy vấn `(L, R)` với `R == i`.
Để làm hiệu quả ta sẽ giữ một DSU dùng các phần tử đầu tiên `i` với cấu trúc sau: cha của một phần tử là phần tử nhỏ hơn tiếp theo bên phải nó.
Sau đó dùng cấu trúc này đáp án của một truy vấn sẽ là `a[find_set(L)]`, số nhỏ nhất bên phải của `L`.

Cách tiếp cận này rõ ràng chỉ hoạt động ngoại tuyến, tức là nếu ta biết trước mọi truy vấn.

Dễ thấy ta có thể áp dụng nén đường.
Và ta cũng có thể dùng Gộp theo hạng, nếu ta lưu leader thực sự trong một mảng riêng.

```cpp
struct Query {
    int L, R, idx;
};

vector<int> answer;
vector<vector<Query>> container;
```

`container[i]` chứa mọi truy vấn với `R == i`.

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

Ngày nay thuật toán này được biết đến như mẹo của Arpa.
Nó được đặt tên theo AmirReza Poorakhavan, người độc lập khám phá và phổ biến kỹ thuật này.
Mặc dù thuật toán này đã tồn tại trước khám phá của ông.

### LCA ngoại tuyến (tổ tiên chung gần nhất trong một cây) trong $O(\alpha(n))$ trung bình { #offline-lca-lowest-common-ancestor-in-a-tree-in-oalphan-on-average data-toc-label="Offline LCA" }

Thuật toán tìm LCA được thảo luận trong bài [Tổ tiên chung gần nhất - thuật toán ngoại tuyến của Tarjan](../graph/lca_tarjan.md).
Thuật toán này so sánh thuận lợi với các thuật toán khác để tìm LCA nhờ tính đơn giản của nó (đặc biệt so với một thuật toán tối ưu như cái từ [Farach-Colton và Bender](../graph/lca_farachcoltonbender.md)).

### Lưu DSU tường minh trong danh sách tập / Ứng dụng của ý tưởng này khi gộp các cấu trúc dữ liệu khác nhau { #storing-the-dsu-explicitly-in-a-set-list-applications-of-this-idea-when-merging-various-data-structures }

Một trong những cách thay thế lưu DSU là bảo toàn mỗi tập dưới dạng một **danh sách tường minh các phần tử của nó**.
Đồng thời mỗi phần tử cũng lưu tham chiếu đến đại diện của tập của nó.

Thoạt nhìn điều này trông như một cấu trúc dữ liệu không hiệu quả:
bằng cách gộp hai tập ta sẽ phải thêm một danh sách vào cuối danh sách khác và phải cập nhật leadership trong mọi phần tử của một trong các danh sách.

Tuy nhiên hóa ra, việc dùng một **heuristic trọng số** (tương tự Gộp theo kích thước) có thể giảm đáng kể độ phức tạp tiệm cận:
$O(m + n \log n)$ để thực hiện $m$ truy vấn trên $n$ phần tử.

Dưới heuristic trọng số ta hiểu rằng ta sẽ luôn **thêm tập nhỏ hơn trong hai tập vào tập lớn hơn**.
Thêm một tập vào tập khác dễ cài đặt trong `union_sets` và sẽ mất thời gian tỷ lệ với kích thước của tập được thêm.
Và tìm leader trong `find_set` sẽ mất $O(1)$ với cách lưu này.

Hãy chứng minh **độ phức tạp thời gian** $O(m + n \log n)$ cho việc thực hiện $m$ truy vấn.
Ta sẽ cố định một phần tử tùy ý $x$ và đếm nó bị chạm bao nhiêu lần trong thao tác gộp `union_sets`.
Khi phần tử $x$ bị chạm lần đầu, kích thước của tập mới sẽ ít nhất $2$.
Khi nó bị chạm lần thứ hai, tập kết quả sẽ có kích thước ít nhất $4$, vì tập nhỏ hơn được thêm vào tập lớn hơn.
Và cứ thế.
Điều này có nghĩa $x$ chỉ có thể được di chuyển trong nhiều nhất $\log n$ thao tác gộp.
Như vậy tổng trên mọi đỉnh cho $O(n \log n)$ cộng $O(1)$ cho mỗi yêu cầu.

Đây là một cài đặt:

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

Ý tưởng thêm phần nhỏ hơn vào phần lớn hơn này cũng có thể dùng trong rất nhiều lời giải không liên quan đến DSU.

Ví dụ xét **bài toán** sau:
ta được cho một cây, mỗi lá có một số được gán (cùng một số có thể xuất hiện nhiều lần trên các lá khác nhau).
Ta muốn tính số các số khác nhau trong cây con cho mọi nút của cây.

Áp dụng cùng ý tưởng vào bài toán này có thể nhận được lời giải sau:
ta có thể cài đặt một [DFS](../graph/depth-first-search.md), sẽ trả về một con trỏ đến một tập các số nguyên - danh sách các số trong cây con đó.
Sau đó để lấy đáp án cho nút hiện tại (trừ khi tất nhiên nó là lá), ta gọi DFS cho mọi con của nút đó, và gộp mọi tập nhận được lại với nhau.
Kích thước của tập kết quả sẽ là đáp án cho nút hiện tại.
Để gộp hiệu quả nhiều tập ta chỉ áp dụng công thức đã mô tả ở trên:
ta gộp các tập bằng cách đơn giản thêm các tập nhỏ hơn vào các tập lớn hơn.
Cuối cùng ta nhận được một lời giải $O(n \log^2 n)$, mặc dù biện minh thông thường cần cẩn thận ở đây.
Thật hấp dẫn khi nói rằng một số được thêm vào một tập chỉ $O(\log n)$ lần vì tập giữ nó nhân đôi mỗi lần di chuyển, nhưng điều đó không đúng khi các tập giữ các số **khác biệt**: gộp một tập kích thước $k$ vào một tập lớn hơn có thể để lại kết quả không lớn hơn nó đã là, nên không có gì nhân đôi.
Thay vào đó ta có thể đếm số lần *thử* chèn, vì một bản sao vẫn tốn một lần tra cứu.
Một tập của cây con có nhiều nhất số phần tử bằng số đỉnh của cây con, và gộp vào con có nhiều số khác biệt nhất tốn không nhiều hơn gộp vào con có cây con lớn nhất.
Với quy tắc đó lập luận nhân đôi vẫn đúng, áp dụng cho các đỉnh chứ không phải các giá trị: một đỉnh nằm trong cây con nhỏ hơn nhiều nhất $O(\log n)$ lần, vì cây con kết hợp ít nhất gấp đôi cây con nhỏ hơn.
Điều đó cho $O(n \log n)$ lần chèn, mỗi lần tốn $O(\log n)$ trong một `set`.

### Lưu DSU bằng cách duy trì cấu trúc cây rõ ràng / Tìm cầu trực tuyến trong $O(\alpha(n))$ trung bình { #storing-the-dsu-by-maintaining-a-clear-tree-structure-online-bridge-finding-in-oalphan-on-average data-toc-label="Storing the DSU by maintaining a clear tree structure / Online bridge finding" }

Một trong những ứng dụng mạnh nhất của DSU là nó cho phép bạn lưu cả dưới dạng **cây nén và không nén**.
Dạng nén có thể dùng để gộp các cây và để kiểm tra hai đỉnh có ở cùng một cây không, và dạng không nén có thể dùng - ví dụ - để tìm đường giữa hai đỉnh cho trước, hoặc các duyệt khác của cấu trúc cây.

Trong cài đặt điều này có nghĩa ngoài mảng tổ tiên nén `parent[]` ta sẽ cần giữ mảng các tổ tiên không nén `real_parent[]`.
Hiển nhiên việc duy trì mảng bổ sung này sẽ không làm xấu đi độ phức tạp:
các thay đổi trong nó chỉ xảy ra khi ta gộp hai cây, và chỉ ở một phần tử.

Mặt khác khi áp dụng trong thực tế, ta thường cần nối các cây bằng một cạnh được chỉ định khác với việc dùng hai nút gốc.
Điều này có nghĩa ta không còn lựa chọn nào khác ngoài việc re-root một trong các cây (làm các đầu của cạnh thành gốc mới của cây).

Thoạt nhìn có vẻ việc re-root này rất tốn kém và sẽ làm xấu đi độ phức tạp thời gian rất nhiều.
Thật vậy, để root một cây tại đỉnh $v$ ta phải đi từ đỉnh đến gốc cũ và đổi hướng trong `parent[]` và `real_parent[]` cho mọi nút trên đường đó.

Tuy nhiên trong thực tế không tệ đến vậy, ta chỉ có thể re-root cây nhỏ hơn trong hai cây tương tự các ý tưởng trong các mục trước, và nhận $O(\log n)$ trung bình.

Chi tiết hơn (bao gồm chứng minh độ phức tạp thời gian) có thể tìm trong bài [Tìm cầu trực tuyến](../graph/bridge-searching-online.md).

## Nhìn lại lịch sử { #historical-retrospective }

Cấu trúc dữ liệu DSU đã được biết đến từ lâu.

Cách lưu cấu trúc này dưới dạng **rừng các cây** dường như được mô tả lần đầu bởi Galler và Fisher năm 1964 (Galler, Fisher, "An Improved Equivalence Algorithm"), tuy nhiên phân tích đầy đủ độ phức tạp thời gian được tiến hành muộn hơn nhiều.

Các tối ưu nén đường và Gộp theo hạng đã được phát triển bởi McIlroy và Morris, và độc lập với họ cũng bởi Tritter.

Hopcroft và Ullman đã chỉ ra năm 1973 độ phức tạp thời gian $O(\log^\star n)$ (Hopcroft, Ullman "Set-merging algorithms") - ở đây $\log^\star$ là **logarit lặp** (đây là một hàm tăng chậm, nhưng vẫn không chậm bằng hàm Ackermann nghịch đảo).

Lần đầu tiên đánh giá $O(\alpha(n))$ được chỉ ra năm 1975 (Tarjan "Efficiency of a Good But Not Linear Set Union Algorithm").
Sau đó năm 1985 ông, cùng với Leeuwen, đã xuất bản nhiều phân tích độ phức tạp cho một số heuristic hạng khác nhau và cách nén đường (Tarjan, Leeuwen "Worst-case Analysis of Set Union Algorithms").

Cuối cùng năm 1989 Fredman và Saks đã chứng minh rằng trong mô hình tính toán được chấp nhận **bất kỳ** thuật toán nào cho bài toán các tập rời nhau phải hoạt động trong ít nhất thời gian $O(\alpha(n))$ trung bình (Fredman, Saks, "The cell probe complexity of dynamic data structures").

## Bài tập { #problems }

* [TIMUS - Anansi's Cobweb](http://acm.timus.ru/problem.aspx?space=1&num=1671)
* [Codeforces - Roads not only in Berland](http://codeforces.com/contest/25/problem/D)
* [TIMUS - Parity](http://acm.timus.ru/problem.aspx?space=1&num=1003)
* [SPOJ - Strange Food Chain](http://www.spoj.com/problems/CHAIN/)
* [SPOJ - COLORFUL ARRAY](https://www.spoj.com/problems/CLFLARR/)
* [SPOJ - Consecutive Letters](https://www.spoj.com/problems/CONSEC/)
* [Toph - Unbelievable Array](https://toph.co/p/unbelievable-array)
* [HackerEarth - Lexicographically minimal string](https://www.hackerearth.com/practice/data-structures/disjoint-data-strutures/basics-of-disjoint-data-structures/practice-problems/algorithm/lexicographically-minimal-string-6edc1406/description/)
* [HackerEarth - Fight in Ninja World](https://www.hackerearth.com/practice/algorithms/graphs/breadth-first-search/practice-problems/algorithm/containers-of-choclates-1/)
