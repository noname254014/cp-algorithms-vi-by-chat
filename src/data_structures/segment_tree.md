---
tags:
  - Translated
e_maxx_link: segment_tree
---

# Cây phân đoạn (Segment Tree) { #segment-tree }

Cây phân đoạn (Segment Tree) là một cấu trúc dữ liệu lưu thông tin về các khoảng của mảng dưới dạng một cây. Nhờ đó ta có thể trả lời hiệu quả các truy vấn trên khoảng của mảng, đồng thời vẫn đủ linh hoạt để sửa mảng nhanh.
Điều này bao gồm tính tổng các phần tử liên tiếp $a[l \dots r)$, hoặc tìm phần tử nhỏ nhất trong một khoảng như vậy trong thời gian $O(\log n)$.
Giữa các lần trả lời truy vấn như thế, cây phân đoạn còn cho phép sửa mảng bằng cách thay một phần tử, thậm chí thay đổi các phần tử của cả một đoạn con (ví dụ gán mọi phần tử $a[l \dots r)$ bằng một giá trị bất kỳ, hoặc cộng một giá trị vào mọi phần tử trong đoạn con).

Nhìn chung, cây phân đoạn là một cấu trúc dữ liệu rất linh hoạt, và rất nhiều bài toán có thể giải được bằng nó.
Ngoài ra, ta cũng có thể áp dụng các phép toán phức tạp hơn và trả lời các truy vấn phức tạp hơn (xem [Các phiên bản nâng cao của cây phân đoạn](segment_tree.md#advanced-versions-of-segment-trees)).
Đặc biệt, cây phân đoạn có thể dễ dàng tổng quát hóa lên các chiều lớn hơn.
Chẳng hạn, với cây phân đoạn hai chiều, ta có thể trả lời các truy vấn tổng hoặc nhỏ nhất trên một hình chữ nhật con của ma trận cho trước chỉ trong thời gian $O(\log^2 n)$.

Một tính chất quan trọng của cây phân đoạn là chúng chỉ cần lượng bộ nhớ tuyến tính.
Cây phân đoạn chuẩn cần $4n$ nút để làm việc trên mảng kích thước $n$.

## Dạng đơn giản nhất của cây phân đoạn { #simplest-form-of-a-segment-tree }

Để bắt đầu dễ dàng, ta xét dạng đơn giản nhất của cây phân đoạn.
Ta muốn trả lời hiệu quả các truy vấn tổng.
Định nghĩa hình thức của bài toán là:
Cho một mảng $a[0 \dots n-1]$, cây phân đoạn phải có khả năng tìm tổng các phần tử giữa hai chỉ số $l$ và $r$ (tức tính tổng $\sum_{i=l}^r a[i]$), đồng thời xử lý việc thay đổi giá trị các phần tử trong mảng (tức thực hiện các phép gán dạng $a[i] = x$).
Cây phân đoạn phải xử lý được **cả hai** loại truy vấn trong thời gian $O(\log n)$.

Đây là một cải tiến so với các cách tiếp cận đơn giản hơn.
Cài đặt mảng trực tiếp — chỉ dùng một mảng đơn giản — có thể cập nhật phần tử trong $O(1)$, nhưng cần $O(n)$ để tính mỗi truy vấn tổng.
Còn tổng tiền tố tính trước có thể trả lời truy vấn tổng trong $O(1)$, nhưng cập nhật một phần tử của mảng đòi hỏi $O(n)$ thay đổi trên các tổng tiền tố.

### Cấu trúc của cây phân đoạn { #structure-of-the-segment-tree }

Khi nói đến các đoạn của mảng, ta có thể dùng cách chia và trị.
Ta tính và lưu tổng các phần tử của toàn bộ mảng, tức tổng của đoạn $a[0 \dots n-1]$.
Sau đó ta chia mảng thành hai nửa $a[0 \dots (n-1)/2]$ và $a[(n+1)/2 \dots n-1]$, tính tổng của mỗi nửa và lưu lại.
Mỗi nửa trong hai nửa đó lại được chia đôi, cứ thế cho đến khi mọi đoạn đều có kích thước $1$.

Ta có thể xem các đoạn này tạo thành một cây nhị phân:
gốc của cây là đoạn $a[0 \dots n-1]$, và mỗi nút (trừ các nút lá) có đúng hai nút con.
Đây là lý do cấu trúc dữ liệu được gọi là "cây phân đoạn", dù trong hầu hết các cài đặt cây không được dựng tường minh (xem [Cài đặt](segment_tree.md#implementation)).

Dưới đây là hình minh họa một cây phân đoạn như vậy trên mảng $a = [1, 3, -2, 8, -7]$:

!["Cây phân đoạn tổng" ](sum-segment-tree.png)

Từ mô tả ngắn gọn này về cấu trúc dữ liệu, ta đã có thể kết luận rằng cây phân đoạn chỉ cần số nút tuyến tính.
Tầng đầu tiên của cây chứa một nút (gốc), tầng thứ hai chứa hai nút, tầng thứ ba chứa bốn nút, cho đến khi số nút đạt $n$.
Vì vậy số nút trong trường hợp xấu nhất có thể ước lượng bằng tổng $1 + 2 + 4 + \dots + 2^{\lceil\log_2 n\rceil} \lt 2^{\lceil\log_2 n\rceil + 1} \lt 4n$.

Đáng chú ý là mỗi khi $n$ không phải lũy thừa của hai, không phải tất cả các tầng của cây phân đoạn đều được lấp đầy.
Ta có thể thấy điều đó trong hình.
Hiện tại ta có thể tạm quên điều này, nhưng nó sẽ trở nên quan trọng sau này khi cài đặt.

Chiều cao của cây phân đoạn là $O(\log n)$, vì khi đi từ gốc xuống các lá, kích thước các đoạn giảm xấp xỉ một nửa.

### Dựng cây { #construction }

Trước khi dựng cây phân đoạn, ta cần quyết định:

1. *giá trị* được lưu ở mỗi nút của cây phân đoạn.
   Ví dụ, trong cây phân đoạn tổng, một nút sẽ lưu tổng các phần tử trong khoảng $[l, r]$ của nó.
2. phép *gộp* (merge) hợp nhất hai nút anh em trong cây phân đoạn.
   Ví dụ, trong cây phân đoạn tổng, hai nút tương ứng với các khoảng $a[l_1 \dots r_1]$ và $a[l_2 \dots r_2]$ sẽ được gộp thành một nút tương ứng với khoảng $a[l_1 \dots r_2]$ bằng cách cộng giá trị của hai nút.

Lưu ý rằng một nút là "nút lá" nếu đoạn tương ứng của nó chỉ bao phủ một giá trị trong mảng ban đầu. Nó nằm ở tầng thấp nhất của cây phân đoạn. Giá trị của nó bằng phần tử $a[i]$ tương ứng.

Bây giờ, để dựng cây phân đoạn, ta bắt đầu ở tầng dưới cùng (các nút lá) và gán cho chúng giá trị tương ứng. Dựa trên các giá trị này, ta có thể tính giá trị của tầng trước bằng hàm `merge`.
Và dựa trên các giá trị đó, ta tính giá trị của tầng trước nữa, lặp lại thủ tục cho đến khi đạt nút gốc.

Tiện lợi hơn là mô tả phép toán này đệ quy theo chiều ngược lại, tức từ nút gốc đến các nút lá. Thủ tục dựng, nếu được gọi trên một nút không phải lá, sẽ làm như sau:

1. đệ quy dựng giá trị của hai nút con
2. gộp các giá trị đã tính của hai con đó.

Ta bắt đầu dựng từ nút gốc, và nhờ đó có thể tính toàn bộ cây phân đoạn.

Độ phức tạp thời gian của phép dựng này là $O(n)$, giả sử phép gộp chạy trong thời gian hằng số (phép gộp được gọi $n-1$ lần, bằng số nút trong của cây phân đoạn).

### Truy vấn tổng { #sum-queries }

Hiện tại ta sẽ trả lời các truy vấn tổng. Đầu vào là hai số nguyên $l$ và $r$, và ta phải tính tổng của đoạn $a[l \dots r)$ trong thời gian $O(\log n)$.

Để làm việc này, ta sẽ duyệt cây phân đoạn và dùng các tổng đã tính trước của các đoạn.
Giả sử ta đang ở nút bao phủ đoạn $a[tl \dots tr)$.
Có ba trường hợp có thể xảy ra:
1. $[tl \dots tr)$ nằm hoàn toàn trong $[l \dots r)$: Trong trường hợp này, ta biết chắc tổng của đoạn này là một phần của đáp án cuối cùng, nên ta trả về tổng đó.
2. $[tl \dots tr)$ phủ một phần $[l \dots r)$: Trong trường hợp này, ta không thể đưa tổng của nút này vào và phải khám phá cả hai con trái và phải. Trước tiên ta đi đến con trái ($[tl \dots tm)$), tính đáp án một phần cho nút này (tức tổng giá trị của giao giữa đoạn truy vấn và đoạn của con trái), rồi đi đến con phải ($[tm \dots tr)$), tính đáp án một phần dùng nút đó, sau đó kết hợp các đáp án bằng cách cộng chúng.
3. Không có giao giữa $[tl \dots tr)$ và $[l \dots r)$: Đoạn này không đóng góp vào tổng, nên ta trả về số 0.

Vì vậy, xử lý một truy vấn tổng là một hàm đệ quy tự gọi mình với con trái và con phải cho đến khi tìm thấy chồng lấn hoàn toàn hoặc không chồng lấn giữa các khoảng.

Nói cách khác, việc tính truy vấn là một lần duyệt cây, lan ra tất cả các nhánh cần thiết của cây, và dùng các giá trị tổng đã tính trước của các đoạn trong cây.

Rõ ràng ta sẽ bắt đầu duyệt từ nút gốc của cây phân đoạn.

Thủ tục được minh họa trong hình sau.
Lại dùng mảng $a = [1, 3, -2, 8, -7]$, và ở đây ta muốn tính tổng $\sum_{i=2}^4 a[i]$.
Các nút được tô màu sẽ được thăm, và ta sẽ dùng các giá trị đã tính trước của các nút xanh lá.
Điều này cho ta kết quả $-2 + 1 = -1$.

!["Truy vấn cây phân đoạn tổng" ](sum-segment-tree-query.png)

Vì sao độ phức tạp của thuật toán này là $O(\log n)$?
Để chứng minh độ phức tạp này, ta nhìn từng tầng của cây.
Hóa ra, ở mỗi tầng ta chỉ thăm không quá bốn nút.
Và vì chiều cao của cây là $O(\log n)$, ta nhận được thời gian chạy mong muốn.

Ta có thể chứng minh mệnh đề này (tối đa bốn nút ở mỗi tầng) đúng bằng quy nạp.
Ở tầng đầu tiên, ta chỉ thăm một nút, nút gốc, nên ở đây ta thăm ít hơn bốn nút.
Bây giờ hãy xem một tầng tùy ý.
Theo giả thiết quy nạp, ta thăm tối đa bốn nút.
Nếu ta chỉ thăm tối đa hai nút, tầng tiếp theo có tối đa bốn nút. Điều đó hiển nhiên, vì mỗi nút chỉ có thể gây ra tối đa hai lời gọi đệ quy.
Vậy hãy giả sử ta thăm ba hoặc bốn nút ở tầng hiện tại.
Từ các nút đó, ta sẽ phân tích kỹ hơn các nút ở giữa.
Vì truy vấn tổng hỏi tổng của một đoạn con liên tục, ta biết rằng các đoạn tương ứng với các nút được thăm ở giữa sẽ được bao phủ hoàn toàn bởi đoạn của truy vấn tổng.
Do đó các nút này sẽ không tạo lời gọi đệ quy nào.
Vậy chỉ có nút ngoài cùng bên trái và nút ngoài cùng bên phải mới có khả năng tạo lời gọi đệ quy.
Và chúng chỉ tạo tối đa bốn lời gọi đệ quy, nên tầng tiếp theo cũng sẽ thỏa mãn khẳng định.
Ta có thể nói rằng một nhánh tiến về biên trái của truy vấn, và nhánh thứ hai tiến về biên phải.

Vì vậy ta thăm tối đa $4 \log n$ nút tổng cộng, và điều đó tương đương thời gian chạy $O(\log n)$.

Tóm lại, truy vấn hoạt động bằng cách chia đoạn đầu vào thành vài đoạn con mà tất cả các tổng đã được tính trước và lưu trong cây.
Và nếu ta ngừng chia mỗi khi đoạn truy vấn trùng với đoạn của nút, thì ta chỉ cần $O(\log n)$ đoạn như vậy, đó chính là hiệu quả của cây phân đoạn.

### Truy vấn cập nhật { #update-queries }

Bây giờ ta muốn sửa một phần tử cụ thể trong mảng, giả sử ta muốn thực hiện phép gán $a[i] = x$.
Và ta phải dựng lại cây phân đoạn sao cho nó tương ứng với mảng mới đã sửa.

Truy vấn này dễ hơn truy vấn tổng.
Mỗi tầng của cây phân đoạn tạo thành một phân hoạch của mảng.
Do đó phần tử $a[i]$ chỉ đóng góp vào một đoạn ở mỗi tầng.
Vậy chỉ cần cập nhật $O(\log n)$ nút.

Dễ thấy rằng yêu cầu cập nhật có thể cài đặt bằng một hàm đệ quy.
Hàm nhận nút cây hiện tại, và nó đệ quy gọi chính nó với một trong hai nút con (nút có đoạn chứa $a[i]$), sau đó tính lại giá trị tổng của nó, tương tự như cách làm trong phương thức dựng (tức là tổng của hai con).

Lại là một hình minh họa dùng cùng mảng.
Ở đây ta thực hiện cập nhật $a[2] = 3$.
Các nút xanh lá là các nút ta thăm và cập nhật.

!["Cập nhật cây phân đoạn tổng" ](sum-segment-tree-update.png)

### Cài đặt ### { #implementation}

Vấn đề chính là cách lưu cây phân đoạn.
Đương nhiên ta có thể định nghĩa một struct $\text{Vertex}$ và tạo các đối tượng lưu biên của đoạn, tổng của nó và thêm cả con trỏ tới các nút con.
Tuy nhiên, điều này đòi hỏi lưu rất nhiều thông tin dư thừa dưới dạng con trỏ.
Ta sẽ dùng một mẹo đơn giản để làm việc này hiệu quả hơn nhiều bằng cách dùng một _cấu trúc dữ liệu ngầm_: chỉ lưu các tổng trong một mảng.
(Cách tương tự được dùng cho heap nhị phân.)
Tổng của nút gốc ở chỉ số 1, tổng của hai nút con của nó ở chỉ số 2 và 3, tổng của các con của hai nút đó ở chỉ số 4 đến 7, vân vân.
Với đánh chỉ số từ 1, tiện lợi là con trái của nút ở chỉ số $i$ được lưu ở chỉ số $2i$, và con phải ở chỉ số $2i + 1$.
Tương đương, cha của nút ở chỉ số $i$ được lưu ở $i/2$ (chia nguyên).

Điều này đơn giản hóa cài đặt rất nhiều.
Ta không cần lưu cấu trúc cây trong bộ nhớ.
Nó được định nghĩa ngầm.
Ta chỉ cần một mảng chứa tổng của tất cả các đoạn.

Như đã lưu ý trước đó, ta cần lưu tối đa $4n$ nút.
Có thể ít hơn, nhưng để tiện lợi ta luôn cấp một mảng kích thước $4n$.
Sẽ có một số phần tử trong mảng tổng không tương ứng với nút nào trong cây thực tế, nhưng điều này không làm cài đặt phức tạp hơn.

Vậy ta lưu cây phân đoạn đơn giản dưới dạng mảng $t[]$ có kích thước gấp bốn lần kích thước đầu vào $n$:

```{.cpp file=segment_tree_implementation_definition}
int n, t[4*MAXN];
```

Thủ tục dựng cây phân đoạn từ một mảng $a[]$ cho trước trông như sau:
nó là một hàm đệ quy với các tham số $a[]$ (mảng đầu vào), $v$ (chỉ số của nút hiện tại), và các biên $tl$ và $tr$ của đoạn hiện tại.
Trong chương trình chính, hàm này sẽ được gọi với các tham số của nút gốc: $v = 1$, $tl = 0$, và $tr = n$.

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

Tiếp theo, hàm trả lời truy vấn tổng cũng là một hàm đệ quy, nhận thông tin về nút/đoạn hiện tại (tức chỉ số $v$ và các biên $tl$ và $tr$), và cả thông tin về các biên của truy vấn, $l$ và $r$.
Để đơn giản hóa mã, hàm này luôn thực hiện hai lời gọi đệ quy, ngay cả khi chỉ cần một — trong trường hợp đó lời gọi đệ quy thừa sẽ có $l > r$, và điều này có thể dễ dàng bắt được bằng một kiểm tra bổ sung ở đầu hàm.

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

Cuối cùng là truy vấn cập nhật. Hàm cũng nhận thông tin về nút/đoạn hiện tại, và thêm tham số của truy vấn cập nhật (tức vị trí của phần tử và giá trị mới của nó).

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

### Cài đặt tiết kiệm bộ nhớ { #memory-efficient-implementation }

Hầu hết mọi người dùng cài đặt ở mục trước. Nếu bạn nhìn mảng `t`, bạn sẽ thấy nó đi theo cách đánh số các nút cây theo thứ tự duyệt BFS (duyệt theo tầng).
Với cách duyệt này, con của nút $v$ lần lượt là $2v$ và $2v + 1$.
Tuy nhiên nếu $n$ không phải lũy thừa của hai, cách này sẽ bỏ qua một số chỉ số và để lại một phần mảng `t` không dùng.
Lượng bộ nhớ bị giới hạn bởi $4n$, dù cây phân đoạn của mảng $n$ phần tử chỉ cần $2n - 1$ nút.

Tuy nhiên có thể giảm được.
Ta đánh số lại các nút của cây theo thứ tự duyệt Euler (duyệt tiền tố), và viết tất cả các nút này cạnh nhau.

Hãy xem một nút ở chỉ số $v$, và cho nó phụ trách đoạn $[l, r]$, và cho $mid = \dfrac{l + r}{2}$.
Rõ ràng con trái sẽ có chỉ số $v + 1$.
Con trái phụ trách đoạn $[l, mid]$, tức tổng cộng sẽ có $2 * (mid - l + 1) - 1$ nút trong cây con của con trái.
Vì vậy ta có thể tính chỉ số của con phải của $v$. Chỉ số đó sẽ là $v + 2 * (mid - l + 1)$.
Nhờ cách đánh số này ta đạt được việc giảm bộ nhớ cần thiết xuống $2n$.

## <a name="advanced-versions-of-segment-trees"></a>Các phiên bản nâng cao của cây phân đoạn { #advanced-versions-of-segment-trees }

Cây phân đoạn là một cấu trúc dữ liệu rất linh hoạt, và cho phép các biến thể cùng mở rộng theo nhiều hướng khác nhau.
Hãy thử phân loại chúng dưới đây.

### Truy vấn phức tạp hơn { #more-complex-queries }

Có thể khá dễ để thay đổi cây phân đoạn theo một hướng sao cho nó tính các truy vấn khác (ví dụ tính min / max thay vì tổng), nhưng cũng có thể rất không tầm thường.

#### Tìm giá trị lớn nhất { #finding-the-maximum }

Hãy thay đổi nhẹ điều kiện của bài toán mô tả ở trên: thay vì truy vấn tổng, bây giờ ta sẽ thực hiện truy vấn lớn nhất.

Cây sẽ có cấu trúc giống hệt cây mô tả ở trên.
Ta chỉ cần thay đổi cách $t[v]$ được tính trong các hàm $\text{build}$ và $\text{update}$.
$t[v]$ bây giờ sẽ lưu giá trị lớn nhất của đoạn tương ứng.
Và ta cũng cần thay đổi cách tính giá trị trả về của hàm $\text{sum}$ (thay phép cộng bằng phép lấy lớn nhất).

Đương nhiên bài toán này có thể dễ dàng đổi thành tính nhỏ nhất thay vì lớn nhất.

Thay vì chỉ cách cài đặt cho bài toán này, ta sẽ đưa cài đặt cho một phiên bản phức tạp hơn của nó ở mục tiếp theo.

#### Tìm giá trị lớn nhất và số lần nó xuất hiện { #finding-the-maximum-and-the-number-of-times-it-appears }

Bài này rất giống bài trước.
Ngoài việc tìm giá trị lớn nhất, ta còn phải tìm số lần giá trị lớn nhất xuất hiện.

Để giải bài này, ta lưu một cặp số ở mỗi nút trong cây:
Ngoài giá trị lớn nhất, ta còn lưu số lần xuất hiện của nó trong đoạn tương ứng.
Việc xác định cặp đúng cần lưu ở $t[v]$ vẫn có thể làm trong thời gian hằng số bằng thông tin của các cặp lưu ở các nút con.
Gộp hai cặp như vậy nên làm trong một hàm riêng, vì đây sẽ là phép toán ta thực hiện khi dựng cây, khi trả lời truy vấn lớn nhất và khi thực hiện các sửa đổi.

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
#### Tính ước chung lớn nhất / bội chung nhỏ nhất { #compute-the-greatest-common-divisor-least-common-multiple }

Trong bài này ta muốn tính GCD / LCM của tất cả các số trong các khoảng cho trước của mảng.

Biến thể thú vị này của cây phân đoạn có thể giải đúng như cách ta đã suy ra cho các cây phân đoạn dùng cho truy vấn tổng / nhỏ nhất / lớn nhất:
đủ để ở mỗi nút của cây lưu GCD / LCM của đoạn tương ứng.
Gộp hai nút có thể làm bằng cách tính GCD / LCM của cả hai nút.

#### Đếm số số 0, tìm số 0 thứ $k$ { #counting-zero-search-kth data-toc-label="Đếm số số 0, tìm số 0 thứ k"}

Trong bài này ta muốn tìm số lượng số 0 trong một khoảng cho trước, và thêm nữa tìm chỉ số của số 0 thứ $k$ bằng một hàm thứ hai.

Lại phải thay đổi giá trị lưu của cây một chút:
Lần này ta sẽ lưu số lượng số 0 trong mỗi đoạn trong $t[]$.
Khá rõ ràng cách cài đặt các hàm $\text{build}$, $\text{update}$ và $\text{count_zero}$: ta có thể đơn giản dùng ý tưởng từ bài toán truy vấn tổng.
Vậy ta đã giải phần đầu của bài toán.

Bây giờ ta học cách giải bài toán tìm số 0 thứ $k$ trong mảng $a[]$.
Để làm bài này, ta sẽ đi xuống cây phân đoạn, bắt đầu ở nút gốc, và mỗi lần đi đến con trái hoặc con phải, tùy theo đoạn nào chứa số 0 thứ $k$.
Để quyết định đi đến con nào, đủ để nhìn số lượng số 0 xuất hiện trong đoạn tương ứng với nút trái.
Nếu số đếm đã tính trước này lớn hơn hoặc bằng $k$, cần đi xuống con trái, ngược lại đi xuống con phải.
Chú ý, nếu ta chọn con phải, phải trừ số số 0 của con trái khỏi $k$.

Trong cài đặt, ta có thể xử lý trường hợp đặc biệt, $a[]$ chứa ít hơn $k$ số 0, bằng cách trả về -1.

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

#### Tìm tiền tố của mảng có tổng cho trước { #searching-for-an-array-prefix-with-a-given-amount }

Bài toán như sau:
với một giá trị $x$ cho trước, ta phải nhanh chóng tìm chỉ số nhỏ nhất $i$ sao cho tổng $i$ phần tử đầu của mảng $a[]$ lớn hơn hoặc bằng $x$ (giả sử mảng $a[]$ chỉ chứa các giá trị không âm).

Bài này có thể giải bằng tìm kiếm nhị phân, tính tổng các tiền tố bằng cây phân đoạn.
Tuy nhiên điều này sẽ dẫn đến lời giải $O(\log^2 n)$.

Thay vào đó ta có thể dùng ý tưởng giống mục trước, và tìm vị trí bằng cách đi xuống cây:
mỗi lần đi sang trái hoặc phải, tùy theo tổng của con trái.
Nhờ đó tìm được đáp án trong thời gian $O(\log n)$.

#### Tìm phần tử đầu tiên lớn hơn một giá trị cho trước { #searching-for-the-first-element-greater-than-a-given-amount }

Bài toán như sau:
với giá trị $x$ và khoảng $a[l \dots r)$ cho trước, tìm $i$ nhỏ nhất trong khoảng $a[l \dots r)$ sao cho $a[i]$ lớn hơn $x$.

Bài này có thể giải bằng tìm kiếm nhị phân trên các truy vấn tiền tố max bằng cây phân đoạn.
Tuy nhiên, điều này sẽ dẫn đến lời giải $O(\log^2 n)$.

Thay vào đó, ta có thể dùng ý tưởng giống các mục trước, và tìm vị trí bằng cách đi xuống cây:
mỗi lần đi sang trái hoặc phải, tùy theo giá trị lớn nhất của con trái.
Nhờ đó tìm được đáp án trong thời gian $O(\log n)$.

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

#### Tìm các đoạn con có tổng lớn nhất { #finding-subsegments-with-the-maximal-sum }

Ở đây lại nhận một khoảng $a[l \dots r)$ cho mỗi truy vấn, lần này ta phải tìm một đoạn con $a[l^\prime \dots r^\prime)$ sao cho $l \le l^\prime$ và $r^\prime \le r$ và tổng các phần tử của đoạn này là lớn nhất.
Như trước, ta cũng muốn có thể sửa các phần tử riêng lẻ của mảng.
Các phần tử của mảng có thể âm, và đoạn con tối ưu có thể rỗng (ví dụ nếu mọi phần tử đều âm).

Bài này là một cách dùng không tầm thường của cây phân đoạn.
Lần này ta sẽ lưu bốn giá trị cho mỗi nút:
tổng của đoạn, tổng tiền tố lớn nhất, tổng hậu tố lớn nhất, và tổng của đoạn con lớn nhất trong nó.
Nói cách khác, với mỗi đoạn của cây phân đoạn, đáp án đã được tính trước cũng như đáp án cho các đoạn chạm biên trái và biên phải của đoạn.

Làm sao dựng cây với dữ liệu như vậy?
Lại tính nó theo kiểu đệ quy:
trước tiên tính cả bốn giá trị cho con trái và con phải, rồi gộp chúng để có bốn giá trị cho nút hiện tại.
Lưu ý đáp án cho nút hiện tại là một trong:

 * đáp án của con trái, nghĩa là đoạn con tối ưu nằm hoàn toàn trong đoạn của con trái
 * đáp án của con phải, nghĩa là đoạn con tối ưu nằm hoàn toàn trong đoạn của con phải
 * tổng của tổng hậu tố lớn nhất của con trái và tổng tiền tố lớn nhất của con phải, nghĩa là đoạn con tối ưu giao với cả hai con.

Vậy đáp án cho nút hiện tại là giá trị lớn nhất trong ba giá trị này.
Tính tổng tiền tố / hậu tố lớn nhất còn dễ hơn.
Dưới đây là cài đặt hàm $\text{combine}$, nhận chỉ dữ liệu từ con trái và con phải, và trả về dữ liệu của nút hiện tại.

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

Dùng hàm $\text{combine}$, dễ dàng dựng cây phân đoạn.
Ta có thể cài đặt nó đúng như các cài đặt trước.
Để khởi tạo các nút lá, ta thêm hàm phụ trợ $\text{make_data}$, hàm sẽ trả về một đối tượng $\text{data}$ chứa thông tin của một giá trị đơn.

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

Chỉ còn lại cách tính đáp án cho một truy vấn.
Để trả lời nó, ta đi xuống cây như trước, chia truy vấn thành vài đoạn con trùng với các đoạn của cây phân đoạn, và gộp các đáp án trong chúng thành một đáp án duy nhất cho truy vấn.
Khi đó rõ ràng công việc giống hệt cây phân đoạn đơn giản, nhưng thay vì cộng / lấy min / lấy max các giá trị, ta dùng hàm $\text{combine}$.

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

### <a name="saving-the-entire-subarrays-in-each-vertex"></a>Lưu toàn bộ đoạn con trong mỗi nút { #saving-the-entire-subarrays-in-each-vertex }

Đây là một tiểu mục riêng đứng tách biệt với các mục khác, vì ở mỗi nút của cây phân đoạn ta không lưu thông tin về đoạn tương ứng dưới dạng nén (tổng, nhỏ nhất, lớn nhất, ...), mà lưu tất cả các phần tử của đoạn.
Vậy gốc của cây phân đoạn sẽ lưu tất cả các phần tử của mảng, nút con trái sẽ lưu nửa đầu của mảng, nút phải lưu nửa sau, vân vân.

Trong ứng dụng đơn giản nhất của kỹ thuật này, ta lưu các phần tử theo thứ tự đã sắp xếp.
Trong các phiên bản phức tạp hơn, các phần tử không được lưu trong danh sách, mà trong các cấu trúc dữ liệu tiên tiến hơn (tập hợp, ánh xạ, ...).
Nhưng tất cả các cách này có điểm chung là mỗi nút cần bộ nhớ tuyến tính (tức tỷ lệ với độ dài đoạn tương ứng).

Câu hỏi tự nhiên đầu tiên khi xét các cây phân đoạn này là về lượng bộ nhớ tiêu thụ.
Trực giác có thể trông giống $O(n^2)$ bộ nhớ, nhưng hóa ra toàn bộ cây chỉ cần $O(n \log n)$ bộ nhớ.
Vì sao vậy?
Khá đơn giản, vì mỗi phần tử của mảng nằm trong $O(\log n)$ đoạn (nhớ rằng chiều cao của cây là $O(\log n)$).

Vậy dù cây phân đoạn như vậy có vẻ xa xỉ, nó chỉ tiêu thụ nhiều bộ nhớ hơn một chút so với cây phân đoạn thông thường.

Một số ứng dụng điển hình của cấu trúc dữ liệu này được mô tả dưới đây.
Đáng chú ý sự giống nhau của các cây phân đoạn này với cấu trúc dữ liệu 2D (thực tế đây là một cấu trúc dữ liệu 2D, nhưng với khả năng khá hạn chế).

#### Tìm số nhỏ nhất lớn hơn hoặc bằng một số chỉ định. Không có truy vấn sửa đổi. { #find-the-smallest-number-greater-or-equal-to-a-specified-number-no-modification-queries }

Ta muốn trả lời các truy vấn dạng:
với ba số $(l, r, x)$ cho trước, ta phải tìm số nhỏ nhất trong đoạn $a[l \dots r)$ lớn hơn hoặc bằng $x$.

Ta dựng một cây phân đoạn.
Ở mỗi nút ta lưu một danh sách đã sắp xếp của tất cả các số xuất hiện trong đoạn tương ứng, như mô tả ở trên.
Làm sao dựng cây phân đoạn như vậy hiệu quả nhất?
Như mọi khi, ta tiếp cận bài này đệ quy: giả sử các danh sách của con trái và con phải đã được dựng, và ta muốn dựng danh sách cho nút hiện tại.
Theo góc nhìn này phép toán giờ hiển nhiên và có thể làm trong thời gian tuyến tính:
Ta chỉ cần gộp hai danh sách đã sắp xếp thành một, có thể làm bằng cách duyệt qua chúng dùng hai con trỏ.
C++ STL đã có cài đặt của thuật toán này.

Vì cấu trúc của cây phân đoạn này và sự tương tự với thuật toán merge sort, cấu trúc dữ liệu này còn thường được gọi là "Merge Sort Tree" (cây sắp xếp gộp).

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

Ta đã biết cây phân đoạn dựng theo cách này sẽ cần $O(n \log n)$ bộ nhớ.
Và nhờ cài đặt này, việc dựng nó cũng mất $O(n \log n)$ thời gian, suy cho cùng mỗi danh sách được dựng trong thời gian tuyến tính theo kích thước của nó.

Bây giờ xét cách trả lời truy vấn.
Ta sẽ đi xuống cây, như trong cây phân đoạn thường, chia đoạn $a[l \dots r)$ thành vài đoạn con (tối đa $O(\log n)$ mảnh).
Rõ ràng đáp án của toàn bộ truy vấn là giá trị nhỏ nhất trong các truy vấn con.
Vậy bây giờ ta chỉ cần hiểu cách trả lời truy vấn trên một đoạn con như vậy tương ứng với một nút của cây.

Ta đang ở một nút nào đó của cây phân đoạn và muốn tính đáp án cho truy vấn, tức tìm số nhỏ nhất lớn hơn hoặc bằng số $x$ cho trước.
Vì nút chứa danh sách các phần tử theo thứ tự đã sắp xếp, ta có thể đơn giản thực hiện tìm kiếm nhị phân trên danh sách này và trả về số đầu tiên lớn hơn hoặc bằng $x$.

Vậy đáp án cho truy vấn trong một đoạn của cây mất $O(\log n)$ thời gian, và toàn bộ truy vấn được xử lý trong $O(\log^2 n)$.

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

Hằng số $\text{INF}$ bằng một số đủ lớn, lớn hơn mọi số trong mảng.
Việc dùng nó có nghĩa là trong đoạn không có số nào lớn hơn hoặc bằng $x$.
Nó mang nghĩa "không có đáp án trong khoảng đã cho".

#### Tìm số nhỏ nhất lớn hơn hoặc bằng một số chỉ định. Có truy vấn sửa đổi. { #find-the-smallest-number-greater-or-equal-to-a-specified-number-with-modification-queries }

Bài này giống bài trước.
Cách tiếp cận vừa rồi có một nhược điểm: không thể sửa mảng giữa các lần trả lời truy vấn.
Bây giờ ta muốn làm chính điều đó: một truy vấn sửa đổi sẽ thực hiện phép gán $a[i] = y$.

Lời giải giống lời giải của bài trước, nhưng thay vì danh sách ở mỗi nút của cây phân đoạn, ta sẽ lưu một danh sách cân bằng cho phép tìm số nhanh, xóa số và chèn số mới.
Vì mảng có thể chứa số lặp lại, lựa chọn tối ưu là cấu trúc dữ liệu $\text{multiset}$.

Việc dựng cây phân đoạn như vậy được làm gần như giống bài trước, chỉ khác là bây giờ ta cần gộp các $\text{multiset}$ chứ không phải danh sách đã sắp xếp.
Điều này dẫn đến thời gian dựng $O(n \log^2 n)$ (nói chung gộp hai cây đỏ-đen có thể làm trong thời gian tuyến tính, nhưng C++ STL không đảm bảo độ phức tạp thời gian này).

Hàm $\text{query}$ cũng gần như tương đương, chỉ khác là bây giờ phải gọi hàm $\text{lower_bound}$ của $\text{multiset}$ ($\text{std::lower_bound}$ chỉ chạy trong thời gian $O(\log n)$ khi dùng với iterator truy cập ngẫu nhiên).

Cuối cùng là yêu cầu sửa đổi.
Để xử lý nó, ta phải đi xuống cây, và sửa tất cả các $\text{multiset}$ của các đoạn tương ứng chứa phần tử bị ảnh hưởng.
Ta đơn giản xóa giá trị cũ của phần tử này (nhưng chỉ một lần xuất hiện), và chèn giá trị mới.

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

Xử lý truy vấn sửa đổi này cũng mất $O(\log^2 n)$ thời gian.

#### Tìm số nhỏ nhất lớn hơn hoặc bằng một số chỉ định. Tăng tốc bằng "fractional cascading". { #find-the-smallest-number-greater-or-equal-to-a-specified-number-acceleration-with-fractional-cascading }

Ta có cùng đề bài, muốn tìm số nhỏ nhất lớn hơn hoặc bằng $x$ trong một đoạn, nhưng lần này trong thời gian $O(\log n)$.
Ta sẽ cải thiện độ phức tạp thời gian bằng kỹ thuật "fractional cascading" (xếp tầng phân số).

Fractional cascading là một kỹ thuật đơn giản cho phép cải thiện thời gian chạy của nhiều tìm kiếm nhị phân được tiến hành cùng lúc.
Cách tiếp cận trước của ta cho truy vấn tìm kiếm là chia bài toán thành vài bài toán con, mỗi bài giải bằng một tìm kiếm nhị phân.
Fractional cascading cho phép thay tất cả các tìm kiếm nhị phân đó bằng một tìm kiếm duy nhất.

Ví dụ đơn giản và rõ ràng nhất của fractional cascading là bài toán sau:
có $k$ danh sách số đã sắp xếp, và ta phải tìm trong mỗi danh sách số đầu tiên lớn hơn hoặc bằng số cho trước.

Thay vì thực hiện tìm kiếm nhị phân cho mỗi danh sách, ta có thể gộp tất cả danh sách thành một danh sách lớn đã sắp xếp.
Thêm nữa, với mỗi phần tử $y$ ta lưu một danh sách kết quả của việc tìm $y$ trong mỗi danh sách trong $k$ danh sách.
Vì vậy nếu muốn tìm số nhỏ nhất lớn hơn hoặc bằng $x$, ta chỉ cần thực hiện một tìm kiếm nhị phân duy nhất, và từ danh sách chỉ số ta có thể xác định số nhỏ nhất trong mỗi danh sách.
Tuy nhiên cách này cần $O(n \cdot k)$ bộ nhớ ($n$ là độ dài của các danh sách đã gộp), có thể khá không hiệu quả.

Fractional cascading giảm độ phức tạp bộ nhớ này xuống $O(n)$ bộ nhớ, bằng cách tạo từ $k$ danh sách đầu vào $k$ danh sách mới, trong đó mỗi danh sách chứa danh sách tương ứng và thêm cả mọi phần tử thứ hai của danh sách mới tiếp theo.
Dùng cấu trúc này chỉ cần lưu hai chỉ số, chỉ số của phần tử trong danh sách gốc, và chỉ số của phần tử trong danh sách mới tiếp theo.
Vậy cách này chỉ dùng $O(n)$ bộ nhớ, và vẫn có thể trả lời truy vấn bằng một tìm kiếm nhị phân duy nhất.

Nhưng cho ứng dụng của ta, ta không cần toàn bộ sức mạnh của fractional cascading.
Trong cây phân đoạn của ta, một nút sẽ chứa danh sách đã sắp xếp của tất cả các phần tử xuất hiện trong cây con trái hoặc cây con phải (như trong Merge Sort Tree).
Thêm vào danh sách đã sắp xếp này, ta lưu hai vị trí cho mỗi phần tử.
Với phần tử $y$, ta lưu chỉ số nhỏ nhất $i$ sao cho phần tử thứ $i$ trong danh sách đã sắp xếp của con trái lớn hơn hoặc bằng $y$.
Và ta lưu chỉ số nhỏ nhất $j$ sao cho phần tử thứ $j$ trong danh sách đã sắp xếp của con phải lớn hơn hoặc bằng $y$.
Các giá trị này có thể tính song song với bước gộp khi ta dựng cây.

Điều này tăng tốc truy vấn như thế nào?

Nhớ rằng, trong lời giải bình thường ta thực hiện tìm kiếm nhị phân ở mỗi nút.
Nhưng với thay đổi này, ta có thể tránh tất cả trừ một.

Để trả lời truy vấn, ta đơn giản thực hiện tìm kiếm nhị phân ở nút gốc.
Điều này cho ta phần tử nhỏ nhất $y \ge x$ trong toàn bộ mảng, nhưng cũng cho ta hai vị trí.
Chỉ số của phần tử nhỏ nhất lớn hơn hoặc bằng $x$ trong cây con trái, và chỉ số của phần tử nhỏ nhất $y$ trong cây con phải. Chú ý rằng $\ge y$ giống $\ge x$, vì mảng của ta không chứa phần tử nào giữa $x$ và $y$.
Trong lời giải Merge Sort Tree bình thường, ta sẽ tính các chỉ số này bằng tìm kiếm nhị phân, nhưng nhờ các giá trị đã tính trước, ta chỉ cần tra chúng trong $O(1)$.
Và ta có thể lặp lại điều đó cho đến khi thăm hết các nút bao phủ khoảng truy vấn của ta.

Tóm lại, như thường lệ ta chạm $O(\log n)$ nút trong một truy vấn. Ở nút gốc ta thực hiện tìm kiếm nhị phân, và ở tất cả các nút khác ta chỉ làm công việc hằng số.
Điều này có nghĩa độ phức tạp để trả lời một truy vấn là $O(\log n)$.

Nhưng chú ý, cách này dùng nhiều bộ nhớ gấp ba lần Merge Sort Tree bình thường, thứ vốn đã dùng nhiều bộ nhớ ($O(n \log n)$).

Áp dụng kỹ thuật này cho bài toán không cần truy vấn sửa đổi là trực tiếp.
Hai vị trí chỉ là số nguyên và có thể dễ dàng tính bằng cách đếm khi gộp hai dãy đã sắp xếp.

Vẫn có thể cho phép cả truy vấn sửa đổi, nhưng điều đó làm toàn bộ mã phức tạp hơn.
Thay vì số nguyên, ta cần lưu mảng đã sắp xếp dưới dạng `multiset`, và thay vì chỉ số ta cần lưu iterator.
Và ta cần làm việc rất cẩn thận để tăng hoặc giảm đúng các iterator trong truy vấn sửa đổi.

#### Các biến thể khả dĩ khác { #other-possible-variations }

Kỹ thuật này ngụ ý một lớp ứng dụng khả dĩ hoàn toàn mới.
Thay vì lưu một $\text{vector}$ hoặc $\text{multiset}$ ở mỗi nút, có thể dùng các cấu trúc dữ liệu khác:
các cây phân đoạn khác (đã bàn phần nào trong [Tổng quát hóa lên các chiều cao hơn](segment_tree.md#generalization-to-higher-dimensions)), cây Fenwick, cây Cartesian, v.v.

### Cập nhật trên đoạn (lan truyền lười) { #range-updates-lazy-propagation }

Tất cả các bài toán trong các mục trên bàn về truy vấn sửa đổi chỉ ảnh hưởng một phần tử của mảng mỗi lần.
Tuy nhiên cây phân đoạn cho phép áp dụng truy vấn sửa đổi lên toàn bộ một đoạn các phần tử liên tiếp, và thực hiện truy vấn trong cùng thời gian $O(\log n)$.

#### Cộng trên đoạn { #addition-on-segments }

Ta bắt đầu bằng các bài toán dạng đơn giản nhất: truy vấn sửa đổi phải cộng một số $x$ vào tất cả các số trong đoạn $a[l \dots r)$.
Truy vấn thứ hai, mà ta phải trả lời, chỉ hỏi giá trị của $a[i]$.

Để làm truy vấn cộng hiệu quả, ta lưu ở mỗi nút của cây phân đoạn số lượng cần cộng vào tất cả các số trong đoạn tương ứng.
Ví dụ, nếu truy vấn "cộng 3 vào toàn bộ mảng $a[0 \dots n-1]$" đến, ta đặt số 3 ở gốc cây.
Nói chung ta phải đặt số này lên nhiều đoạn, các đoạn tạo thành phân hoạch của đoạn truy vấn.
Vậy ta không phải thay đổi tất cả $O(n)$ giá trị, mà chỉ $O(\log n)$ giá trị.

Nếu bây giờ có truy vấn hỏi giá trị hiện tại của một phần tử mảng cụ thể, đủ để đi xuống cây và cộng tất cả các giá trị tìm thấy trên đường đi.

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

#### Gán trên đoạn { #assignment-on-segments }

Giả sử bây giờ truy vấn sửa đổi yêu cầu gán mỗi phần tử của một đoạn $a[l \dots r)$ nào đó bằng giá trị $p$.
Làm truy vấn thứ hai, ta lại xét việc đọc giá trị của mảng $a[i]$.

Để thực hiện truy vấn sửa đổi này trên cả đoạn, ta phải lưu ở mỗi nút của cây phân đoạn liệu đoạn tương ứng có được bao phủ hoàn toàn bởi cùng một giá trị hay không.
Điều này cho phép ta thực hiện cập nhật "lười":
thay vì thay đổi tất cả các đoạn trong cây bao phủ đoạn truy vấn, ta chỉ thay đổi một số, và để các đoạn khác không đổi.
Một nút được đánh dấu sẽ có nghĩa là mọi phần tử của đoạn tương ứng được gán giá trị đó, và thực tế cả cây con cũng chỉ chứa giá trị này.
Theo một nghĩa nào đó, ta lười và trì hoãn việc ghi giá trị mới vào tất cả các nút đó.
Ta có thể làm việc nhàm chán này sau, nếu cần.

Vậy sau khi truy vấn sửa đổi được thực hiện, một số phần của cây trở nên không liên quan — một số sửa đổi vẫn chưa được thực hiện trong nó.

Ví dụ nếu truy vấn sửa đổi "gán một số cho toàn bộ mảng $a[0 \dots n-1]$" được thực hiện, trong cây phân đoạn chỉ có một thay đổi — số được đặt ở gốc cây và nút này được đánh dấu.
Các đoạn còn lại vẫn không đổi, dù thực tế số đó nên được đặt trong toàn bộ cây.

Giả sử bây giờ truy vấn sửa đổi thứ hai nói rằng nửa đầu của mảng $a[0 \dots n/2]$ nên được gán một số khác.
Để xử lý truy vấn này, ta phải gán mỗi phần tử trong toàn bộ con trái của nút gốc bằng số đó.
Nhưng trước khi làm điều đó, ta phải xử lý nút gốc trước.
Điểm tinh tế ở đây là nửa phải của mảng vẫn nên được gán giá trị của truy vấn đầu tiên, và hiện tại không có thông tin nào cho nửa phải được lưu.

Cách giải quyết là đẩy thông tin của gốc xuống các con, tức nếu gốc của cây được gán một số nào đó, thì ta gán con trái và con phải bằng số này và xóa dấu của gốc.
Sau đó, ta có thể gán con trái bằng giá trị mới, mà không mất thông tin cần thiết nào.

Tóm lại ta được:
với mọi truy vấn (truy vấn sửa đổi hoặc đọc), trong khi đi xuống cây ta luôn phải đẩy thông tin từ nút hiện tại xuống cả hai con của nó.
Ta có thể hiểu điều này theo nghĩa là khi đi xuống cây ta áp dụng các sửa đổi bị trì hoãn, nhưng đúng bằng lượng cần thiết (để không làm giảm độ phức tạp $O(\log n)$).

Để cài đặt, ta cần làm hàm $\text{push}$, hàm nhận nút hiện tại, và nó sẽ đẩy thông tin của nút đó xuống cả hai con.
Ta sẽ gọi hàm này ở đầu các hàm truy vấn (nhưng không gọi nó từ các lá, vì không cần đẩy thông tin từ chúng đi xa hơn).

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

Chú ý: hàm $\text{get}$ cũng có thể cài đặt theo cách khác:
không thực hiện cập nhật trì hoãn, mà trả về ngay giá trị $t[v]$ nếu $marked[v]$ là true.

#### Cộng trên đoạn, truy vấn giá trị lớn nhất { #adding-on-segments-querying-for-maximum }

Bây giờ truy vấn sửa đổi là cộng một số vào tất cả các phần tử trong một khoảng, và truy vấn đọc là tìm giá trị lớn nhất trong một khoảng.

Vậy với mỗi nút của cây phân đoạn, ta phải lưu giá trị lớn nhất của đoạn con tương ứng.
Phần thú vị là cách tính lại các giá trị này trong yêu cầu sửa đổi.

Cho mục đích này, ta lưu một giá trị bổ sung cho mỗi nút.
Trong giá trị này, ta lưu các số hạng cộng chưa được truyền xuống các nút con.
Trước khi đi đến nút con, ta gọi $\text{push}$ và truyền giá trị xuống cả hai con.
Ta phải làm điều này trong cả hàm $\text{update}$ và hàm $\text{query}$.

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

### <a name="generalization-to-higher-dimensions"></a>Tổng quát hóa lên các chiều cao hơn { #generalization-to-higher-dimensions }

Cây phân đoạn có thể tổng quát hóa khá tự nhiên lên các chiều cao hơn.
Nếu trong trường hợp một chiều ta chia các chỉ số của mảng thành các đoạn, thì trong trường hợp hai chiều ta làm một cây phân đoạn thường theo chỉ số thứ nhất, và với mỗi đoạn ta dựng một cây phân đoạn thường theo chỉ số thứ hai.

#### Cây phân đoạn 2D đơn giản { #simple-2d-segment-tree }

Cho một ma trận $a[0 \dots n-1, 0 \dots m-1]$, và ta phải tìm tổng (hoặc min/max) trên một ma trận con $a[x_1 \dots x_2, y_1 \dots y_2]$, cũng như thực hiện sửa đổi các phần tử riêng lẻ của ma trận (tức các truy vấn dạng $a[x][y] = p$).

Vậy ta dựng một cây phân đoạn 2D: trước cây phân đoạn theo tọa độ thứ nhất ($x$), rồi tọa độ thứ hai ($y$).

Để quá trình dựng dễ hiểu hơn, bạn có thể tạm quên rằng ma trận là hai chiều, và chỉ giữ tọa độ thứ nhất.
Ta sẽ dựng một cây phân đoạn một chiều thường chỉ dùng tọa độ thứ nhất.
Nhưng thay vì lưu một số trong đoạn, ta lưu cả một cây phân đoạn:
tức tại thời điểm này ta nhớ rằng ta cũng có tọa độ thứ hai; nhưng vì tại thời điểm này tọa độ thứ nhất đã cố định thành một khoảng $[l \dots r)$, ta thực tế làm việc với một dải $a[l \dots r, 0 \dots m-1]$ và dựng cây phân đoạn cho nó.

Dưới đây là cài đặt dựng cây phân đoạn 2D.
Nó thực chất gồm hai khối riêng:
phần dựng cây phân đoạn theo tọa độ $x$ ($\text{build}_x$), và theo tọa độ $y$ ($\text{build}_y$).
Với các nút lá trong $\text{build}_y$, ta phải tách hai trường hợp:
khi đoạn hiện tại của tọa độ thứ nhất $[tlx \dots trx]$ có độ dài 1, và khi nó có độ dài lớn hơn một. Trong trường hợp thứ nhất, ta chỉ lấy giá trị tương ứng từ ma trận, và trong trường hợp thứ hai ta có thể gộp giá trị của hai cây phân đoạn từ con trái và con phải theo tọa độ $x$.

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

Cây phân đoạn như vậy vẫn dùng lượng bộ nhớ tuyến tính, nhưng với hằng số lớn hơn: $16 n m$.
Rõ ràng thủ tục $\text{build}_x$ mô tả cũng chạy trong thời gian tuyến tính.

Bây giờ ta chuyển sang xử lý truy vấn. Ta sẽ trả lời truy vấn hai chiều dùng cùng nguyên lý:
trước tiên chia truy vấn theo tọa độ thứ nhất, rồi với mỗi nút đạt được, ta gọi cây phân đoạn tương ứng của tọa độ thứ hai.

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

Hàm này chạy trong thời gian $O(\log n \log m)$, vì trước tiên nó đi xuống cây theo tọa độ thứ nhất, và với mỗi nút đã duyệt trong cây, nó thực hiện truy vấn trong cây phân đoạn tương ứng theo tọa độ thứ hai.

Cuối cùng ta xét truy vấn sửa đổi.
Ta muốn biết cách sửa cây phân đoạn tương ứng với thay đổi giá trị của phần tử $a[x][y] = p$.
Rõ ràng, các thay đổi sẽ chỉ xảy ra ở những nút của cây phân đoạn thứ nhất bao phủ tọa độ $x$ (và có $O(\log n)$ nút như vậy), và với các cây phân đoạn tương ứng, các thay đổi sẽ chỉ xảy ra ở những nút bao phủ tọa độ $y$ (và có $O(\log m)$ nút như vậy).
Vì vậy cài đặt sẽ không khác nhiều so với trường hợp một chiều, chỉ khác là bây giờ ta đi xuống tọa độ thứ nhất trước, rồi tọa độ thứ hai.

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

#### Nén cây phân đoạn 2D { #compression-of-2d-segment-tree }

Giả sử bài toán như sau: có $n$ điểm trên mặt phẳng cho bởi tọa độ $(x_i, y_i)$ và các truy vấn dạng "đếm số điểm nằm trong hình chữ nhật $((x_1, y_1), (x_2, y_2))$".
Rõ ràng trong trường hợp bài toán như vậy, việc dựng cây phân đoạn hai chiều với $O(n^2)$ phần tử trở nên lãng phí vô lý.
Phần lớn bộ nhớ này sẽ bị bỏ phí, vì mỗi điểm đơn lẻ chỉ có thể nằm trong $O(\log n)$ đoạn của cây theo tọa độ thứ nhất, và vì vậy kích thước "hữu ích" tổng của tất cả các đoạn cây theo tọa độ thứ hai là $O(n \log n)$.

Vậy ta tiến hành như sau:
ở mỗi nút của cây phân đoạn theo tọa độ thứ nhất, ta lưu một cây phân đoạn chỉ được dựng từ những tọa độ thứ hai xuất hiện trong đoạn hiện tại của tọa độ thứ nhất.
Nói cách khác, khi dựng cây phân đoạn bên trong một nút có chỉ số $vx$ và các biên $tlx$ và $trx$, ta chỉ xét những điểm rơi vào khoảng $x \in [tlx, trx]$, và dựng cây phân đoạn chỉ bằng chúng.

Vậy ta sẽ đạt được rằng mỗi cây phân đoạn theo tọa độ thứ hai sẽ chiếm đúng lượng bộ nhớ cần thiết.
Kết quả là tổng lượng bộ nhớ sẽ giảm xuống $O(n \log n)$.
Ta vẫn có thể trả lời truy vấn trong thời gian $O(\log^2 n)$, ta chỉ phải thực hiện tìm kiếm nhị phân trên tọa độ thứ hai, nhưng điều này sẽ không làm xấu đi độ phức tạp.

Nhưng truy vấn sửa đổi sẽ không thể với cấu trúc này:
thực tế nếu một điểm mới xuất hiện, ta phải thêm một phần tử mới vào giữa một cây phân đoạn nào đó theo tọa độ thứ hai, điều không thể làm hiệu quả.

Tóm lại, ta lưu ý rằng cây phân đoạn hai chiều được thu nhỏ theo cách mô tả trở nên thực tế tương đương với biến thể của cây phân đoạn một chiều (xem [Lưu toàn bộ đoạn con trong mỗi nút](segment_tree.md#saving-the-entire-subarrays-in-each-vertex)).
Đặc biệt, cây phân đoạn hai chiều chỉ là một trường hợp đặc biệt của việc lưu một đoạn con trong mỗi nút của cây.
Suy ra, nếu bạn phải từ bỏ cây phân đoạn hai chiều do không thể thực hiện truy vấn, đáng để thử thay cây phân đoạn lồng nhau bằng một cấu trúc dữ liệu mạnh hơn, ví dụ cây Cartesian.

### Lưu lịch sử các giá trị của nó (cây phân đoạn bền) { #preserving-the-history-of-its-values-persistent-segment-tree }

Cấu trúc dữ liệu bền (persistent) là cấu trúc dữ liệu ghi nhớ trạng thái trước đó của nó cho mỗi sửa đổi.
Điều này cho phép truy cập bất kỳ phiên bản nào của cấu trúc dữ liệu mà ta quan tâm và thực hiện truy vấn trên nó.

Cây phân đoạn là một cấu trúc dữ liệu có thể biến thành cấu trúc dữ liệu bền một cách hiệu quả (cả về thời gian và bộ nhớ tiêu thụ).
Ta muốn tránh sao chép toàn bộ cây trước mỗi sửa đổi, và không muốn mất hành vi thời gian $O(\log n)$ khi trả lời truy vấn trên khoảng.

Thực tế, bất kỳ yêu cầu thay đổi nào trong cây phân đoạn đều dẫn đến thay đổi dữ liệu của chỉ $O(\log n)$ nút dọc theo đường đi bắt đầu từ gốc.
Vậy nếu ta lưu cây phân đoạn bằng con trỏ (tức một nút lưu con trỏ tới nút con trái và phải), thì khi thực hiện truy vấn sửa đổi, ta chỉ cần tạo các nút mới thay vì thay đổi các nút có sẵn.
Các nút không bị ảnh hưởng bởi truy vấn sửa đổi vẫn có thể được dùng bằng cách trỏ con trỏ tới các nút cũ.
Vậy với một truy vấn sửa đổi, $O(\log n)$ nút mới sẽ được tạo, bao gồm một nút gốc mới của cây phân đoạn, và toàn bộ phiên bản trước của cây bắt đầu tại nút gốc cũ sẽ vẫn không đổi.

Hãy đưa cài đặt ví dụ cho cây phân đoạn đơn giản nhất: chỉ có truy vấn hỏi tổng, và truy vấn sửa đổi các phần tử đơn.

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

Với mỗi sửa đổi của cây phân đoạn, ta sẽ nhận một nút gốc mới.
Để nhảy nhanh giữa hai phiên bản khác nhau của cây phân đoạn, ta cần lưu các gốc này trong một mảng.
Để dùng một phiên bản cụ thể của cây phân đoạn, ta đơn giản gọi truy vấn dùng nút gốc tương ứng.

Với cách tiếp cận mô tả ở trên, hầu như bất kỳ cây phân đoạn nào cũng có thể biến thành cấu trúc dữ liệu bền.

#### Tìm số nhỏ thứ $k$ trong một khoảng { #finding-the-k-th-smallest-number-in-a-range data-toc-label="Tìm số nhỏ thứ k trong một khoảng" }

Lần này ta phải trả lời các truy vấn dạng "Phần tử nhỏ thứ $k$ trong khoảng $a[l \dots r)$ là gì.
Truy vấn này có thể trả lời bằng tìm kiếm nhị phân và Merge Sort Tree, nhưng độ phức tạp thời gian cho một truy vấn đơn sẽ là $O(\log^3 n)$.
Ta sẽ hoàn thành cùng bài toán đó bằng cây phân đoạn bền trong $O(\log n)$.

Trước tiên ta sẽ bàn lời giải cho một bài đơn giản hơn:
Ta chỉ xét các mảng mà các phần tử bị chặn bởi $0 \le a[i] \lt n$.
Và ta chỉ muốn tìm phần tử nhỏ thứ $k$ trong một tiền tố nào đó của mảng $a$.
Sẽ rất dễ mở rộng các ý tưởng đã phát triển sau này cho các mảng không bị giới hạn và truy vấn khoảng không bị giới hạn.
Lưu ý rằng ta sẽ dùng đánh chỉ số từ 1 cho $a$.

Ta sẽ dùng một cây phân đoạn đếm tất cả các số xuất hiện, tức trong cây phân đoạn ta sẽ lưu histogram của mảng.
Vậy các nút lá sẽ lưu số lần các giá trị $0$, $1$, $\dots$, $n-1$ xuất hiện trong mảng, và các nút khác lưu số lượng số trong một khoảng nào đó có trong mảng.
Nói cách khác, ta tạo một cây phân đoạn thường với truy vấn tổng trên histogram của mảng.
Nhưng thay vì tạo tất cả $n$ cây phân đoạn cho mọi tiền tố khả dĩ, ta sẽ tạo một cây bền, chứa cùng thông tin.
Ta sẽ bắt đầu với một cây phân đoạn rỗng (mọi số đếm bằng $0$) được trỏ bởi $root_0$, và thêm các phần tử $a[1]$, $a[2]$, $\dots$, $a[n]$ lần lượt.
Với mỗi sửa đổi ta sẽ nhận một nút gốc mới, gọi $root_i$ là gốc của cây phân đoạn sau khi chèn $i$ phần tử đầu của mảng $a$.
Cây phân đoạn bắt đầu tại $root_i$ sẽ chứa histogram của tiền tố $a[1 \dots i]$.
Dùng cây phân đoạn này, ta có thể tìm trong thời gian $O(\log n)$ vị trí của phần tử thứ $k$ bằng kỹ thuật đã bàn trong [Đếm số số 0, tìm số 0 thứ $k$](segment_tree.md#counting-zero-search-kth).

Bây giờ đến phiên bản không bị giới hạn của bài toán.

Trước tiên là giới hạn trên các truy vấn:
Thay vì chỉ thực hiện các truy vấn này trên một tiền tố của $a$, ta muốn dùng các đoạn tùy ý $a[l \dots r)$.
Ở đây ta cần một cây phân đoạn biểu diễn histogram của các phần tử trong khoảng $a[l \dots r)$.
Dễ thấy rằng cây phân đoạn như vậy chỉ là hiệu giữa cây phân đoạn bắt đầu tại $root_{r}$ và cây phân đoạn bắt đầu tại $root_{l-1}$, tức mỗi nút trong cây phân đoạn $[l \dots r)$ có thể tính bằng nút của cây $root_{r}$ trừ nút của cây $root_{l-1}$.

Trong cài đặt hàm $\text{find_kth}$, điều này có thể xử lý bằng cách truyền hai con trỏ nút và tính số đếm/tổng của đoạn hiện tại là hiệu của hai số đếm/tổng của các nút.

Dưới đây là các hàm $\text{build}$, $\text{update}$ và $\text{find_kth}$ đã sửa đổi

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

Như đã viết ở trên, ta cần lưu gốc của cây phân đoạn ban đầu, và cả tất cả các gốc sau mỗi cập nhật.
Dưới đây là mã dựng cây phân đoạn bền trên vector `a` với các phần tử trong khoảng `[0, MAX_VALUE]`.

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

Bây giờ đến các giới hạn trên các phần tử của mảng:
Ta thực tế có thể biến đổi bất kỳ mảng nào thành mảng như vậy bằng nén chỉ số.
Phần tử nhỏ nhất trong mảng sẽ được gán giá trị 0, phần tử nhỏ thứ hai được gán giá trị 1, vân vân.
Dễ tạo các bảng tra cứu (ví dụ dùng $\text{map}$), chuyển một giá trị sang chỉ số của nó và ngược lại trong thời gian $O(\log n)$.

### Cây phân đoạn động { #dynamic-segment-tree }

(Được gọi như vậy vì hình dạng của nó động và các nút thường được cấp phát động.
Còn được gọi là _cây phân đoạn ngầm_ hoặc _cây phân đoạn thưa_.)

Trước đó, ta đã xét các trường hợp khi ta có khả năng dựng cây phân đoạn ban đầu. Nhưng phải làm gì nếu kích thước ban đầu được lấp đầy bởi một phần tử mặc định nào đó, nhưng kích thước của nó không cho phép dựng đầy đủ nó trước?

Ta có thể giải bài này bằng cách tạo cây phân đoạn một cách lười (tăng dần). Ban đầu, ta sẽ chỉ tạo gốc, và tạo các nút khác chỉ khi cần.
Trong trường hợp này, ta sẽ dùng cài đặt bằng con trỏ (trước khi đi đến các nút con, kiểm tra chúng đã được tạo chưa, và nếu chưa thì tạo chúng).
Mỗi truy vấn vẫn chỉ có độ phức tạp $O(\log n)$, đủ nhỏ cho hầu hết các trường hợp dùng (ví dụ $\log_2 10^9 \approx 30$).

Trong cài đặt này ta có hai truy vấn, thêm một giá trị vào một vị trí (ban đầu mọi giá trị là $0$), và tính tổng của tất cả các giá trị trong một khoảng.
`Vertex(0, n)` sẽ là nút gốc của cây ngầm.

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

Rõ ràng ý tưởng này có thể mở rộng theo nhiều cách khác nhau. Ví dụ thêm hỗ trợ cập nhật trên khoảng qua lan truyền lười.

## Bài tập luyện tập { #practice-problems }

* [SPOJ - KQUERY](http://www.spoj.com/problems/KQUERY/) [Persistent segment tree / Merge sort tree]
* [Codeforces - The Brega Game](https://codeforces.com/gym/106667/problem/J)
* [Codeforces - Xenia and Bit Operations](https://codeforces.com/problemset/problem/339/D)
* [UVA 11402 - Ahoy, Pirates!](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2397)
* [SPOJ - GSS3](http://www.spoj.com/problems/GSS3/)
* [Codeforces - Sereja And Brackets](https://codeforces.com/contest/380/problem/C)
* [Codeforces - Distinct Characters Queries](https://codeforces.com/problemset/problem/1234/D)
* [Codeforces - Knight Tournament](https://codeforces.com/contest/356/problem/A) [For beginners]
* [Codeforces - Ant colony](https://codeforces.com/contest/474/problem/F)
* [Codeforces - Drazil and Park](https://codeforces.com/contest/515/problem/E)
* [Codeforces - Circular RMQ](https://codeforces.com/problemset/problem/52/C)
* [Codeforces - Lucky Array](https://codeforces.com/contest/121/problem/E)
* [Codeforces - The Child and Sequence](https://codeforces.com/contest/438/problem/D)
* [Codeforces - DZY Loves Fibonacci Numbers](https://codeforces.com/contest/446/problem/C) [Lazy propagation]
* [Codeforces - Alphabet Permutations](https://codeforces.com/problemset/problem/610/E)
* [Codeforces - Eyes Closed](https://codeforces.com/problemset/problem/895/E)
* [Codeforces - Kefa and Watch](https://codeforces.com/problemset/problem/580/E)
* [Codeforces - A Simple Task](https://codeforces.com/problemset/problem/558/E)
* [Codeforces - SUM and REPLACE](https://codeforces.com/problemset/problem/920/F)
* [Codeforces - XOR on Segment](https://codeforces.com/problemset/problem/242/E) [Lazy propagation]
* [Codeforces - Please, another Queries on Array?](https://codeforces.com/problemset/problem/1114/F) [Lazy propagation]
* [COCI - Deda](https://oj.uz/problem/view/COCI17_deda) [Last element smaller or equal to x / Binary search]
* [Codeforces - The Untended Antiquity](https://codeforces.com/problemset/problem/869/E) [2D]
* [CSES - Hotel Queries](https://cses.fi/problemset/task/1143)
* [CSES - Polynomial Queries](https://cses.fi/problemset/task/1736)
* [CSES - Range Updates and Sums](https://cses.fi/problemset/task/1735)
