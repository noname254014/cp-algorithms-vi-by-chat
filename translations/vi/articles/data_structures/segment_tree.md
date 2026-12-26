---
tags:
  - Translated
e_maxx_link: segment_tree
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/data_structures/segment_tree.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Cây đoạn

Cây đoạn là cấu trúc dữ liệu lưu thông tin về các đoạn của mảng dưới dạng cây. Nhờ đó, cấu trúc này trả lời truy vấn trên đoạn hiệu quả mà vẫn linh hoạt để cập nhật nhanh mảng.

Các truy vấn có thể là tính tổng các phần tử liên tiếp $a[l \dots r)$ hoặc tìm phần tử nhỏ nhất trên đoạn như vậy trong $O(\log n)$. Giữa các truy vấn, cây đoạn cho phép thay đổi một phần tử, thậm chí cập nhật các phần tử của cả một đoạn con (chẳng hạn gán mọi phần tử $a[l \dots r)$ bằng một giá trị bất kỳ hoặc cộng một giá trị vào tất cả phần tử trong đoạn con).

Nhìn chung, cây đoạn là cấu trúc dữ liệu rất linh hoạt, có thể giải nhiều bài toán. Ngoài ra, có thể áp dụng các thao tác phức tạp hơn và trả lời những truy vấn phức tạp hơn (xem [các phiên bản nâng cao của cây đoạn](#advanced-versions-of-segment-trees)). Cây đoạn cũng dễ dàng khái quát hóa lên số chiều lớn hơn. Chẳng hạn, cây đoạn hai chiều có thể trả lời truy vấn tổng hoặc giá trị nhỏ nhất trên hình chữ nhật con của ma trận trong $O(\log^2 n)$.

Một tính chất quan trọng của cây đoạn là chỉ cần lượng bộ nhớ tuyến tính. Cây đoạn tiêu chuẩn cần $4n$ nút để xử lý mảng kích thước $n$.

## Dạng đơn giản nhất của cây đoạn

Trước tiên, xét dạng đơn giản nhất của cây đoạn. Ta muốn trả lời truy vấn tính tổng hiệu quả.

Phát biểu bài toán chính thức: Cho mảng $a[0 \dots n-1]$, cây đoạn phải tìm tổng các phần tử có chỉ số từ $l$ đến $r$ (tức tính $\sum_{i=l}^r a[i]$), đồng thời xử lý việc thay đổi giá trị phần tử trong mảng (tức thực hiện phép gán dạng $a[i]=x$). Cây đoạn phải xử lý **cả hai** loại truy vấn trong $O(\log n)$.

Đây là cải tiến so với các cách đơn giản hơn. Cài đặt mảng ngây thơ có thể cập nhật phần tử trong $O(1)$ nhưng cần $O(n)$ để tính mỗi truy vấn tổng. Ngược lại, mảng tổng tiền tố tính truy vấn tổng trong $O(1)$, nhưng cập nhật một phần tử đòi hỏi thay đổi $O(n)$ tổng tiền tố.

### Cấu trúc của cây đoạn

Ta có thể dùng cách tiếp cận chia để trị trên các đoạn của mảng. Trước tiên, tính và lưu tổng các phần tử của toàn mảng, tức tổng trên đoạn $a[0 \dots n-1]$. Sau đó chia mảng thành hai nửa $a[0 \dots (n-1)/2]$ và $a[(n+1)/2 \dots n-1]$, tính tổng của mỗi nửa rồi lưu lại. Tiếp tục chia đôi từng nửa cho đến khi mọi đoạn có kích thước $1$.

Có thể xem các đoạn này tạo thành cây nhị phân: gốc là đoạn $a[0 \dots n-1]$, mỗi nút (trừ nút lá) có đúng hai nút con. Vì vậy cấu trúc dữ liệu được gọi là “cây đoạn”, dù trong hầu hết cài đặt ta không dựng cây tường minh (xem phần [Cài đặt](#implementation)).

Hình dưới đây biểu diễn cây đoạn trên mảng $a=[1, 3, -2, 8, -7]$:

!["Cây đoạn tính tổng"](sum-segment-tree.png)

Từ mô tả ngắn này, ta có thể kết luận cây đoạn chỉ cần số lượng nút tuyến tính theo $n$. Tầng đầu có một nút (gốc), tầng thứ hai có hai nút, tầng thứ ba có bốn nút, cứ tiếp tục như vậy cho đến khi số nút đạt $n$. Vì vậy, số nút tối đa có thể ước lượng bằng tổng $1 + 2 + 4 + \dots + 2^{\lceil\log_2 n\rceil} \lt 2^{\lceil\log_2 n\rceil + 1} \lt 4n$.

Lưu ý, nếu $n$ không phải lũy thừa của $2$, không phải mọi tầng của cây đoạn đều được lấp đầy. Hình minh họa cho thấy điều đó. Hiện tại có thể tạm bỏ qua, nhưng chi tiết này sẽ quan trọng khi cài đặt.

Chiều cao cây đoạn là $O(\log n)$, vì khi đi từ gốc xuống lá, kích thước các đoạn giảm xấp xỉ một nửa.

### Xây dựng

Trước khi xây dựng cây đoạn, ta cần quyết định:

1. *Giá trị* lưu tại mỗi nút. Chẳng hạn, trong cây đoạn tính tổng, một nút lưu tổng các phần tử trong đoạn tương ứng $[l,r]$.
2. Phép toán *gộp* hai nút anh em. Chẳng hạn, trong cây đoạn tính tổng, hai nút tương ứng với các đoạn $a[l_1 \dots r_1]$ và $a[l_2 \dots r_2]$ được gộp thành nút tương ứng với đoạn $a[l_1 \dots r_2]$ bằng cách cộng giá trị của hai nút.

Lưu ý, một nút là “nút lá” nếu đoạn tương ứng chỉ chứa một giá trị trong mảng ban đầu. Nút lá nằm ở tầng thấp nhất của cây đoạn và có giá trị bằng phần tử tương ứng $a[i]$.

Khi xây dựng cây đoạn, ta bắt đầu ở tầng dưới cùng (các nút lá) và gán giá trị tương ứng. Dựa trên các giá trị đó, ta tính giá trị của tầng trước bằng hàm `merge`. Tiếp tục như vậy cho đến nút gốc.

Có thể mô tả thuận tiện thao tác này bằng đệ quy theo chiều ngược lại, từ gốc xuống các nút lá. Khi được gọi trên một nút không phải lá, hàm xây dựng sẽ:

1. Đệ quy xây dựng giá trị của hai nút con.
2. Gộp các giá trị vừa tính của hai nút con.

Ta bắt đầu tại nút gốc, nhờ đó tính được toàn bộ cây đoạn.

Độ phức tạp thời gian của bước xây dựng là $O(n)$, giả sử phép gộp chạy trong thời gian hằng số (phép gộp được gọi $n-1$ lần, bằng số nút trong của cây đoạn).

### Truy vấn tổng

Hiện tại, ta sẽ trả lời truy vấn tổng. Đầu vào gồm hai số nguyên $l$ và $r$; cần tính tổng trên đoạn $a[l \dots r)$ trong $O(\log n)$.

Để làm vậy, ta duyệt cây đoạn và dùng các tổng đã tính trước. Giả sử hiện tại ta đang ở nút ứng với đoạn $a[tl \dots tr)$. Có ba trường hợp:

1. $[tl \dots tr)$ nằm hoàn toàn trong $[l \dots r)$: tổng của đoạn này chắc chắn là một phần của đáp án cuối cùng, nên trả về tổng đó.
2. $[tl \dots tr)$ chỉ giao một phần với $[l \dots r)$: không thể cộng tổng của nút này trực tiếp, nên phải xét cả nút con trái và phải. Trước tiên, đi xuống nút con trái ($[tl \dots tm)$), tính đáp án một phần bằng tổng các giá trị giao nhau giữa đoạn truy vấn và đoạn của nút con trái; sau đó đi xuống nút con phải ($[tm \dots tr)$), tính phần tương ứng rồi cộng hai kết quả.
3. $[tl \dots tr)$ không giao với $[l \dots r)$: đoạn này không đóng góp vào tổng, nên trả về $0$.

Vì vậy, thao tác truy vấn tổng là hàm đệ quy gọi chính nó trên hai nút con cho đến khi tìm được đoạn nằm trọn trong truy vấn hoặc không giao với truy vấn.

Nói cách khác, ta duyệt cây theo các nhánh cần thiết và dùng các tổng đã tính trước của những đoạn trong cây.

Rõ ràng, ta bắt đầu duyệt từ nút gốc của cây đoạn.

Quy trình được minh họa trong hình sau. Vẫn dùng mảng $a=[1, 3, -2, 8, -7]$, lần này cần tính tổng $\sum_{i=2}^4 a[i]$. Ta sẽ thăm các nút được tô màu và dùng các giá trị đã tính trước ở nút màu xanh lá. Kết quả là $-2+1=-1$.

!["Truy vấn trên cây đoạn tính tổng"](sum-segment-tree-query.png)

Vì sao độ phức tạp của thuật toán là $O(\log n)$? Xét từng tầng của cây. Ta thấy ở mỗi tầng chỉ thăm không quá bốn nút. Vì chiều cao cây là $O(\log n)$, thời gian chạy đạt yêu cầu.

Có thể chứng minh bằng quy nạp rằng mỗi tầng thăm không quá bốn nút. Ở tầng đầu, ta chỉ thăm một nút là gốc, ít hơn bốn nút. Xét một tầng bất kỳ và giả sử theo giả thiết quy nạp ta thăm không quá bốn nút. Nếu chỉ thăm tối đa hai nút, tầng tiếp theo có tối đa bốn nút, vì mỗi nút chỉ có thể tạo ra tối đa hai lời gọi đệ quy. Giả sử ta thăm ba hoặc bốn nút ở tầng hiện tại. Các nút nằm giữa tương ứng với những đoạn nằm hoàn toàn trong đoạn truy vấn tổng, nên chúng không tạo lời gọi đệ quy nào. Chỉ nút ngoài cùng bên trái và ngoài cùng bên phải có thể tiếp tục đệ quy; chúng tạo ra tối đa bốn lời gọi. Do đó, khẳng định cũng đúng ở tầng tiếp theo. Có thể hình dung một nhánh tiến về biên trái của truy vấn, nhánh còn lại tiến về biên phải.

Vì vậy, tổng cộng ta thăm không quá $4 \log n$ nút, tương ứng thời gian chạy $O(\log n)$.

Tóm lại, truy vấn chia đoạn đầu vào thành một số đoạn con mà tổng đã được tính trước và lưu trong cây. Nếu dừng chia khi đoạn truy vấn trùng với đoạn của một nút, ta chỉ cần $O(\log n)$ đoạn như vậy; đó là lý do cây đoạn xử lý truy vấn hiệu quả.

### Truy vấn cập nhật

Bây giờ ta muốn thay đổi một phần tử cụ thể trong mảng, chẳng hạn gán $a[i]=x$. Ta cần xây dựng lại cây đoạn để phản ánh mảng mới.

Truy vấn này đơn giản hơn truy vấn tổng. Mỗi tầng của cây đoạn phân hoạch mảng, nên phần tử $a[i]$ chỉ đóng góp vào một đoạn ở mỗi tầng. Vì vậy, chỉ cần cập nhật $O(\log n)$ nút.

Có thể cài đặt truy vấn cập nhật bằng hàm đệ quy. Hàm nhận nút/đoạn hiện tại, rồi gọi đệ quy trên một trong hai nút con (nút chứa $a[i]$ trong đoạn của nó). Sau đó, hàm tính lại tổng của nút hiện tại như trong bước xây dựng, tức bằng tổng của hai nút con.

Hình sau minh họa thao tác trên cùng mảng. Ta cập nhật $a[2]=3$; các nút màu xanh lá là những nút được thăm và cập nhật.

!["Cập nhật trên cây đoạn tính tổng"](sum-segment-tree-update.png)

### Cài đặt { #implementation}

Điểm cần cân nhắc chính là cách lưu cây đoạn. Dĩ nhiên, ta có thể định nghĩa `struct Vertex` chứa biên đoạn, tổng và con trỏ đến các nút con. Tuy nhiên, cách đó phải lưu nhiều thông tin dư thừa dưới dạng con trỏ. Ta sẽ dùng một mẹo hiệu quả hơn với _cấu trúc dữ liệu ẩn_: chỉ lưu các tổng trong một mảng (cách tương tự được dùng cho heap nhị phân).

Tổng của nút gốc nằm ở chỉ số $1$; tổng của hai nút con nằm ở chỉ số $2$ và $3$; tổng của các nút con thuộc hai nút này nằm ở chỉ số từ $4$ đến $7$, v.v. Với chỉ số bắt đầu từ $1$, nút con trái của nút ở chỉ số $i$ được lưu tại $2i$, còn nút con phải tại $2i+1$. Tương đương, cha của nút ở chỉ số $i$ nằm tại $i/2$ (chia nguyên).

Cách này đơn giản hóa cài đặt đáng kể: không cần lưu cấu trúc cây trong bộ nhớ vì cấu trúc được định nghĩa ngầm. Ta chỉ cần một mảng chứa tổng của mọi đoạn.

Như đã nêu, cần lưu nhiều nhất $4n$ nút. Có thể cần ít hơn, nhưng để thuận tiện, ta luôn cấp phát mảng kích thước $4n$. Một số phần tử trong mảng tổng có thể không tương ứng với nút nào trong cây thực tế; điều này không làm cài đặt phức tạp hơn.

Vì vậy, ta lưu cây đoạn đơn giản trong mảng $t[]$ có kích thước gấp bốn lần kích thước đầu vào $n$:

```{.cpp file=segment_tree_implementation_definition}
int n, t[4*MAXN];
```

Thủ tục xây dựng cây đoạn từ mảng $a[]$ là hàm đệ quy nhận các tham số $a[]$ (mảng đầu vào), $v$ (chỉ số nút hiện tại) và biên $tl$, $tr$ của đoạn hiện tại. Trong chương trình chính, ta gọi hàm với tham số của nút gốc: $v=1$, $tl=0$, $tr=n$.

```{.cpp file=segment_tree_implementation_build}
void build(int a[], int v, int tl, int tr) {
    if (tr - tl == 1) {
        t[v] = a[tl];
    } else {
        int tm = (tl + tr) / 2;
        build(a, v*2, tl, tm);
        build(a, v*2+1, tm, tr);
        t[v] = t[v*2] + t[v*2+1];
    }
}
```

Hàm trả lời truy vấn tổng cũng là hàm đệ quy. Các tham số gồm thông tin về nút/đoạn hiện tại (chỉ số $v$ và biên $tl$, $tr$), cùng biên truy vấn $l$ và $r$. Để đơn giản hóa mã, hàm luôn thực hiện hai lời gọi đệ quy, kể cả khi chỉ cần một lời gọi. Khi đó, lời gọi thừa sẽ có $l>r$ và có thể dễ dàng phát hiện bằng một phép kiểm tra bổ sung ở đầu hàm.

```{.cpp file=segment_tree_implementation_sum}
int sum(int v, int tl, int tr, int l, int r) {
    if (r <= tl || tr <= l) return 0;  // no overlap
    if (l <= tl && tr <= r) return t[v];  // nested segment

    int tm = (tl + tr) / 2;
    // partial overlap
    return sum(v * 2, tl, tm, l, r)
            + sum(v * 2 + 1, tm, tr, l, r);
}
```

Cuối cùng là truy vấn cập nhật. Hàm nhận thông tin về nút/đoạn hiện tại cùng tham số cập nhật (vị trí phần tử và giá trị mới).

```{.cpp file=segment_tree_implementation_update}
void update(int v, int tl, int tr, int pos, int new_val) {
    if (tr - tl == 1) {
        t[v] = new_val;
    } else {
        int tm = (tl + tr) / 2;
        if (pos < tm)
            update(v*2, tl, tm, pos, new_val);
        else
            update(v*2+1, tm, tr, pos, new_val);
        t[v] = t[v*2] + t[v*2+1];
    }
}
```

### Cài đặt tiết kiệm bộ nhớ

Phần lớn mọi người dùng cài đặt ở phần trước. Nếu xem mảng `t`, ta thấy các nút cây được đánh số theo thứ tự duyệt BFS (duyệt theo tầng). Theo cách đánh số này, hai nút con của nút $v$ lần lượt là $2v$ và $2v+1$.

Tuy nhiên, nếu $n$ không phải lũy thừa của $2$, cách đánh số này sẽ bỏ qua một số chỉ số và để một phần mảng `t` không được dùng đến. Mức dùng bộ nhớ bị chặn bởi $4n$, dù cây đoạn trên mảng $n$ phần tử chỉ cần $2n-1$ nút.

Có thể giảm mức dùng bộ nhớ bằng cách đánh số lại các nút theo thứ tự duyệt Euler (duyệt tiền thứ tự), rồi lưu liên tiếp các nút trong mảng.

Xét nút ở chỉ số $v$, phụ trách đoạn $[l,r]$, và đặt $mid=\dfrac{l+r}{2}$. Nút con trái có chỉ số $v+1$. Nút con trái phụ trách đoạn $[l,mid]$, nên cây con của nó có tổng cộng $2 \cdot (mid-l+1)-1$ nút. Từ đó, chỉ số nút con phải của $v$ là $v+2 \cdot (mid-l+1)$. Cách đánh số này giảm bộ nhớ cần dùng xuống còn $2n$.

## <a name="advanced-versions-of-segment-trees"></a>Các phiên bản nâng cao của cây đoạn

Cây đoạn là cấu trúc dữ liệu rất linh hoạt, cho phép biến thể và mở rộng theo nhiều hướng. Dưới đây là một số cách phân loại.

### Các truy vấn phức tạp hơn

Thay đổi cây đoạn để tính các truy vấn khác (chẳng hạn tìm giá trị nhỏ nhất/lớn nhất thay vì tính tổng) có thể khá đơn giản, nhưng cũng có trường hợp không hề tầm thường.

#### Tìm giá trị lớn nhất

Thay đổi nhẹ bài toán ở trên: thay vì truy vấn tổng, giờ ta truy vấn giá trị lớn nhất.

Cấu trúc cây vẫn giữ nguyên. Ta chỉ cần thay đổi cách tính $t[v]$ trong các hàm `build` và `update`, để $t[v]$ lưu giá trị lớn nhất của đoạn tương ứng. Đồng thời, thay phép cộng bằng phép lấy giá trị lớn nhất khi tính giá trị trả về của hàm truy vấn.

Dĩ nhiên, cũng có thể thay bài toán này thành tìm giá trị nhỏ nhất thay vì lớn nhất.

Thay vì trình bày cài đặt riêng cho bài toán này, phần sau sẽ đưa ra cài đặt cho một phiên bản phức tạp hơn.

#### Tìm giá trị lớn nhất và số lần xuất hiện

Bài toán này rất giống bài toán trước. Ngoài việc tìm giá trị lớn nhất, ta còn cần đếm số lần giá trị đó xuất hiện.

Để giải bài toán, tại mỗi nút ta lưu một cặp số: giá trị lớn nhất và số lần nó xuất hiện trong đoạn tương ứng. Có thể xác định cặp cần lưu tại $t[v]$ trong thời gian hằng số từ thông tin của hai nút con. Nên viết thao tác gộp hai cặp thành một hàm riêng, vì cần dùng phép toán này khi xây dựng cây, trả lời truy vấn cực đại và cập nhật.

```{.cpp file=segment_tree_maximum_and_count}
pair<int, int> t[4*MAXN];

pair<int, int> combine(pair<int, int> a, pair<int, int> b) {
    if (a.first > b.first) 
        return a;
    if (b.first > a.first)
        return b;
    return make_pair(a.first, a.second + b.second);
}

void build(int a[], int v, int tl, int tr) {
    if (tr - tl == 1) {
        t[v] = make_pair(a[tl], 1);
    } else {
        int tm = (tl + tr) / 2;
        build(a, v*2, tl, tm);
        build(a, v*2+1, tm, tr);
        t[v] = combine(t[v*2], t[v*2+1]);
    }
}

pair<int, int> get_max(int v, int tl, int tr, int l, int r) {
    if (r <= tl || tr <= l)
        return make_pair(-INF, 0);
    if (l <= tl && tr <= r)
        return t[v];
    int tm = (tl + tr) / 2;
    return combine(get_max(v*2, tl, tm, l, r), 
                   get_max(v*2+1, tm, tr, l, r));
}

void update(int v, int tl, int tr, int pos, int new_val) {
    if (tr - tl == 1) {
        t[v] = make_pair(new_val, 1);
    } else {
        int tm = (tl + tr) / 2;
        if (pos < tm)
            update(v*2, tl, tm, pos, new_val);
        else
            update(v*2+1, tm, tr, pos, new_val);
        t[v] = combine(t[v*2], t[v*2+1]);
    }
}
```

#### Tính ước chung lớn nhất / bội chung nhỏ nhất

Bài toán này yêu cầu tính GCD/LCM của mọi số trên các đoạn cho trước trong mảng.

Có thể giải biến thể thú vị này theo đúng cách đã dùng cho cây đoạn tính tổng/giá trị nhỏ nhất/giá trị lớn nhất: tại mỗi nút, chỉ cần lưu GCD/LCM của các phần tử thuộc đoạn tương ứng. Có thể gộp hai nút bằng cách tính GCD/LCM của hai giá trị lưu tại đó.

#### Đếm số phần tử bằng 0, tìm số 0 thứ $k$ { #counting-zero-search-kth data-toc-label="Đếm số phần tử bằng 0, tìm số 0 thứ k"}

Bài toán yêu cầu đếm số phần tử bằng $0$ trong một đoạn, đồng thời tìm chỉ số của số $0$ thứ $k$ bằng một hàm khác.

Ta thay đổi đôi chút giá trị lưu trong cây: lần này, $t[]$ lưu số lượng số $0$ trong mỗi đoạn. Có thể cài đặt các hàm `build`, `update` và `count_zero` theo cách của bài toán truy vấn tổng, vậy là giải quyết được phần đầu.

Tiếp theo, ta tìm số $0$ thứ $k$ trong mảng $a[]$. Để làm vậy, bắt đầu từ nút gốc và đi xuống cây đoạn; mỗi bước chọn nút con trái hoặc phải tùy theo đoạn nào chứa số $0$ thứ $k$. Để quyết định, chỉ cần xem số lượng số $0$ trong đoạn tương ứng với nút con trái. Nếu số lượng đã tính trước này lớn hơn hoặc bằng $k$, ta đi xuống nút con trái; nếu không, đi xuống nút con phải. Lưu ý, nếu chọn nút con phải, ta phải trừ số lượng số $0$ ở nút con trái khỏi $k$.

Trong cài đặt, nếu mảng $a[]$ có ít hơn $k$ số $0$, ta xử lý trường hợp đặc biệt này bằng cách trả về $-1$.

```{.cpp file=segment_tree_kth_zero}
int find_kth(int v, int tl, int tr, int k) {
    if (k > t[v])
        return -1;
    if (tr - tl == 1)
        return tl;
    int tm = (tl + tr) / 2;
    if (t[v*2] >= k)
        return find_kth(v*2, tl, tm, k);
    else 
        return find_kth(v*2+1, tm, tr, k - t[v*2]);
}
```

#### Tìm tiền tố mảng có tổng đạt giá trị cho trước

Bài toán: với giá trị $x$ cho trước, hãy nhanh chóng tìm chỉ số nhỏ nhất $i$ sao cho tổng $i$ phần tử đầu tiên của mảng $a[]$ lớn hơn hoặc bằng $x$ (giả sử mảng $a[]$ chỉ chứa các giá trị không âm).

Có thể giải bằng tìm kiếm nhị phân, tính tổng tiền tố bằng cây đoạn. Tuy nhiên, cách đó có độ phức tạp $O(\log^2 n)$.

Thay vào đó, ta có thể dùng ý tưởng ở phần trước và tìm vị trí bằng cách đi xuống cây: mỗi lần chọn trái hoặc phải tùy theo tổng của nút con trái. Như vậy, tìm đáp án trong $O(\log n)$.

#### Tìm phần tử đầu tiên lớn hơn một giá trị cho trước

Bài toán: với giá trị $x$ và đoạn $a[l \dots r)$ cho trước, hãy tìm chỉ số nhỏ nhất $i$ trong đoạn sao cho $a[i] > x$.

Có thể giải bằng tìm kiếm nhị phân trên các truy vấn cực đại tiền tố bằng cây đoạn, nhưng độ phức tạp là $O(\log^2 n)$.

Thay vào đó, ta đi xuống cây như ở các phần trước và chọn nút trái/phải tùy theo giá trị lớn nhất trong nút con trái. Nhờ vậy, tìm vị trí trong $O(\log n)$.

```{.cpp file=segment_tree_first_greater}
int get_first(int v, int tl, int tr, int l, int r, int x) {
    if (r <= tl || tr <= l) return -1;
    if(t[v] <= x) return -1;
    
    if (tr - tl == 1) return tl;
    
    int tm = tl + (tr-tl)/2;
    int left = get_first(2*v, tl, tm, l, r, x);
    if(left != -1) return left;
    return get_first(2*v+1, tm, tr, l ,r, x);
}
```

#### Tìm đoạn con có tổng lớn nhất

Với mỗi truy vấn, ta lại nhận một đoạn $a[l \dots r)$; lần này cần tìm đoạn con $a[l^\prime \dots r^\prime)$ sao cho $l \le l^\prime$ và $r^\prime \le r$, đồng thời tổng các phần tử trong đoạn con là lớn nhất. Như trước, ta cũng muốn có thể cập nhật từng phần tử của mảng. Các phần tử có thể âm và đoạn con tối ưu có thể rỗng (chẳng hạn khi mọi phần tử đều âm).

Đây là một ứng dụng không tầm thường của cây đoạn. Lần này, tại mỗi nút ta lưu bốn giá trị: tổng của đoạn, tổng tiền tố lớn nhất, tổng hậu tố lớn nhất và tổng của đoạn con lớn nhất. Nói cách khác, ở mỗi đoạn của cây đoạn, ta tính trước đáp án cũng như đáp án cho các đoạn chạm biên trái và biên phải của đoạn đó.

Xây dựng cây với các thông tin này như thế nào? Ta vẫn tính đệ quy: trước tiên tính cả bốn giá trị cho nút con trái và phải, rồi gộp chúng để thu được bốn giá trị cho nút hiện tại. Đáp án tại nút hiện tại là một trong ba trường hợp:

* Đáp án của nút con trái: đoạn con tối ưu nằm hoàn toàn trong đoạn của nút con trái.
* Đáp án của nút con phải: đoạn con tối ưu nằm hoàn toàn trong đoạn của nút con phải.
* Tổng hậu tố lớn nhất của nút con trái cộng tổng tiền tố lớn nhất của nút con phải: đoạn con tối ưu giao với cả hai nút con.

Vì vậy, đáp án tại nút hiện tại là giá trị lớn nhất trong ba trường hợp. Tính tổng tiền tố/hậu tố lớn nhất còn đơn giản hơn. Dưới đây là hàm `combine`, nhận dữ liệu từ hai nút con trái/phải và trả về dữ liệu của nút hiện tại:

```{.cpp file=segment_tree_maximal_sum_subsegments1}
struct data {
    int sum, pref, suff, ans;
};

data combine(data l, data r) {
    data res;
    res.sum = l.sum + r.sum;
    res.pref = max(l.pref, l.sum + r.pref);
    res.suff = max(r.suff, r.sum + l.suff);
    res.ans = max(max(l.ans, r.ans), l.suff + r.pref);
    return res;
}
```

Dùng hàm `combine`, ta có thể xây dựng cây đoạn dễ dàng, theo đúng cách ở các cài đặt trước. Để khởi tạo các nút lá, ta tạo thêm hàm phụ `make_data`, trả về đối tượng `data` chứa thông tin của một giá trị đơn lẻ.

```{.cpp file=segment_tree_maximal_sum_subsegments2}
data make_data(int val) {
    data res;
    res.sum = val;
    res.pref = res.suff = res.ans = max(0, val);
    return res;
}

void build(int a[], int v, int tl, int tr) {
    if (tr - tl == 1) {
        t[v] = make_data(a[tl]);
    } else {
        int tm = (tl + tr) / 2;
        build(a, v*2, tl, tm);
        build(a, v*2+1, tm, tr);
        t[v] = combine(t[v*2], t[v*2+1]);
    }
}
 
void update(int v, int tl, int tr, int pos, int new_val) {
    if (tr - tl == 1) {
        t[v] = make_data(new_val);
    } else {
        int tm = (tl + tr) / 2;
        if (pos < tm)
            update(v*2, tl, tm, pos, new_val);
        else
            update(v*2+1, tm, tr, pos, new_val);
        t[v] = combine(t[v*2], t[v*2+1]);
    }
}
```

Cuối cùng là cách trả lời truy vấn. Ta đi xuống cây như trước, chia truy vấn thành các đoạn con trùng với các đoạn của cây đoạn rồi gộp đáp án trên các đoạn đó thành đáp án duy nhất. Cách làm giống hệt cây đoạn đơn giản; chỉ khác là thay vì cộng/tìm min/tìm max, ta dùng hàm `combine`.

```{.cpp file=segment_tree_maximal_sum_subsegments3}
data query(int v, int tl, int tr, int l, int r) {
    if (r <= tl || tr <= l) 
        return make_data(0);
    if (l <= tl && tr <= r) 
        return t[v];
    int tm = (tl + tr) / 2;
    return combine(query(v*2, tl, tm, l, r), 
                   query(v*2+1, tm, tr, l, r));
}
```

### <a name="saving-the-entire-subarrays-in-each-vertex"></a>Lưu toàn bộ mảng con tại mỗi nút

Đây là tiểu mục riêng, khác với các phần trước: tại mỗi nút cây đoạn, ta không lưu thông tin rút gọn về đoạn tương ứng (tổng, giá trị nhỏ nhất, giá trị lớn nhất, v.v.), mà lưu toàn bộ phần tử của đoạn.

Vì vậy, nút gốc lưu toàn bộ phần tử của mảng; nút con trái lưu nửa đầu, nút con phải lưu nửa sau, v.v.

Trong ứng dụng đơn giản nhất của kỹ thuật này, ta lưu các phần tử theo thứ tự tăng dần.

Ở các phiên bản phức tạp hơn, phần tử không được lưu thành danh sách mà được lưu bằng cấu trúc dữ liệu nâng cao hơn (tập hợp, ánh xạ, v.v.). Điểm chung của các phương pháp này là mỗi nút cần lượng bộ nhớ tuyến tính theo độ dài đoạn tương ứng.

Câu hỏi tự nhiên đầu tiên khi xét các cây đoạn này là mức tiêu thụ bộ nhớ. Thoạt nhìn, có thể tưởng rằng cần $O(n^2)$ bộ nhớ, nhưng toàn bộ cây chỉ cần $O(n \log n)$. Lý do đơn giản là mỗi phần tử của mảng thuộc $O(\log n)$ đoạn (nhớ rằng chiều cao cây là $O(\log n)$).

Vì vậy, dù cây đoạn này có vẻ tốn kém, lượng bộ nhớ chỉ nhỉnh hơn đôi chút so với cây đoạn thông thường.

Dưới đây là một số ứng dụng tiêu biểu của cấu trúc dữ liệu này. Cây đoạn loại này có nhiều điểm tương đồng với cấu trúc dữ liệu hai chiều (thực chất đây là cấu trúc hai chiều, nhưng khả năng còn khá hạn chế).

#### Tìm số nhỏ nhất lớn hơn hoặc bằng giá trị cho trước, không có truy vấn cập nhật

Ta cần trả lời truy vấn dạng sau: với ba số $(l,r,x)$, tìm số nhỏ nhất trong đoạn $a[l \dots r)$ sao cho số đó lớn hơn hoặc bằng $x$.

Ta xây dựng cây đoạn. Tại mỗi nút, lưu danh sách đã sắp xếp gồm mọi số xuất hiện trong đoạn tương ứng như đã mô tả ở trên. Xây dựng cây đoạn này hiệu quả như thế nào? Như thường lệ, ta dùng đệ quy: giả sử danh sách của nút con trái và phải đã được tạo, ta cần tạo danh sách cho nút hiện tại. Thao tác này đơn giản và mất thời gian tuyến tính: chỉ cần gộp hai danh sách đã sắp xếp bằng cách duyệt chúng với hai con trỏ. STL của C++ đã có sẵn thuật toán này.

Do cấu trúc cây đoạn này có nét giống thuật toán merge sort, nó còn thường được gọi là **cây merge sort**.

```{.cpp file=segment_tree_smallest_number_greater1}
vector<int> t[4*MAXN];

void build(int a[], int v, int tl, int tr) {
    if (tr - tl == 1) {
        t[v] = vector<int>(1, a[tl]);
    } else { 
        int tm = (tl + tr) / 2;
        build(a, v*2, tl, tm);
        build(a, v*2+1, tm, tr);
        merge(t[v*2].begin(), t[v*2].end(), t[v*2+1].begin(), t[v*2+1].end(),
              back_inserter(t[v]));
    }
}
```

Ta đã biết cây đoạn xây dựng theo cách này cần $O(n \log n)$ bộ nhớ. Nhờ cài đặt trên, thời gian xây dựng cũng là $O(n \log n)$, vì mỗi danh sách được tạo trong thời gian tuyến tính theo kích thước của nó.

Tiếp theo, xét cách trả lời truy vấn. Ta đi xuống cây như cây đoạn thông thường, chia đoạn $a[l \dots r)$ thành một số đoạn con (không quá $O(\log n)$ đoạn). Đáp án cho toàn đoạn là giá trị nhỏ nhất trong các đáp án của những truy vấn con. Vì vậy, ta chỉ cần biết cách trả lời truy vấn trên một đoạn con tương ứng với một nút cây.

Tại một nút cây đoạn, ta cần tìm số nhỏ nhất lớn hơn hoặc bằng $x$. Vì danh sách phần tử tại nút đã được sắp xếp, chỉ cần tìm kiếm nhị phân để lấy phần tử đầu tiên lớn hơn hoặc bằng $x$.

Do đó, truy vấn trên một đoạn của cây mất $O(\log n)$, còn toàn bộ truy vấn mất $O(\log^2 n)$.

```{.cpp file=segment_tree_smallest_number_greater2}
int query(int v, int tl, int tr, int l, int r, int x) {
    if (r <= tl || tr <= l)
        return INF;
    if (l <= tl && tr <= r) {
        vector<int>::iterator pos = lower_bound(t[v].begin(), t[v].end(), x);
        if (pos != t[v].end())
            return *pos;
        return INF;
    }
    int tm = (tl + tr) / 2;
    return min(query(v*2, tl, tm, l, r, x), 
               query(v*2+1, tm, tr, l, r, x));
}
```

Hằng số $\text{INF}$ là một số lớn hơn mọi số trong mảng. Giá trị này biểu thị rằng không có số nào lớn hơn hoặc bằng $x$ trong đoạn, tức là “không có đáp án trong khoảng đã cho”.

#### Tìm số nhỏ nhất lớn hơn hoặc bằng giá trị cho trước, có truy vấn cập nhật

Bài toán tương tự phần trước, nhưng cách làm trước có nhược điểm là không thể thay đổi mảng giữa các truy vấn. Bây giờ, ta muốn hỗ trợ việc này: truy vấn cập nhật sẽ gán $a[i]=y$.

Lời giải tương tự bài toán trước, nhưng thay vì danh sách tại mỗi nút cây đoạn, ta lưu một danh sách cân bằng cho phép tìm, xóa và chèn số nhanh. Vì mảng có thể chứa số lặp, lựa chọn tối ưu là cấu trúc dữ liệu $\text{multiset}$.

Ta xây dựng cây đoạn gần giống cách trước, nhưng lần này cần gộp các $\text{multiset}$ thay vì danh sách đã sắp xếp. Thời gian xây dựng là $O(n \log^2 n)$ (nói chung có thể gộp hai cây đỏ-đen trong thời gian tuyến tính, nhưng STL C++ không bảo đảm độ phức tạp đó).

Hàm `query` gần như không đổi; chỉ cần gọi hàm `lower_bound` của $\text{multiset}$ (còn `std::lower_bound` chỉ chạy trong $O(\log n)$ nếu dùng với iterator truy cập ngẫu nhiên).

Cuối cùng là truy vấn cập nhật. Ta đi xuống cây và cập nhật mọi $\text{multiset}$ thuộc các đoạn chứa phần tử bị thay đổi. Chỉ cần xóa một lần xuất hiện của giá trị cũ, rồi chèn giá trị mới.

```cpp
void update(int v, int tl, int tr, int pos, int new_val) {
    t[v].erase(t[v].find(a[pos]));
    t[v].insert(new_val);
    if (tl != tr) {
        int tm = (tl + tr) / 2;
        if (pos < tm)
            update(v*2, tl, tm, pos, new_val);
        else
            update(v*2+1, tm, tr, pos, new_val);
    } else {
        a[pos] = new_val;
    }
}
```

Truy vấn cập nhật này cũng mất $O(\log^2 n)$ thời gian.

#### Tìm số nhỏ nhất lớn hơn hoặc bằng giá trị cho trước, tăng tốc bằng “fractional cascading”

Bài toán vẫn là tìm số nhỏ nhất lớn hơn hoặc bằng $x$ trên một đoạn, nhưng lần này ta muốn thực hiện trong $O(\log n)$. Ta sẽ cải thiện độ phức tạp bằng kỹ thuật **fractional cascading**.

Fractional cascading là kỹ thuật đơn giản giúp tăng tốc nhiều phép tìm kiếm nhị phân được thực hiện đồng thời. Trong cách giải trước, ta chia bài toán thành nhiều bài toán con, mỗi bài được giải bằng tìm kiếm nhị phân. Fractional cascading cho phép thay tất cả các phép tìm kiếm nhị phân này bằng một phép duy nhất.

Ví dụ đơn giản và trực quan nhất: có $k$ danh sách số đã sắp xếp, cần tìm trong mỗi danh sách số đầu tiên lớn hơn hoặc bằng giá trị cho trước.

Thay vì tìm kiếm nhị phân riêng trên từng danh sách, ta có thể gộp tất cả thành một danh sách lớn đã sắp xếp. Với mỗi phần tử $y$, lưu thêm danh sách kết quả tìm kiếm $y$ trong từng danh sách ban đầu. Như vậy, để tìm số nhỏ nhất lớn hơn hoặc bằng $x$, chỉ cần một phép tìm kiếm nhị phân; từ các chỉ số đã lưu, ta xác định được số nhỏ nhất trong mỗi danh sách. Tuy nhiên, cách này cần $O(n \cdot k)$ bộ nhớ, trong đó $n$ là độ dài của danh sách đã gộp, nên có thể không hiệu quả.

Fractional cascading giảm bộ nhớ xuống $O(n)$ bằng cách tạo từ $k$ danh sách đầu vào ra $k$ danh sách mới. Mỗi danh sách mới chứa danh sách tương ứng cùng mọi phần tử thứ hai của danh sách mới kế tiếp. Cấu trúc này chỉ cần lưu hai chỉ số: chỉ số phần tử trong danh sách gốc và chỉ số phần tử trong danh sách mới kế tiếp. Như vậy, chỉ cần $O(n)$ bộ nhớ mà vẫn trả lời truy vấn bằng một phép tìm kiếm nhị phân.

Với ứng dụng cây đoạn của ta, không cần toàn bộ sức mạnh của fractional cascading. Tại mỗi nút, cây đoạn chứa danh sách đã sắp xếp của mọi phần tử xuất hiện trong cây con trái hoặc phải (như cây merge sort). Ngoài danh sách này, với mỗi phần tử ta lưu thêm hai vị trí. Với một phần tử $y$, lưu chỉ số nhỏ nhất $i$ sao cho phần tử thứ $i$ trong danh sách đã sắp xếp của nút con trái lớn hơn hoặc bằng $y$. Tương tự, lưu chỉ số nhỏ nhất $j$ sao cho phần tử thứ $j$ trong danh sách của nút con phải lớn hơn hoặc bằng $y$. Có thể tính các giá trị này đồng thời với bước gộp khi xây dựng cây.

Điều này tăng tốc truy vấn như thế nào?

Nhớ rằng trong lời giải thông thường, ta tìm kiếm nhị phân ở mọi nút. Với thay đổi này, có thể bỏ mọi phép tìm kiếm trừ một phép.

Để trả lời truy vấn, ta tìm kiếm nhị phân tại nút gốc. Kết quả cho ta phần tử nhỏ nhất $y \ge x$ trong toàn mảng, đồng thời cho hai vị trí: chỉ số của phần tử nhỏ nhất lớn hơn hoặc bằng $x$ ở cây con trái và chỉ số tương ứng ở cây con phải. Lưu ý, điều kiện $\ge y$ tương đương $\ge x$, vì trong mảng không có phần tử nào nằm giữa $x$ và $y$. Với cây merge sort thông thường, ta phải tìm các chỉ số đó bằng tìm kiếm nhị phân; ở đây, chỉ cần tra các giá trị đã tính trước trong $O(1)$. Lặp lại quy trình cho đến khi thăm mọi nút phủ đoạn truy vấn.

Tóm lại, như thường lệ, mỗi truy vấn thăm $O(\log n)$ nút. Ta tìm kiếm nhị phân tại nút gốc, còn mọi nút khác chỉ cần xử lý trong thời gian hằng số. Do đó, thời gian trả lời truy vấn là $O(\log n)$.

Tuy nhiên, cách này cần bộ nhớ gấp ba lần cây merge sort thông thường, vốn đã cần nhiều bộ nhớ ($O(n \log n)$).

Có thể áp dụng kỹ thuật này khá đơn giản cho bài toán không có truy vấn cập nhật. Hai vị trí chỉ là số nguyên và có thể tính dễ dàng bằng cách đếm khi gộp hai dãy đã sắp xếp.

Vẫn có thể hỗ trợ truy vấn cập nhật, nhưng điều đó khiến mã phức tạp hơn nhiều. Thay vì số nguyên, cần lưu mảng đã sắp xếp dưới dạng `multiset`; thay vì chỉ số, cần lưu iterator. Đồng thời phải cập nhật rất cẩn thận các iterator đúng khi có truy vấn cập nhật.

#### Các biến thể khác

Kỹ thuật này mở ra cả một lớp ứng dụng mới. Thay vì lưu `vector` hoặc `multiset` ở mỗi nút, có thể dùng cấu trúc dữ liệu khác: các cây đoạn khác (được đề cập phần nào trong [khái quát hóa lên số chiều cao hơn](#generalization-to-higher-dimensions)), cây Fenwick, cây Cartesian, v.v.

### Cập nhật trên đoạn (lan truyền trễ)

Các bài toán ở những phần trên chỉ xét truy vấn cập nhật ảnh hưởng đến một phần tử của mảng. Tuy nhiên, cây đoạn cho phép cập nhật cả một đoạn liên tiếp mà vẫn xử lý truy vấn trong cùng độ phức tạp $O(\log n)$.

#### Cộng trên các đoạn

Trước tiên, xét dạng bài toán đơn giản nhất: truy vấn cập nhật cộng số $x$ vào mọi phần tử trên đoạn $a[l \dots r)$. Truy vấn thứ hai cần hỗ trợ chỉ đơn giản là đọc giá trị của $a[i]$.

Để cập nhật phép cộng hiệu quả, tại mỗi nút cây đoạn ta lưu lượng cần cộng vào mọi số trong đoạn tương ứng. Chẳng hạn, nếu truy vấn yêu cầu “cộng $3$ vào toàn bộ mảng $a[0 \dots n-1]$”, ta lưu số $3$ ở nút gốc. Nói chung, cần lưu giá trị này tại nhiều đoạn tạo thành một phân hoạch của đoạn truy vấn. Như vậy, thay vì thay đổi $O(n)$ giá trị, ta chỉ cần thay đổi $O(\log n)$ giá trị.

Nếu có truy vấn đọc giá trị hiện tại của một phần tử mảng, chỉ cần đi xuống cây và cộng các giá trị gặp trên đường đi.

```cpp
void build(int a[], int v, int tl, int tr) {
    if (tr - tl == 1) {
        t[v] = a[tl];
    } else {
        int tm = (tl + tr) / 2;
        build(a, v*2, tl, tm);
        build(a, v*2+1, tm, tr);
        t[v] = 0;
    }
}

void update(int v, int tl, int tr, int l, int r, int add) {
    if (r <= tl || tr <= l)
        return;
    if (l <= tl && tr <= r) {
        t[v] += add;
    } else {
        int tm = (tl + tr) / 2;
        update(v*2, tl, tm, l, r, add);
        update(v*2+1, tm, tr, l, r, add);
    }
}

int get(int v, int tl, int tr, int pos) {
    if (tr - tl == 1)
        return t[v];
    int tm = (tl + tr) / 2;
    if (pos < tm)
        return t[v] + get(v*2, tl, tm, pos);
    else
        return t[v] + get(v*2+1, tm, tr, pos);
}
```

#### Gán giá trị trên các đoạn

Giả sử truy vấn cập nhật yêu cầu gán mọi phần tử trên một đoạn $a[l \dots r)$ thành một giá trị $p$. Truy vấn thứ hai vẫn là đọc giá trị của phần tử $a[i]$.

Để cập nhật cả đoạn, tại mỗi nút cây đoạn cần lưu xem đoạn tương ứng có được gán hoàn toàn cùng một giá trị hay không. Nhờ đó, ta có thể cập nhật “trễ”: thay vì cập nhật mọi đoạn của cây phủ lên đoạn truy vấn, ta chỉ cập nhật một số đoạn và để nguyên các đoạn còn lại. Nút được đánh dấu có nghĩa là mọi phần tử trong đoạn tương ứng được gán bằng giá trị đó; thực tế, toàn bộ cây con cũng chỉ nên chứa giá trị này. Ta trì hoãn việc ghi giá trị mới xuống các nút đó cho đến khi cần thiết.

Sau truy vấn cập nhật, một số thông tin trong cây chưa được áp dụng đầy đủ.

Chẳng hạn, nếu truy vấn “gán một số cho toàn bộ mảng $a[0 \dots n-1]$” được thực hiện, cây đoạn chỉ cần thay đổi một chỗ: lưu số đó ở nút gốc và đánh dấu nút này. Các đoạn còn lại chưa thay đổi, dù trên thực tế số đó phải được gán cho toàn cây.

Giả sử truy vấn cập nhật thứ hai yêu cầu gán nửa đầu mảng $a[0 \dots n/2]$ bằng một số khác. Để xử lý truy vấn này, cần gán từng phần tử ở nút con trái của gốc bằng giá trị mới. Nhưng trước đó, ta phải xử lý nút gốc. Điểm tinh tế là nửa phải mảng vẫn phải được gán bằng giá trị của truy vấn đầu tiên, trong khi hiện tại chưa có thông tin nào về nửa phải được lưu.

Cách giải quyết là đẩy thông tin từ nút gốc xuống hai nút con: nếu nút gốc được gán một giá trị nào đó, ta gán cả nút con trái lẫn phải bằng giá trị ấy rồi xóa dấu đánh dấu ở nút gốc. Sau đó, có thể gán giá trị mới cho nút con trái mà không mất thông tin cần thiết.

Tóm lại, với mọi truy vấn (cập nhật hoặc đọc), khi đi xuống cây, ta luôn cần đẩy thông tin từ nút hiện tại xuống cả hai nút con. Có thể hiểu rằng khi đi xuống cây, ta áp dụng các cập nhật đang chờ, nhưng chỉ áp dụng ở mức cần thiết để không làm giảm độ phức tạp $O(\log n)$.

Để cài đặt, ta cần hàm `push` nhận nút hiện tại và đẩy thông tin của nút đó xuống hai nút con. Ta gọi hàm này ở đầu các hàm truy vấn, nhưng không gọi tại nút lá vì không cần đẩy thông tin đi xa hơn.

```cpp
void push(int v) {
    if (marked[v]) {
        t[v*2] = t[v*2+1] = t[v];
        marked[v*2] = marked[v*2+1] = true;
        marked[v] = false;
    }
}

void update(int v, int tl, int tr, int l, int r, int new_val) {
    if (r <= tl || tr <= l) 
        return;
    if (l <= tl && tr <= r) {
        t[v] = new_val;
        marked[v] = true;
    } else {
        push(v);
        int tm = (tl + tr) / 2;
        update(v*2, tl, tm, l, r, new_val);
        update(v*2+1, tm, tr, l, r, new_val);
    }
}

int get(int v, int tl, int tr, int pos) {
    if (tr - tl == 1) {
        return t[v];
    }
    push(v);
    int tm = (tl + tr) / 2;
    if (pos < tm) 
        return get(v*2, tl, tm, pos);
    else
        return get(v*2+1, tm, tr, pos);
}
```

Lưu ý: cũng có thể cài đặt hàm `get` theo cách khác — không thực hiện cập nhật đang chờ mà trả về ngay giá trị $t[v]$ nếu `marked[v]` là đúng.

#### Cộng trên đoạn, truy vấn giá trị lớn nhất

Lần này, truy vấn cập nhật cộng một số vào mọi phần tử trong một đoạn, còn truy vấn đọc tìm giá trị lớn nhất trên một đoạn.

Do đó, ở mỗi nút cây đoạn, ta lưu giá trị lớn nhất của đoạn con tương ứng. Điểm đáng chú ý là cách tính lại các giá trị này trong truy vấn cập nhật.

Để làm vậy, ta lưu thêm một giá trị tại mỗi nút, biểu thị số lượng cần cộng nhưng chưa truyền xuống các nút con. Trước khi đi xuống một nút con, gọi `push` để truyền giá trị đến cả hai nút con. Cần thực hiện thao tác này trong cả hàm `update` lẫn hàm `query`.

```cpp
void build(int a[], int v, int tl, int tr) {
    if (tr - tl == 1) {
        t[v] = a[tl];
    } else {
        int tm = (tl + tr) / 2;
        build(a, v*2, tl, tm);
        build(a, v*2+1, tm, tr);
        t[v] = max(t[v*2], t[v*2 + 1]);
    }
}

void push(int v) {
    t[v*2] += lazy[v];
    lazy[v*2] += lazy[v];
    t[v*2+1] += lazy[v];
    lazy[v*2+1] += lazy[v];
    lazy[v] = 0;
}

void update(int v, int tl, int tr, int l, int r, int addend) {
    if (r <= tl || tr <= l) 
        return;
    if (l <= tl && tr <= r) {
        t[v] += addend;
        lazy[v] += addend;
    } else {
        push(v);
        int tm = (tl + tr) / 2;
        update(v*2, tl, tm, l, r, addend);
        update(v*2+1, tm, tr, l, r, addend);
        t[v] = max(t[v*2], t[v*2+1]);
    }
}

int query(int v, int tl, int tr, int l, int r) {
    if (r <= tl || tr <= l)
        return -INF;
    if (l <= tl && tr <= r)
        return t[v];
    push(v);
    int tm = (tl + tr) / 2;
    return max(query(v*2, tl, tm, l, r), 
               query(v*2+1, tm, tr, l, r));
}
```

### Khái quát hóa lên số chiều cao hơn { #generalization-to-higher-dimensions}

Cây đoạn có thể được khái quát hóa khá tự nhiên lên số chiều cao hơn.

Trong trường hợp một chiều, ta chia chỉ số mảng thành các đoạn; trong trường hợp hai chiều, ta tạo một cây đoạn thông thường theo chỉ số thứ nhất, rồi với mỗi đoạn, xây dựng một cây đoạn thông thường theo chỉ số thứ hai.

#### Cây đoạn hai chiều đơn giản

Cho ma trận $a[0 \dots n-1, 0 \dots m-1]$. Cần tìm tổng (hoặc giá trị nhỏ nhất/lớn nhất) trên một ma trận con $a[x_1 \dots x_2, y_1 \dots y_2]$, đồng thời hỗ trợ cập nhật từng phần tử ma trận (tức các truy vấn dạng $a[x][y]=p$).

Ta xây dựng cây đoạn hai chiều: trước tiên là cây đoạn theo tọa độ thứ nhất ($x$), sau đó theo tọa độ thứ hai ($y$).

Để dễ hình dung quá trình xây dựng, tạm quên rằng ma trận có hai chiều và chỉ xét tọa độ thứ nhất. Ta xây dựng cây đoạn một chiều thông thường chỉ theo tọa độ đó. Tuy nhiên, thay vì lưu một số trong mỗi đoạn, ta lưu cả một cây đoạn. Lúc này, ta nhớ rằng còn tọa độ thứ hai; nhưng vì tọa độ thứ nhất đã được cố định trong một đoạn $[l \dots r)$, thực chất ta làm việc với dải $a[l \dots r, 0 \dots m-1]$ và xây dựng cây đoạn cho dải đó.

Dưới đây là cách xây dựng cây đoạn hai chiều. Thực tế, quy trình gồm hai phần riêng biệt: xây dựng cây đoạn theo tọa độ $x$ (`build_x`) và theo tọa độ $y$ (`build_y`).

Với các nút lá trong `build_y`, cần phân biệt hai trường hợp: đoạn hiện tại của tọa độ thứ nhất $[tlx \dots trx]$ có độ dài $1$ hay lớn hơn $1$. Trường hợp đầu, ta lấy giá trị tương ứng từ ma trận; trường hợp sau, ta gộp giá trị của hai cây đoạn thuộc nút con trái và phải theo tọa độ $x$.

```cpp
void build_y(int vx, int lx, int rx, int vy, int ly, int ry) {
    if (ry - ly == 1) {
        if (rx - lx == 1)
            t[vx][vy] = a[lx][ly];
        else
            t[vx][vy] = t[vx*2][vy] + t[vx*2+1][vy];
    } else {
        int my = (ly + ry) / 2;
        build_y(vx, lx, rx, vy*2, ly, my);
        build_y(vx, lx, rx, vy*2+1, my, ry);
        t[vx][vy] = t[vx][vy*2] + t[vx][vy*2+1];
    }
}

void build_x(int vx, int lx, int rx) {
    if (rx - lx > 1) {
        int mx = (lx + rx) / 2;
        build_x(vx*2, lx, mx);
        build_x(vx*2+1, mx, rx);
    }
    build_y(vx, lx, rx, 1, 0, m);
}
```

Cây đoạn này vẫn dùng lượng bộ nhớ tuyến tính nhưng có hằng số lớn hơn: $16nm$. Rõ ràng, thủ tục `build_x` ở trên cũng chạy trong thời gian tuyến tính.

Tiếp theo, ta xử lý truy vấn. Trả lời truy vấn hai chiều theo cùng nguyên tắc: trước tiên chia truy vấn theo tọa độ thứ nhất; với mỗi nút đạt được, gọi cây đoạn tương ứng của tọa độ thứ hai.

```cpp
int sum_y(int vx, int vy, int tly, int try_, int ly, int ry) {
    if (ry <= tly || try_ <= ly) 
        return 0;
    if (ly <= tly && try_ <= ry)
        return t[vx][vy];
    int tmy = (tly + try_) / 2;
    return sum_y(vx, vy*2, tly, tmy, ly, ry)
         + sum_y(vx, vy*2+1, tmy, try_, ly, ry);
}

int sum_x(int vx, int tlx, int trx, int lx, int rx, int ly, int ry) {
    if (rx <= tlx || trx <= lx)
        return 0;
    if (lx <= tlx && trx <= rx)
        return sum_y(vx, 1, 0, m, ly, ry);
    int tmx = (tlx + trx) / 2;
    return sum_x(vx*2, tlx, tmx, lx, rx, ly, ry)
         + sum_x(vx*2+1, tmx, trx, lx, rx, ly, ry);
}
```

Hàm này chạy trong $O(\log n \log m)$: trước tiên đi xuống cây theo tọa độ thứ nhất, rồi với mỗi nút đã thăm trên cây này, thực hiện truy vấn trên cây đoạn tương ứng theo tọa độ thứ hai.

Cuối cùng, xét truy vấn cập nhật. Ta cần cập nhật cây đoạn khi giá trị của một phần tử $a[x][y]=p$ thay đổi. Chỉ các nút trên cây đoạn thứ nhất chứa tọa độ $x$ bị ảnh hưởng (có $O(\log n)$ nút); trong cây đoạn tương ứng với mỗi nút đó, chỉ các nút chứa tọa độ $y$ bị ảnh hưởng (có $O(\log m)$ nút). Vì vậy, cài đặt không khác nhiều so với trường hợp một chiều; chỉ cần đi xuống cây theo tọa độ thứ nhất rồi đến tọa độ thứ hai.

```cpp
void update_y(int vx, int lx, int rx, int vy, int ly, int ry, int x, int y, int new_val) {
    if (ry - ly == 1) {
        if (rx - lx == 1)
            t[vx][vy] = new_val;
        else
            t[vx][vy] = t[vx*2][vy] + t[vx*2+1][vy];
    } else {
        int my = (ly + ry) / 2;
        if (y <= my)
            update_y(vx, lx, rx, vy*2, ly, my, x, y, new_val);
        else
            update_y(vx, lx, rx, vy*2+1, my, ry, x, y, new_val);
        t[vx][vy] = t[vx][vy*2] + t[vx][vy*2+1];
    }
}

void update_x(int vx, int lx, int rx, int x, int y, int new_val) {
    if (rx - lx > 1) {
        int mx = (lx + rx) / 2;
        if (x <= mx)
            update_x(vx*2, lx, mx, x, y, new_val);
        else
            update_x(vx*2+1, mx, rx, x, y, new_val);
    }
    update_y(vx, lx, rx, 1, 0, m, x, y, new_val);
}
```

#### Nén cây đoạn hai chiều

Giả sử bài toán như sau: có $n$ điểm trên mặt phẳng, tọa độ của điểm thứ $i$ là $(x_i,y_i)$; cần trả lời truy vấn dạng “đếm số điểm nằm trong hình chữ nhật $((x_1,y_1),(x_2,y_2))$”.

Trong bài toán này, xây dựng cây đoạn hai chiều có $O(n^2)$ phần tử sẽ lãng phí bộ nhớ không hợp lý. Phần lớn bộ nhớ bị bỏ phí vì mỗi điểm chỉ có thể thuộc $O(\log n)$ đoạn trên cây theo tọa độ thứ nhất; do đó, tổng kích thước “hữu ích” của mọi đoạn trên cây theo tọa độ thứ hai chỉ là $O(n \log n)$.

Ta thực hiện như sau: tại mỗi nút của cây đoạn theo tọa độ thứ nhất, chỉ lưu cây đoạn được xây dựng từ các tọa độ thứ hai xuất hiện trong đoạn hiện tại theo tọa độ thứ nhất. Nói cách khác, khi xây dựng cây đoạn bên trong nút có chỉ số $vx$ và biên $tlx$, $trx$, ta chỉ xét các điểm có $x \in [tlx,trx]$ rồi xây dựng cây đoạn chỉ từ các điểm đó.

Như vậy, mỗi cây đoạn theo tọa độ thứ hai chỉ chiếm đúng lượng bộ nhớ cần thiết. Tổng bộ nhớ giảm xuống $O(n \log n)$. Ta vẫn có thể trả lời truy vấn trong $O(\log^2 n)$; chỉ cần tìm kiếm nhị phân theo tọa độ thứ hai, không làm tăng độ phức tạp.

Tuy nhiên, cấu trúc này không hỗ trợ được truy vấn cập nhật: nếu xuất hiện điểm mới, ta phải chèn phần tử mới vào giữa một cây đoạn nào đó theo tọa độ thứ hai, việc này không thể thực hiện hiệu quả.

Tóm lại, cây đoạn hai chiều sau khi nén như mô tả thực tế tương đương với biến thể cây đoạn một chiều ở phần [Lưu toàn bộ mảng con tại mỗi nút](#saving-the-entire-subarrays-in-each-vertex). Đặc biệt, cây đoạn hai chiều chỉ là trường hợp riêng của cách lưu mảng con tại mỗi nút. Do đó, nếu phải từ bỏ cây đoạn hai chiều vì không thể thực hiện một truy vấn, nên thử thay cây đoạn lồng nhau bằng cấu trúc dữ liệu mạnh hơn, chẳng hạn cây Cartesian.

### Lưu lại lịch sử các giá trị (cây đoạn bền vững)

Cấu trúc dữ liệu **bền vững** là cấu trúc dữ liệu giữ lại trạng thái trước đó sau mỗi lần cập nhật. Nhờ vậy, ta có thể truy cập bất kỳ phiên bản nào mình quan tâm và thực hiện truy vấn trên phiên bản đó.

Cây đoạn có thể được chuyển thành cấu trúc dữ liệu bền vững một cách hiệu quả cả về thời gian lẫn bộ nhớ. Ta muốn tránh sao chép toàn bộ cây trước mỗi lần cập nhật và vẫn giữ thời gian trả lời truy vấn đoạn là $O(\log n)$.

Thực tế, mỗi lần cập nhật cây đoạn chỉ thay đổi dữ liệu của $O(\log n)$ nút trên đường đi từ gốc. Vì vậy, nếu lưu cây đoạn bằng con trỏ (mỗi nút chứa con trỏ đến nút con trái và phải), khi cập nhật, ta chỉ cần tạo nút mới thay vì sửa các nút hiện có. Các nút không bị ảnh hưởng vẫn được dùng lại bằng cách trỏ đến các nút cũ. Như vậy, mỗi lần cập nhật tạo ra $O(\log n)$ nút mới, bao gồm cả nút gốc mới, còn phiên bản cây trước đó bắt đầu từ gốc cũ vẫn được giữ nguyên.

Dưới đây là ví dụ cài đặt cho cây đoạn đơn giản nhất: chỉ có truy vấn tính tổng và cập nhật một phần tử.

```cpp
struct Vertex {
    Vertex *l, *r;
    int sum;

    Vertex(int val) : l(nullptr), r(nullptr), sum(val) {}
    Vertex(Vertex *l, Vertex *r) : l(l), r(r), sum(0) {
        if (l) sum += l->sum;
        if (r) sum += r->sum;
    }
};

Vertex* build(int a[], int tl, int tr) {
    if (tr - tl == 1)
        return new Vertex(a[tl]);
    int tm = (tl + tr) / 2;
    return new Vertex(build(a, tl, tm), build(a, tm, tr));
}

int get_sum(Vertex* v, int tl, int tr, int l, int r) {
    if (r <= tl || tr <= l)
        return 0;
    if (l <= tl && tr <= r)
        return v->sum;
    int tm = (tl + tr) / 2;
    return get_sum(v->l, tl, tm, l, r)
         + get_sum(v->r, tm, tr, l, r);
}

Vertex* update(Vertex* v, int tl, int tr, int pos, int new_val) {
    if (tr - tl == 1)
        return new Vertex(new_val);
    int tm = (tl + tr) / 2;
    if (pos < tm)
        return new Vertex(update(v->l, tl, tm, pos, new_val), v->r);
    else
        return new Vertex(v->l, update(v->r, tm, tr, pos, new_val));
}
```

Sau mỗi lần cập nhật cây đoạn, ta nhận được một nút gốc mới. Để chuyển nhanh giữa các phiên bản cây đoạn, cần lưu các nút gốc này trong một mảng. Để dùng một phiên bản cụ thể, chỉ cần gọi truy vấn với nút gốc tương ứng.

Với cách tiếp cận trên, có thể chuyển gần như mọi cây đoạn thành cấu trúc dữ liệu bền vững.

#### Tìm số nhỏ thứ $k$ trong một đoạn {data-toc-label="Tìm số nhỏ thứ k trong một đoạn"}

Lần này, ta cần trả lời truy vấn dạng “phần tử nhỏ thứ $k$ trong đoạn $a[l \dots r)$ là gì?”. Có thể giải bằng tìm kiếm nhị phân và cây merge sort, nhưng mỗi truy vấn sẽ tốn $O(\log^3 n)$. Ta sẽ giải bài toán tương tự bằng cây đoạn bền vững trong $O(\log n)$.

Trước tiên, xét bài toán đơn giản hơn: chỉ xét mảng có các phần tử thỏa $0 \le a[i] < n$ và chỉ tìm số nhỏ thứ $k$ trong một tiền tố của mảng $a$. Sau đó, có thể dễ dàng mở rộng ý tưởng cho mảng không bị giới hạn và truy vấn trên đoạn bất kỳ. Lưu ý, ở đây ta dùng chỉ số bắt đầu từ $1$ cho mảng $a$.

Ta dùng cây đoạn đếm số lần xuất hiện của mọi giá trị, tức lưu biểu đồ tần suất của mảng. Các nút lá lưu số lần xuất hiện của các giá trị $0$, $1$, $\dots$, $n-1$ trong mảng; các nút khác lưu số lượng giá trị thuộc một đoạn nào đó xuất hiện trong mảng. Nói cách khác, ta tạo cây đoạn thông thường hỗ trợ truy vấn tổng trên biểu đồ tần suất.

Thay vì tạo riêng $n$ cây đoạn cho từng tiền tố có thể có, ta tạo một cây đoạn bền vững chứa cùng thông tin. Bắt đầu với cây đoạn rỗng (mọi số đếm bằng $0$) có gốc `root_0`, rồi lần lượt thêm các phần tử $a[1]$, $a[2]$, $\dots$, $a[n]$. Mỗi lần cập nhật tạo một nút gốc mới; gọi `root_i` là gốc của cây đoạn sau khi đã thêm $i$ phần tử đầu của $a$. Cây có gốc `root_i` chứa biểu đồ tần suất của tiền tố $a[1 \dots i]$. Dùng cây này, có thể tìm vị trí của phần tử thứ $k$ trong $O(\log n)$ theo kỹ thuật ở phần [Đếm số phần tử bằng 0, tìm số 0 thứ $k$](#counting-zero-search-kth).

Bây giờ xét bài toán không bị giới hạn.

Trước tiên, bỏ giới hạn truy vấn: thay vì chỉ truy vấn trên tiền tố $a$, ta muốn dùng một đoạn $a[l \dots r)$. Ta cần cây đoạn biểu diễn biểu đồ tần suất của các phần tử trong $a[l \dots r)$. Cây đó chính là hiệu giữa cây đoạn có gốc `root_r` và cây có gốc `root_{l-1}`: mỗi nút trong cây đoạn của $[l \dots r)$ được tính bằng giá trị tại nút tương ứng của cây `root_r` trừ đi giá trị tại nút tương ứng của cây `root_{l-1}`.

Trong cài đặt hàm `find_kth`, ta truyền hai con trỏ nút và tính số lượng/tổng của đoạn hiện tại bằng hiệu giữa hai nút.

Dưới đây là các hàm `build`, `update` và `find_kth` đã sửa đổi:

```{.cpp file=kth_smallest_persistent_segment_tree}
Vertex* build(int tl, int tr) {
    if (tr - tl == 1)
        return new Vertex(0);
    int tm = (tl + tr) / 2;
    return new Vertex(build(tl, tm), build(tm, tr));
}

Vertex* update(Vertex* v, int tl, int tr, int pos) {
    if (tr - tl == 1)
        return new Vertex(v->sum+1);
    int tm = (tl + tr) / 2;
    if (pos < tm)
        return new Vertex(update(v->l, tl, tm, pos), v->r);
    else
        return new Vertex(v->l, update(v->r, tm, tr, pos));
}

int find_kth(Vertex* vl, Vertex *vr, int tl, int tr, int k) {
    if (tr - tl == 1)
    	return tl;
    int tm = (tl + tr) / 2, left_count = vr->l->sum - vl->l->sum;
    if (left_count >= k)
    	return find_kth(vl->l, vr->l, tl, tm, k);
    return find_kth(vl->r, vr->r, tm, tr, k-left_count);
}
```

Như đã nêu, cần lưu gốc của cây đoạn ban đầu cùng mọi gốc sau mỗi lần cập nhật. Dưới đây là mã xây dựng cây đoạn bền vững trên vectơ `a` có phần tử trong đoạn $[0,\text{MAX\_VALUE}]$.

```{.cpp file=kth_smallest_persistent_segment_tree_build}
int tl = 0, tr = MAX_VALUE + 1;
std::vector<Vertex*> roots;
roots.push_back(build(tl, tr));
for (int i = 0; i < a.size(); i++) {
    roots.push_back(update(roots.back(), tl, tr, a[i]));
}

// find the 5th smallest number from the subarray [a[2], a[3], ..., a[19]]
int result = find_kth(roots[2], roots[20], tl, tr, 5);
```

Tiếp theo là cách xử lý phần tử mảng không bị giới hạn: dùng nén tọa độ để biến mảng bất kỳ thành mảng có giá trị trong một đoạn liên tiếp. Phần tử nhỏ nhất được gán giá trị $0$, phần tử nhỏ thứ hai được gán $1$, v.v. Có thể dễ dàng tạo các bảng tra cứu (chẳng hạn dùng $\text{map}$) để chuyển giá trị thành chỉ số và ngược lại trong $O(\log n)$.

### Cây đoạn động

(Được gọi như vậy vì hình dạng cây thay đổi và các nút thường được cấp phát động. Cấu trúc này còn được gọi là _cây đoạn ẩn_ hoặc _cây đoạn thưa_.)

Trước đây, ta xét trường hợp có thể xây dựng cây đoạn ban đầu. Nhưng nếu ban đầu toàn bộ miền có một giá trị mặc định, còn kích thước miền quá lớn để xây dựng trước thì sao?

Ta giải quyết bằng cách tạo cây đoạn một cách lười biếng (từng phần). Ban đầu, chỉ tạo nút gốc; các nút khác chỉ được tạo khi cần. Khi đó, dùng cài đặt bằng con trỏ (trước khi đi xuống nút con, kiểm tra xem nút đó đã được tạo chưa; nếu chưa thì tạo). Mỗi truy vấn vẫn chỉ tốn $O(\log n)$, đủ nhỏ với hầu hết ứng dụng (chẳng hạn $\log_2 10^9 \approx 30$).

Cài đặt dưới đây hỗ trợ hai truy vấn: cộng giá trị tại một vị trí (ban đầu mọi giá trị bằng $0$) và tính tổng mọi giá trị trong một đoạn. `Vertex(0, n)` là nút gốc của cây ẩn.

```cpp
struct Vertex {
    int left, right;
    int sum = 0;
    Vertex *left_child = nullptr, *right_child = nullptr;

    Vertex(int lb, int rb) {
        left = lb;
        right = rb;
    }

    void extend() {
        if (!left_child && left + 1 < right) {
            int t = (left + right) / 2;
            left_child = new Vertex(left, t);
            right_child = new Vertex(t, right);
        }
    }

    void add(int k, int x) {
        extend();
        sum += x;
        if (left_child) {
            if (k < left_child->right)
                left_child->add(k, x);
            else
                right_child->add(k, x);
        }
    }

    int get_sum(int lq, int rq) {
        if (lq <= left && right <= rq)
            return sum;
        if (max(left, lq) >= min(right, rq))
            return 0;
        extend();
        return left_child->get_sum(lq, rq) + right_child->get_sum(lq, rq);
    }
};
```

Rõ ràng, có thể mở rộng ý tưởng này theo nhiều hướng, chẳng hạn thêm hỗ trợ cập nhật đoạn bằng lan truyền trễ.

## Bài tập thực hành

* [SPOJ - KQUERY](http://www.spoj.com/problems/KQUERY/) [Cây đoạn bền vững / cây merge sort]
* [Codeforces - The Brega Game](https://codeforces.com/gym/106667/problem/J)
* [Codeforces - Xenia and Bit Operations](https://codeforces.com/problemset/problem/339/D)
* [UVA 11402 - Ahoy, Pirates!](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2397)
* [SPOJ - GSS3](http://www.spoj.com/problems/GSS3/)
* [Codeforces - Sereja And Brackets](https://codeforces.com/contest/380/problem/C)
* [Codeforces - Distinct Characters Queries](https://codeforces.com/problemset/problem/1234/D)
* [Codeforces - Knight Tournament](https://codeforces.com/contest/356/problem/A) [Cho người mới bắt đầu]
* [Codeforces - Ant colony](https://codeforces.com/contest/474/problem/F)
* [Codeforces - Drazil and Park](https://codeforces.com/contest/515/problem/E)
* [Codeforces - Circular RMQ](https://codeforces.com/problemset/problem/52/C)
* [Codeforces - Lucky Array](https://codeforces.com/contest/121/problem/E)
* [Codeforces - The Child and Sequence](https://codeforces.com/contest/438/problem/D)
* [Codeforces - DZY Loves Fibonacci Numbers](https://codeforces.com/contest/446/problem/C) [Lan truyền trễ]
* [Codeforces - Alphabet Permutations](https://codeforces.com/problemset/problem/610/E)
* [Codeforces - Eyes Closed](https://codeforces.com/problemset/problem/895/E)
* [Codeforces - Kefa and Watch](https://codeforces.com/problemset/problem/580/E)
* [Codeforces - A Simple Task](https://codeforces.com/problemset/problem/558/E)
* [Codeforces - SUM and REPLACE](https://codeforces.com/problemset/problem/920/F)
* [Codeforces - XOR on Segment](https://codeforces.com/problemset/problem/242/E) [Lan truyền trễ]
* [Codeforces - Please, another Queries on Array?](https://codeforces.com/problemset/problem/1114/F) [Lan truyền trễ]
* [COCI - Deda](https://oj.uz/problem/view/COCI17_deda) [Phần tử cuối cùng không lớn hơn x / tìm kiếm nhị phân]
* [Codeforces - The Untended Antiquity](https://codeforces.com/problemset/problem/869/E) [Hai chiều]
* [CSES - Hotel Queries](https://cses.fi/problemset/task/1143)
* [CSES - Polynomial Queries](https://cses.fi/problemset/task/1736)
* [CSES - Range Updates and Sums](https://cses.fi/problemset/task/1735)
