---
tags:
  - Translated
e_maxx_link: segment_tree
---

# Cây phân đoạn { #segment-tree }

Cây phân đoạn (Segment Tree) là một cấu trúc dữ liệu lưu trữ thông tin về các khoảng của mảng dưới dạng một cây. Điều này cho phép trả lời các truy vấn trên khoảng của mảng một cách hiệu quả, đồng thời vẫn đủ linh hoạt để cho phép sửa đổi mảng nhanh chóng.
Nó bao gồm việc tìm tổng các phần tử liên tiếp của mảng $a[l \dots r)$, hoặc tìm phần tử nhỏ nhất trong một khoảng như vậy trong thời gian $O(\log n)$.
Giữa các lần trả lời truy vấn như vậy, Cây phân đoạn cho phép sửa đổi mảng bằng cách thay thế một phần tử, hoặc thậm chí thay đổi các phần tử của cả một đoạn con (ví dụ gán tất cả các phần tử $a[l \dots r)$ bằng một giá trị nào đó, hoặc cộng một giá trị vào tất cả các phần tử trong đoạn con).

Nhìn chung, Cây phân đoạn là một cấu trúc dữ liệu rất linh hoạt, và một số lượng lớn bài toán có thể được giải bằng nó.
Ngoài ra, cũng có thể áp dụng các phép toán phức tạp hơn và trả lời các truy vấn phức tạp hơn (xem [Các phiên bản nâng cao của Cây phân đoạn](segment_tree.md#advanced-versions-of-segment-trees)).
Đặc biệt, Cây phân đoạn có thể dễ dàng tổng quát hóa lên các chiều lớn hơn.
Ví dụ, với Cây phân đoạn hai chiều, bạn có thể trả lời các truy vấn tổng hoặc tối thiểu trên một hình chữ nhật con nào đó của một ma trận cho trước chỉ trong thời gian $O(\log^2 n)$.

Một tính chất quan trọng của Cây phân đoạn là chúng chỉ yêu cầu lượng bộ nhớ tuyến tính.
Cây phân đoạn chuẩn cần $4n$ đỉnh để làm việc với một mảng có kích thước $n$.

## Dạng đơn giản nhất của Cây phân đoạn { #simplest-form-of-a-segment-tree }

Để bắt đầu dễ dàng, ta xét dạng đơn giản nhất của Cây phân đoạn.
Ta muốn trả lời các truy vấn tổng một cách hiệu quả.
Định nghĩa hình thức của bài toán là:
Cho một mảng $a[0 \dots n-1]$, Cây phân đoạn phải có khả năng tìm tổng các phần tử giữa các chỉ số $l$ và $r$ (tức là tính tổng $\sum_{i=l}^r a[i]$), và cũng phải xử lý việc thay đổi giá trị các phần tử trong mảng (tức là thực hiện các phép gán có dạng $a[i] = x$).
Cây phân đoạn phải có khả năng xử lý **cả hai** loại truy vấn trong thời gian $O(\log n)$.

Đây là một cải tiến so với các cách tiếp cận đơn giản hơn.
Cài đặt mảng ngây thơ - chỉ dùng một mảng đơn giản - có thể cập nhật phần tử trong $O(1)$, nhưng cần $O(n)$ để tính mỗi truy vấn tổng.
Và các tổng tiền tố tính sẵn có thể tính truy vấn tổng trong $O(1)$, nhưng việc cập nhật một phần tử mảng yêu cầu $O(n)$ thay đổi đối với các tổng tiền tố.

### Cấu trúc của Cây phân đoạn { #structure-of-the-segment-tree }

Ta có thể áp dụng cách tiếp cận chia để trị khi nói đến các đoạn của mảng.
Ta tính và lưu trữ tổng các phần tử của toàn bộ mảng, tức là tổng của đoạn $a[0 \dots n-1]$.
Sau đó ta chia mảng thành hai nửa $a[0 \dots (n-1)/2]$ và $a[(n+1)/2 \dots n-1]$ và tính tổng của mỗi nửa rồi lưu trữ chúng.
Mỗi nửa trong hai nửa này lại được chia đôi, và cứ tiếp tục như vậy cho đến khi tất cả các đoạn đạt kích thước $1$.

Ta có thể xem các đoạn này tạo thành một cây nhị phân:
gốc của cây này là đoạn $a[0 \dots n-1]$, và mỗi đỉnh (trừ các đỉnh lá) có đúng hai đỉnh con.
Đây là lý do cấu trúc dữ liệu được gọi là "Cây phân đoạn" (Segment Tree), mặc dù trong hầu hết các cài đặt cây không được xây dựng một cách tường minh (xem [Cài đặt](segment_tree.md#implementation)).

Dưới đây là hình minh họa của một Cây phân đoạn như vậy trên mảng $a = [1, 3, -2, 8, -7]$:

!["Cây phân đoạn tổng"](sum-segment-tree.png)

Từ mô tả ngắn gọn này về cấu trúc dữ liệu, ta đã có thể kết luận rằng Cây phân đoạn chỉ cần số lượng đỉnh tuyến tính.
Tầng đầu tiên của cây chứa một nút duy nhất (gốc), tầng thứ hai sẽ chứa hai đỉnh, tầng thứ ba sẽ chứa bốn đỉnh, cho đến khi số đỉnh đạt $n$.
Do đó số đỉnh trong trường hợp xấu nhất có thể được ước lượng bởi tổng $1 + 2 + 4 + \dots + 2^{\lceil\log_2 n\rceil} \lt 2^{\lceil\log_2 n\rceil + 1} \lt 4n$.

Đáng chú ý là bất cứ khi nào $n$ không phải là lũy thừa của hai, không phải tất cả các tầng của Cây phân đoạn đều được lấp đầy.
Ta có thể thấy hành vi đó trong hình.
Hiện tại ta có thể quên đi sự thật này, nhưng nó sẽ trở nên quan trọng sau này trong phần cài đặt.

Chiều cao của Cây phân đoạn là $O(\log n)$, vì khi đi xuống từ gốc đến các lá, kích thước của các đoạn giảm xấp xỉ một nửa.

### Xây dựng { #construction }

Trước khi xây dựng cây phân đoạn, ta cần quyết định:

1. *giá trị* được lưu tại mỗi nút của cây phân đoạn.
   Ví dụ, trong cây phân đoạn tổng, một nút sẽ lưu tổng các phần tử trong khoảng của nó $[l, r]$.
2. phép *hợp nhất* (merge) hợp nhất hai nút anh em trong cây phân đoạn.
   Ví dụ, trong cây phân đoạn tổng, hai nút tương ứng với các khoảng $a[l_1 \dots r_1]$ và $a[l_2 \dots r_2]$ sẽ được hợp nhất thành một nút tương ứng với khoảng $a[l_1 \dots r_2]$ bằng cách cộng các giá trị của hai nút.

Lưu ý rằng một đỉnh là "đỉnh lá" nếu đoạn tương ứng của nó chỉ bao phủ một giá trị trong mảng ban đầu. Nó nằm ở tầng thấp nhất của cây phân đoạn. Giá trị của nó sẽ bằng phần tử (tương ứng) $a[i]$.

Bây giờ, để xây dựng cây phân đoạn, ta bắt đầu từ tầng dưới cùng (các đỉnh lá) và gán cho chúng các giá trị tương ứng. Dựa trên các giá trị này, ta có thể tính giá trị của tầng trước, sử dụng hàm `merge`.
Và dựa trên các giá trị đó, ta có thể tính giá trị của tầng trước nữa, và lặp lại thủ tục cho đến khi ta đạt đến đỉnh gốc.

Ta có thể mô tả phép toán này một cách đệ quy theo hướng ngược lại, tức là từ đỉnh gốc đến các đỉnh lá. Thủ tục xây dựng, nếu được gọi trên một đỉnh không phải lá, sẽ làm như sau:

1. xây dựng đệ quy các giá trị của hai đỉnh con
2. hợp nhất các giá trị đã tính của hai đỉnh con này.

Ta bắt đầu xây dựng tại đỉnh gốc, và do đó ta có thể tính toàn bộ cây phân đoạn.

Độ phức tạp thời gian của phép xây dựng này là $O(n)$, giả sử phép hợp nhất có thời gian hằng (phép hợp nhất được gọi $n-1$ lần, bằng với số nút trong của cây phân đoạn).

### Truy vấn tổng { #sum-queries }

Hiện tại ta sẽ trả lời các truy vấn tổng. Đầu vào là hai số nguyên $l$ và $r$, và ta phải tính tổng của đoạn $a[l \dots r)$ trong thời gian $O(\log n)$.

Để làm điều này, ta sẽ duyệt Cây phân đoạn và sử dụng các tổng đã tính sẵn của các đoạn.
Giả sử hiện tại ta đang ở đỉnh bao phủ đoạn $a[tl \dots tr)$.
Có ba trường hợp có thể xảy ra:
1. $[tl \dots tr)$ được bao trọn trong $[l \dots r)$: Trong trường hợp này, ta biết rằng tổng của đoạn này chắc chắn sẽ là một phần của đáp án cuối cùng, nên ta trả về tổng này.
2. $[tl \dots tr)$ bao phủ một phần $[l \dots r)$: Trong trường hợp này, ta không thể đưa tổng của đỉnh này vào và ta phải khám phá cả con trái và con phải. Đầu tiên ta đi đến đỉnh con trái ($[tl \dots tm)$), tính đáp án một phần cho đỉnh này (tức là tổng các giá trị của giao giữa đoạn truy vấn và đoạn của đỉnh con trái), sau đó đi đến đỉnh con phải ($[tm \dots tr)$), tính đáp án một phần sử dụng đỉnh đó, rồi kết hợp các đáp án bằng cách cộng chúng lại.
3. Không có giao nhau giữa $[tl \dots tr)$ và $[l \dots r)$: Đoạn này không đóng góp vào tổng, nên ta trả về số 0.

Vì vậy, việc xử lý một truy vấn tổng là một hàm gọi đệ quy chính nó với các đỉnh con trái và phải cho đến khi nó tìm thấy sự bao trọn hoặc không giao nhau giữa các khoảng.

Nói cách khác, việc tính truy vấn là một phép duyệt cây, lan ra tất cả các nhánh cần thiết của cây, và sử dụng các giá trị tổng đã tính sẵn của các đoạn trong cây.

Rõ ràng ta sẽ bắt đầu phép duyệt từ đỉnh gốc của Cây phân đoạn.

Thủ tục được minh họa trong hình sau.
Lần này vẫn dùng mảng $a = [1, 3, -2, 8, -7]$, và ở đây ta muốn tính tổng $\sum_{i=2}^4 a[i]$.
Các đỉnh được tô màu sẽ được thăm, và ta sẽ sử dụng các giá trị đã tính sẵn của các đỉnh màu xanh lá.
Điều này cho ta kết quả $-2 + 1 = -1$.

!["Truy vấn Cây phân đoạn tổng"](sum-segment-tree-query.png)

Tại sao độ phức tạp của thuật toán này là $O(\log n)$?
Để chứng minh độ phức tạp này, ta xem xét từng tầng của cây.
Hóa ra, ở mỗi tầng ta chỉ thăm không quá bốn đỉnh.
Và vì chiều cao của cây là $O(\log n)$, ta thu được thời gian chạy mong muốn.

Ta có thể chứng minh mệnh đề này (tối đa bốn đỉnh ở mỗi tầng) là đúng bằng quy nạp.
Ở tầng đầu tiên, ta chỉ thăm một đỉnh, đỉnh gốc, nên ở đây ta thăm ít hơn bốn đỉnh.
Bây giờ hãy xem xét một tầng bất kỳ.
Theo giả thiết quy nạp, ta thăm tối đa bốn đỉnh.
Nếu ta chỉ thăm tối đa hai đỉnh, tầng tiếp theo có tối đa bốn đỉnh. Điều đó là hiển nhiên, vì mỗi đỉnh chỉ có thể gây ra tối đa hai lời gọi đệ quy.
Vì vậy hãy giả sử ta thăm ba hoặc bốn đỉnh ở tầng hiện tại.
Từ các đỉnh đó, ta sẽ phân tích kỹ hơn các đỉnh ở giữa.
Vì truy vấn tổng yêu cầu tổng của một mảng con liên tục, ta biết rằng các đoạn tương ứng với các đỉnh được thăm ở giữa sẽ được đoạn của truy vấn tổng bao trọn.
Do đó các đỉnh này sẽ không thực hiện bất kỳ lời gọi đệ quy nào.
Vì vậy chỉ có đỉnh ngoài cùng bên trái và đỉnh ngoài cùng bên phải mới có khả năng thực hiện lời gọi đệ quy.
Và những đỉnh đó sẽ chỉ tạo ra tối đa bốn lời gọi đệ quy, nên tầng tiếp theo cũng sẽ thỏa mãn khẳng định.
Ta có thể nói rằng một nhánh tiến về phía biên trái của truy vấn, và nhánh thứ hai tiến về phía biên phải.

Do đó ta thăm tối đa $4 \log n$ đỉnh tổng cộng, và điều đó tương đương với thời gian chạy $O(\log n)$.

Tóm lại, truy vấn hoạt động bằng cách chia đoạn đầu vào thành một số đoạn con mà tất cả các tổng của chúng đã được tính sẵn và lưu trong cây.
Và nếu ta ngừng chia mỗi khi đoạn truy vấn trùng với đoạn đỉnh, thì ta chỉ cần $O(\log n)$ đoạn như vậy, điều này tạo nên hiệu quả của Cây phân đoạn.

### Truy vấn cập nhật { #update-queries }

Bây giờ ta muốn sửa đổi một phần tử cụ thể trong mảng, giả sử ta muốn thực hiện phép gán $a[i] = x$.
Và ta phải xây dựng lại Cây phân đoạn, sao cho nó tương ứng với mảng mới đã sửa đổi.

Truy vấn này dễ hơn truy vấn tổng.
Mỗi tầng của Cây phân đoạn tạo thành một phân hoạch của mảng.
Do đó một phần tử $a[i]$ chỉ đóng góp vào một đoạn ở mỗi tầng.
Vì vậy chỉ cần $O(\log n)$ đỉnh cần được cập nhật.

Dễ thấy rằng yêu cầu cập nhật có thể được cài đặt bằng một hàm đệ quy.
Hàm nhận được đỉnh cây hiện tại, và nó gọi đệ quy chính nó với một trong hai đỉnh con (đỉnh có đoạn chứa $a[i]$), và sau đó tính lại giá trị tổng của nó, tương tự như cách làm trong phương thức xây dựng (tức là bằng tổng của hai đỉnh con).

Một lần nữa đây là hình minh họa sử dụng cùng mảng.
Ở đây ta thực hiện cập nhật $a[2] = 3$.
Các đỉnh màu xanh lá là các đỉnh mà ta thăm và cập nhật.

!["Cập nhật Cây phân đoạn tổng"](sum-segment-tree-update.png)

### Cài đặt ### { #implementation}

Xem xét chính là cách lưu trữ Cây phân đoạn.
Tất nhiên ta có thể định nghĩa một struct $\text{Vertex}$ và tạo các đối tượng lưu trữ ranh giới của đoạn, tổng của nó và thêm cả các con trỏ tới các đỉnh con của nó.
Tuy nhiên, điều này đòi hỏi lưu trữ rất nhiều thông tin dư thừa dưới dạng con trỏ.
Ta sẽ sử dụng một mẹo đơn giản để làm điều này hiệu quả hơn nhiều bằng cách sử dụng một _cấu trúc dữ liệu ngầm_: Chỉ lưu các tổng trong một mảng.
(Một phương pháp tương tự được sử dụng cho các đống nhị phân).
Tổng của đỉnh gốc ở chỉ số 1, các tổng của hai đỉnh con của nó ở các chỉ số 2 và 3, các tổng của các con của hai đỉnh đó ở các chỉ số 4 đến 7, v.v.
Với đánh chỉ số từ 1, một cách thuận tiện, đỉnh con trái của đỉnh ở chỉ số $i$ được lưu ở chỉ số $2i$, và đỉnh con phải ở chỉ số $2i + 1$.
Tương đương, cha của đỉnh ở chỉ số $i$ được lưu ở $i/2$ (chia nguyên).

Điều này đơn giản hóa cài đặt rất nhiều.
Ta không cần lưu cấu trúc của cây trong bộ nhớ.
Nó được định nghĩa ngầm.
Ta chỉ cần một mảng chứa các tổng của tất cả các đoạn.

Như đã lưu ý trước đó, ta cần lưu tối đa $4n$ đỉnh.
Có thể ít hơn, nhưng để thuận tiện ta luôn cấp phát một mảng có kích thước $4n$.
Sẽ có một số phần tử trong mảng tổng không tương ứng với bất kỳ đỉnh nào trong cây thực tế, nhưng điều này không làm phức tạp cài đặt.

Vì vậy, ta lưu Cây phân đoạn đơn giản dưới dạng một mảng $t[]$ với kích thước gấp bốn lần kích thước đầu vào $n$:

```{.cpp file=segment_tree_implementation_definition}
int n, t[4*MAXN];
```

Thủ tục xây dựng Cây phân đoạn từ một mảng $a[]$ cho trước trông như sau:
nó là một hàm đệ quy với các tham số $a[]$ (mảng đầu vào), $v$ (chỉ số của đỉnh hiện tại), và các ranh giới $tl$ và $tr$ của đoạn hiện tại.
Trong chương trình chính, hàm này sẽ được gọi với các tham số của đỉnh gốc: $v = 1$, $tl = 0$, và $tr = n$.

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

Tiếp theo, hàm trả lời truy vấn tổng cũng là một hàm đệ quy, nhận làm tham số thông tin về đỉnh/đoạn hiện tại (tức là chỉ số $v$ và các ranh giới $tl$ và $tr$) và cả thông tin về các ranh giới của truy vấn, $l$ và $r$.
Để đơn giản hóa mã, hàm này luôn thực hiện hai lời gọi đệ quy, ngay cả khi chỉ cần một - trong trường hợp đó lời gọi đệ quy thừa sẽ có $l > r$, và điều này có thể dễ dàng được bắt bằng một kiểm tra bổ sung ở đầu hàm.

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

Cuối cùng là truy vấn cập nhật. Hàm cũng sẽ nhận thông tin về đỉnh/đoạn hiện tại, và thêm cả tham số của truy vấn cập nhật (tức là vị trí của phần tử và giá trị mới của nó).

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

Hầu hết mọi người sử dụng cài đặt từ phần trước. Nếu bạn nhìn vào mảng `t`, bạn sẽ thấy nó theo thứ tự đánh số của các nút cây theo thứ tự duyệt BFS (duyệt theo tầng).
Sử dụng phép duyệt này, các con của đỉnh $v$ lần lượt là $2v$ và $2v + 1$.
Tuy nhiên nếu $n$ không phải là lũy thừa của hai, phương pháp này sẽ bỏ qua một số chỉ số và để lại một số phần của mảng `t` không được sử dụng.
Mức tiêu thụ bộ nhớ bị giới hạn bởi $4n$, mặc dù một Cây phân đoạn của mảng có $n$ phần tử chỉ cần $2n - 1$ đỉnh.

Tuy nhiên nó có thể được giảm.
Ta đánh số lại các đỉnh của cây theo thứ tự duyệt Euler tour (duyệt trước), và ta ghi tất cả các đỉnh này cạnh nhau.

Hãy xem xét một đỉnh ở chỉ số $v$, và giả sử nó chịu trách nhiệm cho đoạn $[l, r]$, và đặt $mid = \dfrac{l + r}{2}$.
Rõ ràng đỉnh con trái sẽ có chỉ số $v + 1$.
Đỉnh con trái chịu trách nhiệm cho đoạn $[l, mid]$, tức là tổng cộng sẽ có $2 * (mid - l + 1) - 1$ đỉnh trong cây con của đỉnh con trái.
Do đó ta có thể tính chỉ số của đỉnh con phải của $v$. Chỉ số sẽ là $v + 2 * (mid - l + 1)$.
Bằng cách đánh số này, ta đạt được sự giảm bộ nhớ cần thiết xuống $2n$.

## <a name="advanced-versions-of-segment-trees"></a>Các phiên bản nâng cao của Cây phân đoạn { #advanced-versions-of-segment-trees }


Cây phân đoạn là một cấu trúc dữ liệu rất linh hoạt, và cho phép các biến thể cũng như mở rộng theo nhiều hướng khác nhau.
Hãy thử phân loại chúng dưới đây.

### Các truy vấn phức tạp hơn { #more-complex-queries }

Có thể khá dễ dàng thay đổi Cây phân đoạn theo một hướng, sao cho nó tính các truy vấn khác (ví dụ tính giá trị nhỏ nhất / lớn nhất thay vì tổng), nhưng nó cũng có thể rất không tầm thường.

#### Tìm giá trị lớn nhất { #finding-the-maximum }

Hãy thay đổi nhẹ điều kiện của bài toán đã mô tả ở trên: thay vì truy vấn tổng, bây giờ ta sẽ thực hiện các truy vấn lớn nhất.

Cây sẽ có chính xác cùng cấu trúc như cây đã mô tả ở trên.
Ta chỉ cần thay đổi cách $t[v]$ được tính trong các hàm $\text{build}$ và $\text{update}$.
$t[v]$ bây giờ sẽ lưu giá trị lớn nhất của đoạn tương ứng.
Và ta cũng cần thay đổi cách tính giá trị trả về của hàm $\text{sum}$ (thay phép cộng bằng phép lấy lớn nhất).

Tất nhiên bài toán này có thể dễ dàng được thay đổi thành tính giá trị nhỏ nhất thay vì lớn nhất.

Thay vì trình bày một cài đặt cho bài toán này, cài đặt sẽ được đưa ra cho một phiên bản phức tạp hơn của bài toán này trong phần tiếp theo.

#### Tìm giá trị lớn nhất và số lần nó xuất hiện { #finding-the-maximum-and-the-number-of-times-it-appears }

Bài toán này rất giống bài trước.
Ngoài việc tìm giá trị lớn nhất, ta cũng phải tìm số lần xuất hiện của giá trị lớn nhất.

Để giải bài toán này, ta lưu một cặp số tại mỗi đỉnh trong cây:
Ngoài giá trị lớn nhất, ta còn lưu số lần xuất hiện của nó trong đoạn tương ứng.
Xác định cặp đúng cần lưu tại $t[v]$ vẫn có thể được thực hiện trong thời gian hằng bằng thông tin của các cặp được lưu tại các đỉnh con.
Việc kết hợp hai cặp như vậy nên được thực hiện trong một hàm riêng, vì đây sẽ là một phép toán mà ta sẽ thực hiện khi xây dựng cây, khi trả lời các truy vấn lớn nhất và khi thực hiện các sửa đổi.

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

Trong bài toán này, ta muốn tính GCD / LCM của tất cả các số trong các khoảng cho trước của mảng.

Biến thể thú vị này của Cây phân đoạn có thể được giải chính xác theo cách giống như các Cây phân đoạn mà ta đã suy ra cho các truy vấn tổng / nhỏ nhất / lớn nhất:
chỉ cần lưu GCD / LCM của đỉnh tương ứng tại mỗi đỉnh trong cây.
Việc kết hợp hai đỉnh có thể được thực hiện bằng cách tính GCD / LCM của cả hai đỉnh.

#### Đếm số số 0, tìm số 0 thứ $k$ { #counting-zero-search-kth data-toc-label="Đếm số số 0, tìm số 0 thứ k"}

Trong bài toán này, ta muốn tìm số lượng số 0 trong một khoảng cho trước, và thêm vào đó tìm chỉ số của số 0 thứ $k$ bằng một hàm thứ hai.

Một lần nữa ta phải thay đổi các giá trị lưu trữ của cây một chút:
Lần này ta sẽ lưu số lượng số 0 trong mỗi đoạn vào $t[]$.
Khá rõ ràng cách cài đặt các hàm $\text{build}$, $\text{update}$ và $\text{count_zero}$, ta chỉ cần sử dụng các ý tưởng từ bài toán truy vấn tổng.
Như vậy ta đã giải được phần đầu của bài toán.

Bây giờ ta học cách giải bài toán tìm số 0 thứ $k$ trong mảng $a[]$.
Để làm bài toán này, ta sẽ đi xuống Cây phân đoạn, bắt đầu tại đỉnh gốc, và mỗi lần di chuyển đến đỉnh con trái hoặc phải, tùy thuộc vào đoạn nào chứa số 0 thứ $k$.
Để quyết định ta cần đi đến đỉnh con nào, chỉ cần nhìn vào số lượng số 0 xuất hiện trong đoạn tương ứng với đỉnh con trái.
Nếu số đếm đã tính sẵn này lớn hơn hoặc bằng $k$, cần đi xuống đỉnh con trái, và ngược lại đi xuống đỉnh con phải.
Lưu ý, nếu ta chọn đỉnh con phải, ta phải trừ số lượng số 0 của đỉnh con trái khỏi $k$.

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

#### Tìm một tiền tố của mảng có tổng cho trước { #searching-for-an-array-prefix-with-a-given-amount }

Bài toán như sau:
với một giá trị $x$ cho trước, ta phải nhanh chóng tìm chỉ số nhỏ nhất $i$ sao cho tổng của $i$ phần tử đầu tiên của mảng $a[]$ lớn hơn hoặc bằng $x$ (giả sử mảng $a[]$ chỉ chứa các giá trị không âm).

Bài toán này có thể được giải bằng tìm kiếm nhị phân, tính tổng các tiền tố bằng Cây phân đoạn.
Tuy nhiên điều này sẽ dẫn đến một lời giải $O(\log^2 n)$.

Thay vào đó ta có thể sử dụng ý tưởng giống như trong phần trước, và tìm vị trí bằng cách đi xuống cây:
bằng cách mỗi lần di chuyển sang trái hoặc sang phải, tùy thuộc vào tổng của đỉnh con trái.
Như vậy tìm được đáp án trong thời gian $O(\log n)$.

#### Tìm phần tử đầu tiên lớn hơn một giá trị cho trước { #searching-for-the-first-element-greater-than-a-given-amount }

Bài toán như sau:
với một giá trị $x$ và một khoảng $a[l \dots r)$ cho trước, tìm $i$ nhỏ nhất trong khoảng $a[l \dots r)$, sao cho $a[i]$ lớn hơn $x$.

Bài toán này có thể được giải bằng tìm kiếm nhị phân trên các truy vấn tiền tố lớn nhất với Cây phân đoạn.
Tuy nhiên, điều này sẽ dẫn đến một lời giải $O(\log^2 n)$.

Thay vào đó, ta có thể sử dụng ý tưởng giống như trong các phần trước, và tìm vị trí bằng cách đi xuống cây:
bằng cách mỗi lần di chuyển sang trái hoặc sang phải, tùy thuộc vào giá trị lớn nhất của đỉnh con trái.
Như vậy tìm được đáp án trong thời gian $O(\log n)$.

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

Ở đây một lần nữa ta nhận một khoảng $a[l \dots r)$ cho mỗi truy vấn, lần này ta phải tìm một đoạn con $a[l^\prime \dots r^\prime)$ sao cho $l \le l^\prime$ và $r^\prime \le r$ và tổng các phần tử của đoạn này là lớn nhất.
Như trước đây, ta cũng muốn có khả năng sửa đổi các phần tử riêng lẻ của mảng.
Các phần tử của mảng có thể là số âm, và đoạn con tối ưu có thể rỗng (ví dụ nếu tất cả các phần tử đều âm).

Bài toán này là một cách sử dụng không tầm thường của Cây phân đoạn.
Lần này ta sẽ lưu bốn giá trị cho mỗi đỉnh:
tổng của đoạn, tổng tiền tố lớn nhất, tổng hậu tố lớn nhất, và tổng của đoạn con lớn nhất trong đó.
Nói cách khác, đối với mỗi đoạn của Cây phân đoạn, đáp án đã được tính sẵn cũng như các đáp án cho các đoạn tiếp xúc với biên trái và biên phải của đoạn.

Làm sao xây dựng một cây với dữ liệu như vậy?
Một lần nữa ta tính nó một cách đệ quy:
ta trước tiên tính cả bốn giá trị cho đỉnh con trái và phải, sau đó kết hợp chúng để đạt được bốn giá trị cho đỉnh hiện tại.
Lưu ý đáp án cho đỉnh hiện tại là một trong:

 * đáp án của đỉnh con trái, nghĩa là đoạn con tối ưu hoàn toàn nằm trong đoạn của đỉnh con trái
 * đáp án của đỉnh con phải, nghĩa là đoạn con tối ưu hoàn toàn nằm trong đoạn của đỉnh con phải
 * tổng của tổng hậu tố lớn nhất của đỉnh con trái và tổng tiền tố lớn nhất của đỉnh con phải, nghĩa là đoạn con tối ưu giao với cả hai đỉnh con.

Do đó đáp án cho đỉnh hiện tại là giá trị lớn nhất trong ba giá trị này.
Việc tính tổng tiền tố / hậu tố lớn nhất thậm chí còn dễ hơn.
Đây là cài đặt hàm $\text{combine}$, nhận chỉ dữ liệu từ đỉnh con trái và phải, và trả về dữ liệu của đỉnh hiện tại.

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

Sử dụng hàm $\text{combine}$, ta có thể dễ dàng xây dựng Cây phân đoạn.
Ta có thể cài đặt nó chính xác theo cách giống như trong các cài đặt trước.
Để khởi tạo các đỉnh lá, ta thêm hàm phụ trợ $\text{make_data}$, sẽ trả về một đối tượng $\text{data}$ chứa thông tin của một giá trị đơn.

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
Để trả lời nó, ta đi xuống cây như trước, chia truy vấn thành một số đoạn con trùng với các đoạn của Cây phân đoạn, và kết hợp các đáp án trong chúng thành một đáp án duy nhất cho truy vấn.
Sau đó sẽ rõ ràng rằng công việc chính xác giống như trong Cây phân đoạn đơn giản, nhưng thay vì cộng / lấy nhỏ nhất / lấy lớn nhất các giá trị, ta sử dụng hàm $\text{combine}$.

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

### <a name="saving-the-entire-subarrays-in-each-vertex"></a>Lưu toàn bộ các đoạn con trong mỗi đỉnh { #saving-the-entire-subarrays-in-each-vertex }

Đây là một tiểu mục riêng biệt tách ra khỏi các mục khác, vì tại mỗi đỉnh của Cây phân đoạn, ta không lưu thông tin về đoạn tương ứng dưới dạng nén (tổng, nhỏ nhất, lớn nhất, ...), mà lưu tất cả các phần tử của đoạn.
Do đó gốc của Cây phân đoạn sẽ lưu tất cả các phần tử của mảng, đỉnh con trái sẽ lưu nửa đầu của mảng, đỉnh con phải lưu nửa sau, và cứ tiếp tục như vậy.

Trong ứng dụng đơn giản nhất của kỹ thuật này, ta lưu các phần tử theo thứ tự đã sắp xếp.
Trong các phiên bản phức tạp hơn, các phần tử không được lưu trong các danh sách, mà trong các cấu trúc dữ liệu nâng cao hơn (tập hợp, ánh xạ, ...).
Nhưng tất cả các phương pháp này có điểm chung là mỗi đỉnh yêu cầu bộ nhớ tuyến tính (tức là tỷ lệ với độ dài của đoạn tương ứng).

Câu hỏi tự nhiên đầu tiên khi xem xét các Cây phân đoạn này là về mức tiêu thụ bộ nhớ.
Trực giác điều này có thể trông giống $O(n^2)$ bộ nhớ, nhưng hóa ra toàn bộ cây sẽ chỉ cần $O(n \log n)$ bộ nhớ.
Tại sao lại như vậy?
Khá đơn giản, vì mỗi phần tử của mảng rơi vào $O(\log n)$ đoạn (hãy nhớ chiều cao của cây là $O(\log n)$).

Vì vậy mặc dù sự phô trương rõ ràng của một Cây phân đoạn như vậy, nó chỉ tiêu thụ nhiều hơn một chút so với Cây phân đoạn thông thường.

Một số ứng dụng điển hình của cấu trúc dữ liệu này được mô tả dưới đây.
Đáng chú ý là sự tương đồng của các Cây phân đoạn này với các cấu trúc dữ liệu 2D (thực tế đây là một cấu trúc dữ liệu 2D, nhưng với khả năng khá hạn chế).

#### Tìm số nhỏ nhất lớn hơn hoặc bằng một số chỉ định. Không có truy vấn sửa đổi. { #find-the-smallest-number-greater-or-equal-to-a-specified-number-no-modification-queries }

Ta muốn trả lời các truy vấn có dạng sau:
với ba số $(l, r, x)$ cho trước, ta phải tìm số nhỏ nhất trong đoạn $a[l \dots r)$ lớn hơn hoặc bằng $x$.

Ta xây dựng một Cây phân đoạn.
Tại mỗi đỉnh, ta lưu một danh sách đã sắp xếp của tất cả các số xuất hiện trong đoạn tương ứng, như đã mô tả ở trên.
Làm sao xây dựng một Cây phân đoạn như vậy hiệu quả nhất có thể?
Như mọi khi, ta tiếp cận bài toán này một cách đệ quy: giả sử các danh sách của đỉnh con trái và phải đã được xây dựng, và ta muốn xây dựng danh sách cho đỉnh hiện tại.
Từ góc nhìn này, phép toán giờ đây là hiển nhiên và có thể được thực hiện trong thời gian tuyến tính:
Ta chỉ cần kết hợp hai danh sách đã sắp xếp thành một, điều này có thể được thực hiện bằng cách duyệt qua chúng sử dụng hai con trỏ.
C++ STL đã có sẵn một cài đặt của thuật toán này.

Vì cấu trúc này của Cây phân đoạn và sự tương đồng với thuật toán sắp xếp trộn, cấu trúc dữ liệu này cũng thường được gọi là "Merge Sort Tree" (cây sắp xếp trộn).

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

Ta đã biết rằng Cây phân đoạn được xây dựng theo cách này sẽ yêu cầu $O(n \log n)$ bộ nhớ.
Và nhờ cài đặt này, việc xây dựng nó cũng mất $O(n \log n)$ thời gian, suy cho cùng mỗi danh sách được xây dựng trong thời gian tuyến tính theo kích thước của nó.

Bây giờ xem xét việc trả lời truy vấn.
Ta sẽ đi xuống cây, như trong Cây phân đoạn thông thường, chia đoạn $a[l \dots r)$ của ta thành một số đoạn con (tối đa $O(\log n)$ phần).
Rõ ràng rằng đáp án của toàn bộ truy vấn là giá trị nhỏ nhất của mỗi truy vấn con.
Vậy bây giờ ta chỉ cần hiểu cách trả lời một truy vấn trên một đoạn con như vậy tương ứng với một đỉnh nào đó của cây.

Ta đang ở một đỉnh nào đó của Cây phân đoạn và ta muốn tính đáp án cho truy vấn, tức là tìm số nhỏ nhất lớn hơn hoặc bằng một số $x$ cho trước.
Vì đỉnh chứa danh sách các phần tử theo thứ tự đã sắp xếp, ta chỉ cần thực hiện tìm kiếm nhị phân trên danh sách này và trả về số đầu tiên lớn hơn hoặc bằng $x$.

Do đó đáp án cho truy vấn trên một đoạn của cây mất $O(\log n)$ thời gian, và toàn bộ truy vấn được xử lý trong $O(\log^2 n)$.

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

Hằng số $\text{INF}$ bằng một số lớn nào đó lớn hơn tất cả các số trong mảng.
Việc sử dụng nó có nghĩa là không có số nào lớn hơn hoặc bằng $x$ trong đoạn.
Nó có ý nghĩa là "không có đáp án trong khoảng cho trước".

#### Tìm số nhỏ nhất lớn hơn hoặc bằng một số chỉ định. Với các truy vấn sửa đổi. { #find-the-smallest-number-greater-or-equal-to-a-specified-number-with-modification-queries }

Bài toán này tương tự bài trước.
Cách tiếp cận cuối cùng có một nhược điểm, không thể sửa đổi mảng giữa các lần trả lời truy vấn.
Bây giờ ta muốn làm chính xác điều này: một truy vấn sửa đổi sẽ thực hiện phép gán $a[i] = y$.

Lời giải tương tự như lời giải của bài toán trước, nhưng thay vì các danh sách tại mỗi đỉnh của Cây phân đoạn, ta sẽ lưu một danh sách cân bằng cho phép tìm kiếm số, xóa số và chèn số mới một cách nhanh chóng.
Vì mảng có thể chứa một số lặp lại, lựa chọn tối ưu là cấu trúc dữ liệu $\text{multiset}$.

Việc xây dựng một Cây phân đoạn như vậy được thực hiện gần như theo cách giống như trong bài toán trước, chỉ khác là bây giờ ta cần kết hợp các $\text{multiset}$ chứ không phải các danh sách đã sắp xếp.
Điều này dẫn đến thời gian xây dựng $O(n \log^2 n)$ (nói chung việc trộn hai cây đỏ-đen có thể được thực hiện trong thời gian tuyến tính, nhưng C++ STL không đảm bảo độ phức tạp thời gian này).

Hàm $\text{query}$ cũng gần như tương đương, chỉ khác là bây giờ hàm $\text{lower_bound}$ của $\text{multiset}$ nên được gọi thay thế ($\text{std::lower_bound}$ chỉ hoạt động trong thời gian $O(\log n)$ nếu sử dụng với các iterator truy cập ngẫu nhiên).

Cuối cùng là yêu cầu sửa đổi.
Để xử lý nó, ta phải đi xuống cây, và sửa đổi tất cả các $\text{multiset}$ của các đoạn tương ứng chứa phần tử bị ảnh hưởng.
Ta chỉ cần xóa giá trị cũ của phần tử này (nhưng chỉ một lần xuất hiện), và chèn giá trị mới.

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

Việc xử lý truy vấn sửa đổi này cũng mất $O(\log^2 n)$ thời gian.

#### Tìm số nhỏ nhất lớn hơn hoặc bằng một số chỉ định. Tăng tốc với "fractional cascading". { #find-the-smallest-number-greater-or-equal-to-a-specified-number-acceleration-with-fractional-cascading }

Ta có cùng đề bài, ta muốn tìm số nhỏ nhất lớn hơn hoặc bằng $x$ trong một đoạn, nhưng lần này trong thời gian $O(\log n)$.
Ta sẽ cải thiện độ phức tạp thời gian bằng kỹ thuật "fractional cascading" (phân tầng phân số).

Fractional cascading là một kỹ thuật đơn giản cho phép cải thiện thời gian chạy của nhiều tìm kiếm nhị phân, được thực hiện đồng thời. 
Cách tiếp cận trước đây của ta đối với truy vấn tìm kiếm là chia bài toán thành một số bài toán con, mỗi bài được giải bằng một tìm kiếm nhị phân.
Fractional cascading cho phép thay thế tất cả các tìm kiếm nhị phân này bằng một tìm kiếm duy nhất.

Ví dụ đơn giản và rõ ràng nhất của fractional cascading là bài toán sau:
có $k$ danh sách số đã sắp xếp, và ta phải tìm trong mỗi danh sách số đầu tiên lớn hơn hoặc bằng số cho trước.

Thay vì thực hiện tìm kiếm nhị phân cho mỗi danh sách, ta có thể trộn tất cả các danh sách thành một danh sách lớn đã sắp xếp.
Thêm vào đó, đối với mỗi phần tử $y$, ta lưu một danh sách các kết quả của việc tìm kiếm $y$ trong mỗi danh sách trong $k$ danh sách.
Do đó nếu ta muốn tìm số nhỏ nhất lớn hơn hoặc bằng $x$, ta chỉ cần thực hiện một tìm kiếm nhị phân duy nhất, và từ danh sách các chỉ số ta có thể xác định số nhỏ nhất trong mỗi danh sách.
Tuy nhiên cách tiếp cận này đòi hỏi $O(n \cdot k)$ bộ nhớ ($n$ là độ dài của các danh sách đã trộn), điều này có thể khá không hiệu quả.

Fractional cascading giảm độ phức tạp bộ nhớ này xuống $O(n)$ bộ nhớ, bằng cách tạo từ $k$ danh sách đầu vào $k$ danh sách mới, trong đó mỗi danh sách chứa danh sách tương ứng và thêm cả mỗi phần tử thứ hai của danh sách mới tiếp theo.
Sử dụng cấu trúc này, chỉ cần lưu hai chỉ số, chỉ số của phần tử trong danh sách ban đầu, và chỉ số của phần tử trong danh sách mới tiếp theo.
Vì vậy cách tiếp cận này chỉ sử dụng $O(n)$ bộ nhớ, và vẫn có thể trả lời các truy vấn bằng một tìm kiếm nhị phân duy nhất.

Nhưng đối với ứng dụng của ta, ta không cần toàn bộ sức mạnh của fractional cascading.
Trong Cây phân đoạn của ta, một đỉnh sẽ chứa danh sách đã sắp xếp của tất cả các phần tử xuất hiện trong cây con trái hoặc phải (như trong Merge Sort Tree).
Thêm vào danh sách đã sắp xếp này, ta lưu hai vị trí cho mỗi phần tử.
Đối với một phần tử $y$, ta lưu chỉ số nhỏ nhất $i$, sao cho phần tử thứ $i$ trong danh sách đã sắp xếp của đỉnh con trái lớn hơn hoặc bằng $y$.
Và ta lưu chỉ số nhỏ nhất $j$, sao cho phần tử thứ $j$ trong danh sách đã sắp xếp của đỉnh con phải lớn hơn hoặc bằng $y$.
Các giá trị này có thể được tính song song với bước trộn khi ta xây dựng cây.

Điều này tăng tốc các truy vấn như thế nào?

Hãy nhớ, trong lời giải thông thường, ta thực hiện tìm kiếm nhị phân ở mọi nút.
Nhưng với sửa đổi này, ta có thể tránh tất cả ngoại trừ một.

Để trả lời một truy vấn, ta chỉ cần thực hiện tìm kiếm nhị phân tại nút gốc.
Điều này cho ta phần tử nhỏ nhất $y \ge x$ trong toàn bộ mảng, nhưng nó cũng cho ta hai vị trí.
Chỉ số của phần tử nhỏ nhất lớn hơn hoặc bằng $x$ trong cây con trái, và chỉ số của phần tử nhỏ nhất $y$ trong cây con phải. Lưu ý rằng $\ge y$ giống như $\ge x$, vì mảng của ta không chứa bất kỳ phần tử nào giữa $x$ và $y$.
Trong lời giải Merge Sort Tree thông thường, ta sẽ tính các chỉ số này qua tìm kiếm nhị phân, nhưng với sự trợ giúp của các giá trị đã tính sẵn, ta chỉ cần tra cứu chúng trong $O(1)$.
Và ta có thể lặp lại điều đó cho đến khi ta thăm tất cả các nút bao phủ khoảng truy vấn của ta.

Tóm lại, như thường lệ, ta chạm vào $O(\log n)$ nút trong một truy vấn. Tại nút gốc, ta thực hiện tìm kiếm nhị phân, và ở tất cả các nút khác, ta chỉ thực hiện công việc hằng.
Điều này có nghĩa là độ phức tạp để trả lời một truy vấn là $O(\log n)$.

Nhưng hãy lưu ý, điều này sử dụng gấp ba lần bộ nhớ so với một Merge Sort Tree thông thường, vốn đã sử dụng rất nhiều bộ nhớ ($O(n \log n)$).

Việc áp dụng kỹ thuật này cho một bài toán không yêu cầu bất kỳ truy vấn sửa đổi nào là đơn giản.
Hai vị trí chỉ là các số nguyên và có thể dễ dàng được tính bằng cách đếm khi trộn hai dãy đã sắp xếp.

Vẫn có thể cho phép cả các truy vấn sửa đổi, nhưng điều đó làm phức tạp toàn bộ mã.
Thay vì các số nguyên, ta cần lưu mảng đã sắp xếp dưới dạng `multiset`, và thay vì các chỉ số ta cần lưu các iterator.
Và ta cần làm việc rất cẩn thận, sao cho tăng hoặc giảm các iterator đúng trong một truy vấn sửa đổi.

#### Các biến thể khả dĩ khác { #other-possible-variations }

Kỹ thuật này ngụ ý một lớp ứng dụng khả dĩ hoàn toàn mới.
Thay vì lưu một $\text{vector}$ hoặc một $\text{multiset}$ trong mỗi đỉnh, các cấu trúc dữ liệu khác có thể được sử dụng:
các Cây phân đoạn khác (được thảo luận phần nào trong [Tổng quát hóa lên các chiều cao hơn](segment_tree.md#generalization-to-higher-dimensions)), Cây Fenwick, cây Cartesian, v.v.

### Cập nhật trên khoảng (Lan truyền lười biếng) { #range-updates-lazy-propagation }

Tất cả các bài toán trong các phần trên đều thảo luận về các truy vấn sửa đổi chỉ ảnh hưởng đến một phần tử đơn lẻ của mảng mỗi lần.
Tuy nhiên Cây phân đoạn cho phép áp dụng các truy vấn sửa đổi lên toàn bộ một đoạn gồm các phần tử liên tục, và thực hiện truy vấn trong cùng thời gian $O(\log n)$.

#### Cộng trên các đoạn { #addition-on-segments }

Ta bắt đầu bằng cách xem xét các bài toán có dạng đơn giản nhất: truy vấn sửa đổi phải cộng một số $x$ vào tất cả các số trong đoạn $a[l \dots r)$.
Truy vấn thứ hai mà ta phải trả lời chỉ hỏi giá trị của $a[i]$.

Để làm cho truy vấn cộng trở nên hiệu quả, ta lưu tại mỗi đỉnh trong Cây phân đoạn số mà ta nên cộng vào tất cả các số trong đoạn tương ứng.
Ví dụ, nếu truy vấn "cộng 3 vào toàn bộ mảng $a[0 \dots n-1]$" đến, thì ta đặt số 3 vào gốc của cây.
Nói chung, ta phải đặt số này vào nhiều đoạn, tạo thành một phân hoạch của đoạn truy vấn.
Do đó ta không phải thay đổi tất cả $O(n)$ giá trị, mà chỉ $O(\log n)$ giá trị.

Nếu bây giờ có một truy vấn hỏi giá trị hiện tại của một phần tử mảng cụ thể, chỉ cần đi xuống cây và cộng tất cả các giá trị tìm thấy trên đường đi.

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

#### Gán trên các đoạn { #assignment-on-segments }

Giả sử bây giờ truy vấn sửa đổi yêu cầu gán mỗi phần tử của một đoạn $a[l \dots r)$ nào đó bằng một giá trị $p$.
Làm truy vấn thứ hai, ta sẽ lại xem xét việc đọc giá trị của mảng $a[i]$.

Để thực hiện truy vấn sửa đổi này trên toàn bộ một đoạn, ta phải lưu tại mỗi đỉnh của Cây phân đoạn xem đoạn tương ứng có được bao phủ hoàn toàn bởi cùng một giá trị hay không.
Điều này cho phép ta thực hiện một cập nhật "lười biếng":
thay vì thay đổi tất cả các đoạn trong cây bao phủ đoạn truy vấn, ta chỉ thay đổi một số đoạn, và để nguyên các đoạn khác.
Một đỉnh được đánh dấu sẽ có nghĩa là mọi phần tử của đoạn tương ứng được gán bằng giá trị đó, và thực tế cả cây con cũng chỉ nên chứa giá trị này.
Theo một nghĩa nào đó, ta lười biếng và trì hoãn việc ghi giá trị mới vào tất cả các đỉnh đó.
Ta có thể làm công việc tẻ nhạt này sau, nếu cần thiết.

Vì vậy sau khi truy vấn sửa đổi được thực thi, một số phần của cây trở nên không liên quan - một số sửa đổi vẫn chưa được thực hiện trong đó.

Ví dụ, nếu một truy vấn sửa đổi "gán một số vào toàn bộ mảng $a[0 \dots n-1]$" được thực hiện, trong Cây phân đoạn chỉ có một thay đổi duy nhất được thực hiện - số được đặt vào gốc của cây và đỉnh này được đánh dấu.
Các đoạn còn lại vẫn không thay đổi, mặc dù thực tế số nên được đặt trong toàn bộ cây.

Giả sử bây giờ truy vấn sửa đổi thứ hai nói rằng nửa đầu của mảng $a[0 \dots n/2]$ nên được gán bằng một số khác.
Để xử lý truy vấn này, ta phải gán mỗi phần tử trong toàn bộ đỉnh con trái của đỉnh gốc bằng số đó.
Nhưng trước khi làm điều này, ta phải giải quyết đỉnh gốc trước.
Sự tinh tế ở đây là nửa phải của mảng vẫn nên được gán bằng giá trị của truy vấn đầu tiên, và tại thời điểm đó không có thông tin nào được lưu cho nửa phải.

Cách giải quyết là đẩy thông tin của gốc xuống các đỉnh con của nó, tức là nếu gốc của cây được gán một số nào đó, thì ta gán cho cả đỉnh con trái và đỉnh con phải bằng số đó và xóa dấu của gốc.
Sau đó, ta có thể gán cho đỉnh con trái giá trị mới, mà không mất bất kỳ thông tin cần thiết nào.

Tóm tắt lại, ta có:
đối với bất kỳ truy vấn nào (truy vấn sửa đổi hoặc truy vấn đọc) trong quá trình đi xuống cây, ta nên luôn luôn đẩy thông tin từ đỉnh hiện tại xuống cả hai đỉnh con của nó.
Ta có thể hiểu điều này theo cách rằng khi đi xuống cây, ta áp dụng các sửa đổi bị trì hoãn, nhưng chính xác bằng mức cần thiết (để không làm giảm độ phức tạp $O(\log n)$).

Đối với cài đặt, ta cần tạo một hàm $\text{push}$, sẽ nhận đỉnh hiện tại, và nó sẽ đẩy thông tin của đỉnh đó xuống cả hai đỉnh con của nó.
Ta sẽ gọi hàm này ở đầu các hàm truy vấn (nhưng ta sẽ không gọi nó từ các lá, vì không cần đẩy thông tin từ chúng xuống thêm nữa).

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

Lưu ý: hàm $\text{get}$ cũng có thể được cài đặt theo một cách khác:
không thực hiện các cập nhật trì hoãn, mà trả về ngay giá trị $t[v]$ nếu $marked[v]$ là true.

#### Cộng trên các đoạn, truy vấn giá trị lớn nhất { #adding-on-segments-querying-for-maximum }

Bây giờ truy vấn sửa đổi là cộng một số vào tất cả các phần tử trong một khoảng, và truy vấn đọc là tìm giá trị lớn nhất trong một khoảng.

Vì vậy đối với mỗi đỉnh của Cây phân đoạn, ta phải lưu giá trị lớn nhất của đoạn con tương ứng.
Phần thú vị là cách tính lại các giá trị này trong một yêu cầu sửa đổi.

Cho mục đích này, ta lưu thêm một giá trị cho mỗi đỉnh.
Trong giá trị này, ta lưu các số hạng cộng mà ta chưa lan truyền xuống các đỉnh con.
Trước khi duyệt đến một đỉnh con, ta gọi $\text{push}$ và lan truyền giá trị xuống cả hai đỉnh con.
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

Cây phân đoạn có thể được tổng quát hóa khá tự nhiên lên các chiều cao hơn.

#### Cây phân đoạn 2D đơn giản { #simple-2d-segment-tree }

Cho một ma trận $a[0 \dots n-1, 0 \dots m-1]$, và ta phải tìm tổng (hoặc giá trị nhỏ nhất/lớn nhất) trên một ma trận con $a[x_1 \dots x_2, y_1 \dots y_2]$ nào đó, cũng như thực hiện các sửa đổi các phần tử riêng lẻ của ma trận (tức là các truy vấn có dạng $a[x][y] = p$).

Vì vậy ta xây dựng một Cây phân đoạn 2D: trước tiên là Cây phân đoạn theo tọa độ thứ nhất ($x$), sau đó là theo tọa độ thứ hai ($y$).

Để làm cho quá trình xây dựng dễ hiểu hơn, bạn có thể tạm thời quên rằng ma trận là hai chiều, và chỉ giữ lại tọa độ thứ nhất.
Ta sẽ xây dựng một Cây phân đoạn một chiều thông thường chỉ sử dụng tọa độ thứ nhất.
Nhưng thay vì lưu một số trong một đoạn, ta lưu toàn bộ một Cây phân đoạn:
tức là tại thời điểm này ta nhớ rằng ta cũng có tọa độ thứ hai; nhưng vì tại thời điểm này tọa độ thứ nhất đã được cố định cho một khoảng $[l \dots r)$ nào đó, ta thực sự làm việc với một dải $a[l \dots r, 0 \dots m-1]$ như vậy và đối với nó, ta xây dựng một Cây phân đoạn.

Đây là cài đặt việc xây dựng một Cây phân đoạn 2D.
Nó thực sự đại diện cho hai khối riêng biệt:
việc xây dựng Cây phân đoạn dọc theo tọa độ $x$ ($\text{build}_x$), và tọa độ $y$ ($\text{build}_y$).
Đối với các nút lá trong $\text{build}_y$, ta phải phân biệt hai trường hợp:
khi đoạn hiện tại của tọa độ thứ nhất $[tlx \dots trx]$ có độ dài 1, và khi nó có độ dài lớn hơn một. Trong trường hợp thứ nhất, ta chỉ lấy giá trị tương ứng từ ma trận, và trong trường hợp thứ hai, ta có thể kết hợp các giá trị của hai Cây phân đoạn từ đỉnh con trái và phải theo tọa độ $x$.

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

Một Cây phân đoạn như vậy vẫn sử dụng lượng bộ nhớ tuyến tính, nhưng với một hằng số lớn hơn: $16 n m$.
Rõ ràng thủ tục $\text{build}_x$ đã mô tả cũng hoạt động trong thời gian tuyến tính.

Bây giờ ta chuyển sang việc xử lý các truy vấn. Ta sẽ trả lời truy vấn hai chiều bằng cùng nguyên tắc:
trước tiên chia truy vấn theo tọa độ thứ nhất, và sau đó đối với mỗi đỉnh đạt được, ta gọi Cây phân đoạn tương ứng của tọa độ thứ hai.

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

Hàm này hoạt động trong thời gian $O(\log n \log m)$, vì nó trước tiên đi xuống cây theo tọa độ thứ nhất, và đối với mỗi đỉnh được duyệt trong cây, nó thực hiện một truy vấn trong Cây phân đoạn tương ứng dọc theo tọa độ thứ hai.

Cuối cùng ta xem xét truy vấn sửa đổi.
Ta muốn học cách sửa đổi Cây phân đoạn phù hợp với sự thay đổi giá trị của một phần tử $a[x][y] = p$.
Rõ ràng, các thay đổi sẽ chỉ xảy ra ở những đỉnh của Cây phân đoạn thứ nhất bao phủ tọa độ $x$ (và sẽ có $O(\log n)$ đỉnh như vậy), và đối với các Cây phân đoạn tương ứng với chúng, các thay đổi sẽ chỉ xảy ra ở những đỉnh bao phủ tọa độ $y$ (và sẽ có $O(\log m)$ đỉnh như vậy).
Do đó cài đặt sẽ không khác nhiều so với trường hợp một chiều, chỉ khác là bây giờ ta trước tiên đi xuống tọa độ thứ nhất, rồi đến tọa độ thứ hai.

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

#### Nén Cây phân đoạn 2D { #compression-of-2d-segment-tree }

Giả sử bài toán như sau: có $n$ điểm trên mặt phẳng được cho bởi tọa độ $(x_i, y_i)$ của chúng và các truy vấn có dạng "đếm số điểm nằm trong hình chữ nhật $((x_1, y_1), (x_2, y_2))$".
Rõ ràng rằng trong trường hợp bài toán như vậy, việc xây dựng một Cây phân đoạn hai chiều với $O(n^2)$ phần tử trở nên lãng phí một cách vô lý.
Phần lớn bộ nhớ này sẽ bị lãng phí, vì mỗi điểm đơn lẻ chỉ có thể rơi vào $O(\log n)$ đoạn của cây dọc theo tọa độ thứ nhất, và do đó tổng kích thước "hữu ích" của tất cả các đoạn cây trên tọa độ thứ hai là $O(n \log n)$.

Vì vậy ta tiến hành như sau:
tại mỗi đỉnh của Cây phân đoạn theo tọa độ thứ nhất, ta lưu một Cây phân đoạn chỉ được xây dựng bằng các tọa độ thứ hai xuất hiện trong đoạn hiện tại của tọa độ thứ nhất.
Nói cách khác, khi xây dựng một Cây phân đoạn bên trong một đỉnh nào đó với chỉ số $vx$ và các ranh giới $tlx$ và $trx$, ta chỉ xem xét những điểm rơi vào khoảng này $x \in [tlx, trx]$, và xây dựng một Cây phân đoạn chỉ sử dụng chúng.

Như vậy ta sẽ đạt được rằng mỗi Cây phân đoạn trên tọa độ thứ hai sẽ chiếm chính xác lượng bộ nhớ mà nó cần.
Kết quả là, tổng lượng bộ nhớ sẽ giảm xuống $O(n \log n)$.
Ta vẫn có thể trả lời các truy vấn trong thời gian $O(\log^2 n)$, ta chỉ cần thực hiện tìm kiếm nhị phân trên tọa độ thứ hai, nhưng điều này sẽ không làm xấu đi độ phức tạp.

Nhưng các truy vấn sửa đổi sẽ không thể thực hiện với cấu trúc này:
thực tế nếu một điểm mới xuất hiện, ta phải thêm một phần tử mới vào giữa một Cây phân đoạn nào đó dọc theo tọa độ thứ hai, điều mà không thể được thực hiện một cách hiệu quả.

Tóm lại, ta lưu ý rằng Cây phân đoạn hai chiều được thu nhỏ theo cách đã mô tả trở nên gần như tương đương với việc sửa đổi Cây phân đoạn một chiều (xem [Lưu toàn bộ các đoạn con trong mỗi đỉnh](segment_tree.md#saving-the-entire-subarrays-in-each-vertex)).
Đặc biệt, Cây phân đoạn hai chiều chỉ là một trường hợp đặc biệt của việc lưu một mảng con trong mỗi đỉnh của cây.
Suy ra rằng nếu bạn buộc phải từ bỏ Cây phân đoạn hai chiều do không thể thực hiện một truy vấn, điều đó có ý nghĩa là thử thay thế Cây phân đoạn lồng nhau bằng một cấu trúc dữ liệu mạnh hơn, ví dụ cây Cartesian.

### Bảo tồn lịch sử các giá trị của nó (Cây phân đoạn bền vững) { #preserving-the-history-of-its-values-persistent-segment-tree }

Cấu trúc dữ liệu bền vững (persistent) là một cấu trúc dữ liệu ghi nhớ trạng thái trước đó của nó cho mỗi sửa đổi.
Điều này cho phép truy cập bất kỳ phiên bản nào của cấu trúc dữ liệu mà ta quan tâm và thực hiện truy vấn trên nó.

Cây phân đoạn là một cấu trúc dữ liệu có thể được biến thành một cấu trúc dữ liệu bền vững một cách hiệu quả (cả về thời gian và mức tiêu thụ bộ nhớ).
Ta muốn tránh sao chép toàn bộ cây trước mỗi sửa đổi, và ta không muốn mất hành vi thời gian $O(\log n)$ khi trả lời các truy vấn trên khoảng.

Thực tế, bất kỳ yêu cầu thay đổi nào trong Cây phân đoạn đều dẫn đến thay đổi dữ liệu của chỉ $O(\log n)$ đỉnh dọc theo đường bắt đầu từ gốc.
Vì vậy nếu ta lưu Cây phân đoạn sử dụng các con trỏ (tức là một đỉnh lưu con trỏ tới các đỉnh con trái và phải), thì khi thực hiện truy vấn sửa đổi, ta chỉ cần tạo các đỉnh mới thay vì thay đổi các đỉnh có sẵn.
Các đỉnh không bị ảnh hưởng bởi truy vấn sửa đổi vẫn có thể được sử dụng bằng cách trỏ các con trỏ tới các đỉnh cũ.
Do đó đối với một truy vấn sửa đổi, $O(\log n)$ đỉnh mới sẽ được tạo ra, bao gồm một đỉnh gốc mới của Cây phân đoạn, và toàn bộ phiên bản trước của cây có gốc tại đỉnh gốc cũ sẽ vẫn không thay đổi.

Hãy đưa ra một cài đặt ví dụ cho Cây phân đoạn đơn giản nhất: khi chỉ có truy vấn hỏi tổng, và các truy vấn sửa đổi các phần tử đơn lẻ.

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

Đối với mỗi sửa đổi của Cây phân đoạn, ta sẽ nhận được một đỉnh gốc mới.
Để nhanh chóng chuyển đổi giữa hai phiên bản khác nhau của Cây phân đoạn, ta cần lưu các gốc này trong một mảng.
Để sử dụng một phiên bản cụ thể của Cây phân đoạn, ta chỉ cần gọi truy vấn sử dụng đỉnh gốc phù hợp.

Với cách tiếp cận đã mô tả ở trên, hầu như bất kỳ Cây phân đoạn nào cũng có thể được biến thành một cấu trúc dữ liệu bền vững.

#### Tìm số nhỏ nhất thứ $k$ trong một khoảng { #finding-the-k-th-smallest-number-in-a-range data-toc-label="Tìm số nhỏ nhất thứ k trong một khoảng" }

Lần này ta phải trả lời các truy vấn có dạng "Phần tử nhỏ nhất thứ $k$ trong khoảng $a[l \dots r)$ là gì".
Truy vấn này có thể được trả lời bằng tìm kiếm nhị phân và một Merge Sort Tree, nhưng độ phức tạp thời gian cho một truy vấn đơn sẽ là $O(\log^3 n)$.
Ta sẽ hoàn thành cùng nhiệm vụ đó sử dụng một Cây phân đoạn bền vững trong $O(\log n)$.

Trước tiên ta sẽ thảo luận một lời giải cho một bài toán đơn giản hơn:
Ta sẽ chỉ xem xét các mảng mà các phần tử bị giới hạn bởi $0 \le a[i] \lt n$.
Và ta chỉ muốn tìm phần tử nhỏ nhất thứ $k$ trong một tiền tố nào đó của mảng $a$.
Sẽ rất dễ dàng mở rộng các ý tưởng đã phát triển sau này cho các mảng không bị giới hạn và các truy vấn trên khoảng không bị giới hạn.
Lưu ý rằng ta sẽ sử dụng đánh chỉ số từ 1 cho $a$.

Ta sẽ sử dụng một Cây phân đoạn đếm tất cả các số xuất hiện, tức là trong Cây phân đoạn, ta sẽ lưu biểu đồ tần suất (histogram) của mảng.
Vì vậy các đỉnh lá sẽ lưu số lần các giá trị $0$, $1$, $\dots$, $n-1$ xuất hiện trong mảng, và các đỉnh khác lưu số lượng các số trong một khoảng nào đó có trong mảng.
Nói cách khác, ta tạo một Cây phân đoạn thông thường với các truy vấn tổng trên biểu đồ tần suất của mảng.
Nhưng thay vì tạo tất cả $n$ Cây phân đoạn cho mọi tiền tố khả dĩ, ta sẽ tạo một cây bền vững, chứa cùng thông tin.
Ta sẽ bắt đầu với một Cây phân đoạn rỗng (tất cả các số đếm sẽ là $0$) được trỏ bởi $root_0$, và thêm các phần tử $a[1]$, $a[2]$, $\dots$, $a[n]$ lần lượt từng cái một.
Đối với mỗi sửa đổi, ta sẽ nhận được một đỉnh gốc mới, hãy gọi $root_i$ là gốc của Cây phân đoạn sau khi chèn $i$ phần tử đầu tiên của mảng $a$.
Cây phân đoạn có gốc tại $root_i$ sẽ chứa biểu đồ tần suất của tiền tố $a[1 \dots i]$.
Sử dụng Cây phân đoạn này, ta có thể tìm trong thời gian $O(\log n)$ vị trí của phần tử thứ $k$ bằng cùng kỹ thuật đã thảo luận trong [Đếm số số 0, tìm số 0 thứ $k$](segment_tree.md#counting-zero-search-kth).

Bây giờ đến phiên bản không bị giới hạn của bài toán.

Trước tiên là giới hạn trên các truy vấn:
Thay vì chỉ thực hiện các truy vấn này trên một tiền tố của $a$, ta muốn sử dụng bất kỳ đoạn tùy ý nào $a[l \dots r)$.
Ở đây ta cần một Cây phân đoạn biểu diễn biểu đồ tần suất của các phần tử trong khoảng $a[l \dots r)$.
Dễ thấy rằng một Cây phân đoạn như vậy chỉ là hiệu giữa Cây phân đoạn có gốc tại $root_{r}$ và Cây phân đoạn có gốc tại $root_{l-1}$, tức là mỗi đỉnh trong Cây phân đoạn $[l \dots r)$ có thể được tính bằng đỉnh của cây $root_{r}$ trừ đi đỉnh của cây $root_{l-1}$.

Trong cài đặt hàm $\text{find_kth}$, điều này có thể được xử lý bằng cách truyền hai con trỏ đỉnh và tính số đếm/tổng của đoạn hiện tại như hiệu của hai số đếm/tổng của các đỉnh.

Đây là các hàm $\text{build}$, $\text{update}$ và $\text{find_kth}$ đã sửa đổi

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

Như đã viết ở trên, ta cần lưu gốc của Cây phân đoạn ban đầu, và cả tất cả các gốc sau mỗi cập nhật.
Đây là mã xây dựng một Cây phân đoạn bền vững trên một vector `a` với các phần tử trong khoảng `[0, MAX_VALUE]`.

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
Ta thực sự có thể biến đổi bất kỳ mảng nào thành mảng như vậy bằng nén chỉ số.
Phần tử nhỏ nhất trong mảng sẽ được gán giá trị 0, phần tử nhỏ thứ hai được gán giá trị 1, v.v.
Dễ dàng tạo các bảng tra cứu (ví dụ sử dụng $\text{map}$), chuyển đổi một giá trị thành chỉ số của nó và ngược lại trong thời gian $O(\log n)$.



### Cây phân đoạn động { #dynamic-segment-tree }

(Được gọi như vậy vì hình dạng của nó là động và các nút thường được cấp phát động.
Còn được biết đến là _cây phân đoạn ngầm_ hoặc _cây phân đoạn thưa_.)

Trước đây, ta đã xem xét các trường hợp khi ta có khả năng xây dựng cây phân đoạn ban đầu. Nhưng phải làm gì nếu kích thước ban đầu được lấp đầy bởi một phần tử mặc định nào đó, nhưng kích thước của nó không cho phép ta xây dựng hoàn chỉnh lên đến nó từ trước?

Ta có thể giải bài toán này bằng cách tạo một cây phân đoạn một cách lười biếng (tăng dần). Ban đầu, ta sẽ chỉ tạo gốc, và ta sẽ chỉ tạo các đỉnh khác khi ta cần chúng.
Trong trường hợp này, ta sẽ sử dụng cài đặt trên các con trỏ (trước khi đi đến các đỉnh con, kiểm tra xem chúng đã được tạo chưa, và nếu chưa thì tạo chúng).
Mỗi truy vấn vẫn chỉ có độ phức tạp $O(\log n)$, đủ nhỏ cho hầu hết các trường hợp sử dụng (ví dụ $\log_2 10^9 \approx 30$).

Trong cài đặt này, ta có hai truy vấn, thêm một giá trị vào một vị trí (ban đầu tất cả các giá trị đều là $0$), và tính tổng tất cả các giá trị trong một khoảng.
`Vertex(0, n)` sẽ là đỉnh gốc của cây ngầm.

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

Rõ ràng ý tưởng này có thể được mở rộng theo nhiều cách khác nhau. Ví dụ bằng cách thêm hỗ trợ cho các cập nhật trên khoảng thông qua lan truyền lười biếng.

## Các bài tập { #practice-problems }

* [SPOJ - KQUERY](http://www.spoj.com/problems/KQUERY/) [Cây phân đoạn bền vững / Cây sắp xếp trộn]
* [Codeforces - The Brega Game](https://codeforces.com/gym/106667/problem/J)
* [Codeforces - Xenia and Bit Operations](https://codeforces.com/problemset/problem/339/D)
* [UVA 11402 - Ahoy, Pirates!](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2397)
* [SPOJ - GSS3](http://www.spoj.com/problems/GSS3/)
* [Codeforces - Sereja And Brackets](https://codeforces.com/contest/380/problem/C)
* [Codeforces - Distinct Characters Queries](https://codeforces.com/problemset/problem/1234/D)
* [Codeforces - Knight Tournament](https://codeforces.com/contest/356/problem/A) [Dành cho người mới bắt đầu]
* [Codeforces - Ant colony](https://codeforces.com/contest/474/problem/F)
* [Codeforces - Drazil and Park](https://codeforces.com/contest/515/problem/E)
* [Codeforces - Circular RMQ](https://codeforces.com/problemset/problem/52/C)
* [Codeforces - Lucky Array](https://codeforces.com/contest/121/problem/E)
* [Codeforces - The Child and Sequence](https://codeforces.com/contest/438/problem/D)
* [Codeforces - DZY Loves Fibonacci Numbers](https://codeforces.com/contest/446/problem/C) [Lan truyền lười biếng]
* [Codeforces - Alphabet Permutations](https://codeforces.com/problemset/problem/610/E)
* [Codeforces - Eyes Closed](https://codeforces.com/problemset/problem/895/E)
* [Codeforces - Kefa and Watch](https://codeforces.com/problemset/problem/580/E)
* [Codeforces - A Simple Task](https://codeforces.com/problemset/problem/558/E)
* [Codeforces - SUM and REPLACE](https://codeforces.com/problemset/problem/920/F)
* [Codeforces - XOR on Segment](https://codeforces.com/problemset/problem/242/E) [Lan truyền lười biếng]
* [Codeforces - Please, another Queries on Array?](https://codeforces.com/problemset/problem/1114/F) [Lan truyền lười biếng]
* [COCI - Deda](https://oj.uz/problem/view/COCI17_deda) [Phần tử cuối cùng nhỏ hơn hoặc bằng x / Tìm kiếm nhị phân]
* [Codeforces - The Untended Antiquity](https://codeforces.com/problemset/problem/869/E) [2D]
* [CSES - Hotel Queries](https://cses.fi/problemset/task/1143)
* [CSES - Polynomial Queries](https://cses.fi/problemset/task/1736)
* [CSES - Range Updates and Sums](https://cses.fi/problemset/task/1735)
