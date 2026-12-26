---
tags:
  - Original
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/num_methods/binary_search.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Tìm kiếm nhị phân

**Tìm kiếm nhị phân** là một phương pháp cho phép tìm kiếm nhanh hơn một đối tượng nào đó bằng cách chia khoảng tìm kiếm thành hai. Ứng dụng phổ biến nhất của nó là tìm kiếm giá trị trong mảng đã sắp xếp, tuy nhiên ý tưởng chia đôi rất then chốt trong nhiều bài toán điển hình khác.

## Tìm kiếm trong mảng đã sắp xếp

Bài toán điển hình nhất dẫn đến tìm kiếm nhị phân như sau. Cho một mảng đã sắp xếp $A_0 \leq A_1 \leq \dots \leq A_{n-1}`, hãy kiểm tra xem $k` có xuất hiện trong dãy hay không. Lời giải đơn giản nhất là kiểm tra từng phần tử một và so sánh với $k` (được gọi là tìm kiếm tuyến tính). Cách tiếp cận này chạy trong $O(n)`, nhưng không tận dụng việc mảng đã sắp xếp.

<center>
<img src="https://upload.wikimedia.org/wikipedia/commons/8/83/Binary_Search_Depiction.svg" width="800px">
<br>
<i>Tìm kiếm nhị phân giá trị $7` trong một mảng</i>.
<br>
<i><a href="https://commons.wikimedia.org/wiki/File:Binary_Search_Depiction.svg">Hình ảnh</a> bởi <a href="https://commons.wikimedia.org/wiki/User:AlwaysAngry">AlwaysAngry</a> được phân phối theo giấy phép <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.en">CC BY-SA 4.0</a></i>.
</center>

Bây giờ giả sử ta biết hai chỉ số $L < R` sao cho $A_L \leq k \leq A_R`. Vì mảng đã sắp xếp, ta có thể suy ra rằng $k` hoặc xuất hiện trong $A_L, A_{L+1}, \dots, A_R` hoặc không xuất hiện trong mảng. Nếu ta chọn một chỉ số tùy ý $M` sao cho $L < M < R` và kiểm tra xem $k` nhỏ hơn hay lớn hơn $A_M`. Ta có hai trường hợp có thể:

1. $A_L \leq k \leq A_M`. Trong trường hợp này, ta quy bài toán từ $[L, R]` về $[L, M]`;
1. $A_M \leq k \leq A_R`. Trong trường hợp này, ta quy bài toán từ $[L, R]` về $[M, R]`.

Khi không thể chọn $M`, tức khi $R = L + 1`, ta so sánh trực tiếp $k` với $A_L` và $A_R`. Ngược lại ta muốn chọn $M` sao cho nó thu hẹp đoạn hoạt động xuống một phần tử duy nhất nhanh nhất có thể _trong trường hợp xấu nhất_.

Vì trong trường hợp xấu nhất ta sẽ luôn thu về đoạn lớn hơn trong $[L, M]` và $[M, R]`. Như vậy, trong kịch bản xấu nhất, phép thu hẹp sẽ từ $R-L` về $\max(M-L, R-M)`. Để tối thiểu hóa giá trị này, ta nên chọn $M \approx \frac{L+R}{2}`, khi đó

$$
M-L \approx \frac{R-L}{2} \approx R-M.
$$

Nói cách khác, từ góc độ trường hợp xấu nhất, tối ưu là luôn chọn $M` ở giữa $[L, R]` và chia đôi nó. Vậy, đoạn hoạt động giảm nửa ở mỗi bước cho đến khi nó có kích thước $1`. Nếu quá trình cần $h` bước, cuối cùng nó giảm hiệu giữa $R` và $L` từ $R-L` xuống $\frac{R-L}{2^h} \approx 1`, cho ta phương trình $2^h \approx R-L`.

Lấy $\log_2` trên cả hai vế, ta được $h \approx \log_2(R-L) \in O(\log n)`.

Số bước logarit tốt hơn hẳn so với tìm kiếm tuyến tính. Ví dụ, với $n \approx 2^{20} \approx 10^6` bạn cần thực hiện khoảng một triệu phép toán cho tìm kiếm tuyến tính, nhưng chỉ khoảng $20` phép toán với tìm kiếm nhị phân.

### Cận dưới và cận trên

Thường tiện lợi hơn khi tìm vị trí của phần tử đầu tiên lớn hơn hoặc bằng $k` (gọi là cận dưới của $k` trong mảng) hoặc vị trí của phần tử đầu tiên lớn hơn $k` (gọi là cận trên của $k`) thay vì vị trí chính xác của phần tử.

Cùng nhau, cận dưới và cận trên tạo thành một nửa khoảng có thể rỗng của các phần tử mảng bằng $k`. Để kiểm tra $k` có trong mảng hay không, chỉ cần tìm cận dưới của nó và kiểm tra phần tử tương ứng có bằng $k` không.

### Cài đặt

Giải thích trên cung cấp một mô tả thô của thuật toán. Đối với chi tiết cài đặt, ta cần chính xác hơn.

Ta sẽ duy trì một cặp $L < R` sao cho $A_L \leq k < A_R`. Nghĩa là khoảng tìm kiếm hoạt động là $[L, R)`. Ta dùng nửa khoảng ở đây thay vì đoạn $[L, R]` vì nó hóa ra đòi hỏi ít xử lý trường hợp biên hơn.

Khi $R = L+1`, ta có thể suy ra từ các định nghĩa trên rằng $R` là cận trên của $k`. Tiện lợi khi khởi tạo $R` với chỉ số quá cuối, tức $R=n` và $L` với chỉ số trước đầu, tức $L=-1`. Điều này ổn miễn là ta không bao giờ đánh giá $A_L` và $A_R` trực tiếp trong thuật toán, về hình thức coi nó là $A_L = -\infty` và $A_R = +\infty`.

Cuối cùng, để cụ thể về giá trị $M` ta chọn, ta sẽ dùng $M = \lfloor \frac{L+R}{2} \rfloor`.

Khi đó cài đặt có thể như sau:

```cpp
... // a sorted array is stored as a[0], a[1], ..., a[n-1]
int l = -1, r = n;
while (r - l > 1) {
    int m = (l + r) / 2;
    if (k < a[m]) {
        r = m; // a[l] <= k < a[m] <= a[r]
    } else {
        l = m; // a[l] <= a[m] <= k < a[r]
    }
}
```

Trong quá trình chạy thuật toán, ta không bao giờ đánh giá $A_L` lẫn $A_R`, vì $L < M < R`. Cuối cùng, $L` sẽ là chỉ số của phần tử cuối cùng không lớn hơn $k` (hoặc $-1` nếu không có phần tử nào) và $R` sẽ là chỉ số của phần tử đầu tiên lớn hơn $k` (hoặc $n` nếu không có phần tử nào).

**Lưu ý.** Tính `m` là `m = (r + l) / 2` có thể gây tràn số nếu `l` và `r` là hai số nguyên dương, và lỗi này tồn tại khoảng 9 năm trong JDK như mô tả trong [bài blog](https://ai.googleblog.com/2006/06/extra-extra-read-all-about-it-nearly.html). Một số cách khác bao gồm viết `m = l + (r - l) / 2` luôn đúng với `l` và `r` nguyên dương, nhưng vẫn có thể tràn nếu `l` là số âm. Nếu bạn dùng C++20, nó cung cấp lời giải thay thế dưới dạng `m = std::midpoint(l, r)` luôn đúng.

## Tìm kiếm trên vị từ tùy ý

Gọi $f : \{0,1,\dots, n-1\} \to \{0, 1\}` là một hàm boolean định nghĩa trên $0,1,\dots,n-1` sao cho nó tăng đơn điệu, tức

$$
f(0) \leq f(1) \leq \dots \leq f(n-1).
$$

Tìm kiếm nhị phân, theo cách mô tả ở trên, tìm phân hoạch của mảng theo vị từ $f(M)`, giữ giá trị boolean của biểu thức $k < A_M`. Có thể dùng vị từ đơn điệu tùy ý thay cho $k < A_M`. Nó đặc biệt hữu ích khi việc tính $f(k)` tốn quá nhiều thời gian để thực sự tính cho mọi giá trị có thể.
Nói cách khác, tìm kiếm nhị phân tìm chỉ số duy nhất $L` sao cho $f(L) = 0` và $f(R)=f(L+1)=1` nếu tồn tại _điểm chuyển_ như vậy, hoặc cho ta $L = n-1` nếu $f(0) = \dots = f(n-1) = 0` hoặc $L = -1` nếu $f(0) = \dots = f(n-1) = 1`.

Chứng minh tính đúng đắn giả sử tồn tại điểm chuyển, tức $f(0)=0` và $f(n-1)=1`: Cài đặt duy trì _bất biến vòng lặp_ $f(l)=0, f(r)=1`. Khi $r - l > 1`, việc chọn $m` đảm bảo $r-l` luôn giảm. Vòng lặp kết thúc khi $r - l = 1`, cho ta điểm chuyển mong muốn.

```cpp
... // f(i) is a boolean function such that f(0) <= ... <= f(n-1)
int l = -1, r = n;
while (r - l > 1) {
    int m = (l + r) / 2;
    if (f(m)) {
        r = m; // 0 = f(l) < f(m) = 1
    } else {
        l = m; // 0 = f(m) < f(r) = 1
    }
}
```

### Tìm kiếm nhị phân trên đáp án

Tình huống như vậy thường xảy ra khi ta được yêu cầu tính một giá trị nào đó, nhưng chỉ có khả năng kiểm tra xem giá trị này có ít nhất $i` hay không. Ví dụ, bạn được cho một mảng $a_1,\dots,a_n` và được yêu cầu tìm tổng trung bình sàn cực đại

$$
\left \lfloor \frac{a_l + a_{l+1} + \dots + a_r}{r-l+1} \right\rfloor
$$

trên tất cả các cặp $l,r` có thể sao cho $r-l \geq x`. Một trong các cách đơn giản để giải bài toán này là kiểm tra xem đáp án có ít nhất $\lambda` không, tức có tồn tại cặp $l, r` sao cho điều sau đúng:

$$
\frac{a_l + a_{l+1} + \dots + a_r}{r-l+1} \geq \lambda.
$$

Tương đương, nó viết lại thành

$$
(a_l - \lambda) + (a_{l+1} - \lambda) + \dots + (a_r - \lambda) \geq 0,
$$

vậy bây giờ ta cần kiểm tra xem có tồn tại mảng con của mảng mới $a_i - \lambda` có độ dài ít nhất $x+1` với tổng không âm, điều này làm được với một số tổng tiền tố.

## Tìm kiếm liên tục

Gọi $f : \mathbb R \to \mathbb R` là một hàm giá trị thực liên tục trên đoạn $[L, R]`.

Không mất tính tổng quát, giả sử $f(L) \leq f(R)`. Từ [định lý giá trị trung gian](https://en.wikipedia.org/wiki/Intermediate_value_theorem) suy ra rằng với mọi $y \in [f(L), f(R)]` tồn tại $x \in [L, R]` sao cho $f(x) = y`. Lưu ý rằng, khác với các đoạn trước, hàm _không_ bắt buộc phải đơn điệu.

Giá trị $x` có thể được xấp xỉ đến $\pm\delta` trong thời gian $O\left(\log \frac{R-L}{\delta}\right)` cho bất kỳ giá trị $\delta` cụ thể nào. Ý tưởng về cơ bản giống nhau: nếu ta lấy $M \in (L, R)` thì ta sẽ có thể thu hẹp khoảng tìm kiếm về $[L, M]` hoặc $[M, R]` tùy thuộc $f(M)` lớn hơn hay nhỏ hơn $y`. Một ví dụ điển hình ở đây là tìm nghiệm của đa thức bậc lẻ.

Ví dụ, cho $f(x)=x^3 + ax^2 + bx + c`. Khi đó $f(L) \to -\infty` và $f(R) \to +\infty` với $L \to -\infty` và $R \to +\infty`. Nghĩa là luôn có thể tìm $L` đủ nhỏ và $R` đủ lớn sao cho $f(L) < 0` và $f(R) > 0`. Khi đó, có thể tìm bằng tìm kiếm nhị phân một khoảng nhỏ tùy ý chứa $x` sao cho $f(x)=0`.

## Tìm kiếm với lũy thừa của 2

Một cách đáng chú ý khác để làm tìm kiếm nhị phân là, thay vì duy trì một đoạn hoạt động, duy trì con trỏ hiện tại $i` và lũy thừa hiện tại $k`. Con trỏ bắt đầu ở $i=L` và sau đó ở mỗi lần lặp ta kiểm tra vị từ tại điểm $i+2^k`. Nếu vị từ vẫn là $0`, con trỏ được tiến từ $i` đến $i+2^k`, ngược lại nó giữ nguyên, rồi lũy thừa $k` giảm đi $1`.

Mô hình này được dùng rộng rãi trong các bài toán về cây, như tìm tổ tiên chung gần nhất của hai đỉnh hoặc tìm một tổ tiên của một đỉnh cụ thể có chiều cao nhất định. Nó cũng có thể được điều chỉnh để ví dụ tìm phần tử khác không thứ $k` trong cây Fenwick.

## Tìm kiếm nhị phân song song

Khi ta đối mặt với nhiều truy vấn mà mỗi truy vấn có thể giải bằng tìm kiếm nhị phân, đôi khi quá chậm khi giải chúng từng cái một. Tìm kiếm nhị phân song song là một kỹ thuật cho phép ta giải tất cả các truy vấn này đồng thời, thường mang lại cải thiện hiệu năng đáng kể. Ý tưởng chính là thực hiện tìm kiếm nhị phân cho tất cả các truy vấn cùng lúc (song song), từng bước một. Điều này đặc biệt hiệu quả khi hàm kiểm tra cho tìm kiếm nhị phân tốn kém và có thể tối ưu bằng cách xử lý các truy vấn theo lô.

Xét một kịch bản trong đó ta có $Q` truy vấn, và với mỗi truy vấn $q`, ta cần tìm giá trị nhỏ nhất $x` thỏa một điều kiện $P(q, x)` nào đó. Nếu $P(q, x)` đơn điệu trên $x`, ta có thể dùng tìm kiếm nhị phân cho mỗi truy vấn. Điều này sẽ cho tổng độ phức tạp $O(Q \cdot \log(range) \cdot T_{check})`, trong đó $T_{check}` là thời gian đánh giá $P(q, x)`.

Tìm kiếm nhị phân song song tối ưu điều này bằng cách đổi thứ tự các phép toán. Thay vì xử lý mỗi truy vấn độc lập, ta xử lý tất cả các truy vấn đồng thời, từng bước một. Ở mỗi bước của tìm kiếm nhị phân, ta tính các điểm giữa $m_i` cho tất cả các truy vấn và nhóm các truy vấn theo điểm giữa của chúng. Điều này đặc biệt mạnh nếu hàm kiểm tra $P(q, x)` có cấu trúc cho phép gom lô hoặc cập nhật hiệu quả.

Cụ thể, lợi ích hiệu năng lớn đến từ hai kịch bản:

1. **Gom lô các phép kiểm tra tốn kém:** Nếu nhiều truy vấn cần kiểm tra cùng giá trị $m` trong một bước cho trước, ta có thể thực hiện phần tốn kém của phép kiểm tra chỉ một lần và tái sử dụng kết quả.
2. **Các phép kiểm tra cập nhật hiệu quả:** Thường xuyên, phép kiểm tra cho một giá trị $m` (ví dụ, "xử lý $m` sự kiện đầu") có thể thực hiện nhanh hơn nhiều nếu ta đã tính trạng thái cho $m-1`. Bằng cách xử lý các giá trị kiểm tra $m` theo thứ tự tăng dần, ta có thể cập nhật trạng thái từ phép kiểm tra này sang phép tiếp theo, thay vì tính lại từ đầu mỗi lần. Đây là một mô hình rất phổ biến trong các bài toán liên quan đến thời gian hoặc một dãy cập nhật.

Việc xử lý các truy vấn "ngoại tuyến" này, nơi ta thu thập tất cả các truy vấn và trả lời chúng cùng nhau theo cách thuận tiện cho các cấu trúc dữ liệu của ta, là ý tưởng cốt lõi của tìm kiếm nhị phân song song.

### Cài đặt

Hãy tưởng tượng rằng ta muốn trả lời $Z` truy vấn về chỉ số của giá trị lớn nhất nhỏ hơn hoặc bằng một $X_i` nào đó (với $i=1,2,\ldots,Z`) trong một mảng đã sắp xếp đánh chỉ số từ 0 $A`. Đương nhiên, mỗi truy vấn có thể được trả lời bằng tìm kiếm nhị phân.

Cụ thể, hãy xét mảng sau $A = [1,3,5,7,9,9,13,15]`
với các truy vấn: $X = [8,11,4,5]`. Ta có thể dùng tìm kiếm nhị phân cho mỗi truy vấn tuần tự.

| Truy vấn   |                            \( X_1 = 8 \)                             |                            \( X_2 = 11 \)                            |                            \( X_3 = 4 \)                             |                            \( X_4 = 5 \)                             |
| ---------- | :------------------------------------------------------------------: | :------------------------------------------------------------------: | :------------------------------------------------------------------: | :------------------------------------------------------------------: |
| **Bước 1** |  Trả lời trong \([0,8)\) <br> Kiểm tra \( A_4 \) <br> \( X_1 < A_4 = 9 \)   | Trả lời trong \([0,8)\) <br> Kiểm tra \( A_4 \) <br> \( X_2 \geq A_4 = 9 \) |  Trả lời trong \([0,8)\) <br> Kiểm tra \( A_4 \) <br> \( X_3 < A_4 = 9 \)   |  Trả lời trong \([0,8)\) <br> Kiểm tra \( A_4 \) <br> \( X_4 < A_4 = 9 \)   |
| **Bước 2** | Trả lời trong \([0,4)\) <br> Kiểm tra \( A_2 \) <br> \( X_1 \geq A_2 = 5 \) |  Trả lời trong \([4,8)\) <br> Kiểm tra \( A_6 \) <br> \( X_2 < A_6 = 13 \)  |  Trả lời trong \([0,4)\) <br> Kiểm tra \( A_2 \) <br> \( X_3 < A_2 = 5 \)   | Trả lời trong \([0,4)\) <br> Kiểm tra \( A_2 \) <br> \( X_4 \geq A_2 = 5 \) |
| **Bước 3** | Trả lời trong \([2,4)\) <br> Kiểm tra \( A_3 \) <br> \( X_1 \geq A_3 = 7 \) | Trả lời trong \([4,6)\) <br> Kiểm tra \( A_5 \) <br> \( X_2 \geq A_5 = 9 \) | Trả lời trong \([0,2)\) <br> Kiểm tra \( A_1 \) <br> \( X_3 \geq A_1 = 3 \) |  Trả lời trong \([2,4)\) <br> Kiểm tra \( A_3 \) <br> \( X_4 < A_3 = 7 \)   |
| **Bước 4** |               Trả lời trong \([3,4)\) <br> \( index = 3 \)               |               Trả lời trong \([5,6)\) <br> \( index = 5 \)               |               Trả lời trong \([1,2)\) <br> \( index = 1 \)               |               Trả lời trong \([2,3)\) <br> \( index = 2 \)               |

Nhìn chung ta xử lý bảng này theo cột (các truy vấn), nhưng nhận thấy rằng ở mỗi hàng ta thường lặp lại truy cập vào một số giá trị của mảng. Để giới hạn truy cập vào các giá trị này, ta có thể xử lý bảng theo hàng (các bước). Điều này không tạo khác biệt lớn trong bài toán ví dụ nhỏ của ta (vì ta có thể truy cập tất cả các phần tử trong $O(1)\`), nhưng trong các bài toán phức tạp hơn, nơi tính các giá trị này phức tạp hơn, điều này có thể là thiết yếu để giải các bài toán đó hiệu quả. Hơn nữa, lưu ý rằng ta có thể tùy ý chọn thứ tự trả lời các câu hỏi trong một hàng đơn lẻ. Hãy xem mã cài đặt cách tiếp cận này.

```{.cpp file=parallel_binary_search}
// Computes the index of the largest value in a sorted array A less than or equal to X_i for all i.
vector<int> parallel_binary_search(vector<int>& A, vector<int>& X) {
    int N = A.size();
    int Z = X.size();
    vector<int> l(Z, -1), r(Z, N);

    for (int step = 1; step <= ceil(log2(N + 1)); ++step) {
        // A vector of vectors to store indices of queries for each middle point.
        vector<vector<int>> m_to_queries(N);

        // Group queries by their middle point.
        for (int i = 0; i < Z; ++i) {
            if (l[i] < r[i] - 1) {
                int m = l[i] + (r[i] - l[i]) / 2;
                m_to_queries[m].push_back(i);
            }
        }

        // Process each group of queries.
        for (int m = 0; m < N; ++m) {
            if (m_to_queries[m].empty()) {
                continue;
            }
            for (int query : m_to_queries[m]) {
                if (X[query] < A[m]) {
                    r[query] = m;
                } else {
                    l[query] = m;
                }
            }
        }
    }
    return l;
}
```

??? note "Lời giải ví dụ: Meteors"

    Một bài toán khá nổi tiếng dùng phương pháp này được gọi là "Meteors", và được liệt kê trong các bài tập. Ta được cho $N` quốc gia, và với mỗi quốc gia, một số lượng thiên thạch mục tiêu cần thu thập. Ta cũng được cho một dãy $K` trận mưa thiên thạch, mỗi trận ảnh hưởng đến một khoảng các quốc gia. Mục tiêu là tìm, cho mỗi quốc gia, thời điểm sớm nhất (tức trận mưa thiên thạch nào) họ đạt mục tiêu.

    Với một quốc gia đơn lẻ, ta có thể tìm kiếm nhị phân đáp án từ $1` đến $K`. Phép kiểm tra cho một thời điểm $t` cho trước sẽ liên quan đến việc cộng các thiên thạch từ $t` trận đầu cho quốc gia đó. Một phép kiểm tra ngây thơ mất $O(t)` thời gian, dẫn đến tổng độ phức tạp $O(K \log K)` cho một quốc gia, và $O(N \cdot K \log K)` cho tất cả, quá chậm.

    Với tìm kiếm nhị phân song song, ta tìm kiếm đáp án cho tất cả $N` quốc gia cùng lúc. Ở mỗi $O(\log K)` bước, ta có một tập các giá trị kiểm tra $t_i` cho các quốc gia. Ta có thể xử lý các $t_i` này theo thứ tự tăng dần. Để thực hiện kiểm tra cho thời điểm $t`, ta có thể dùng một cấu trúc dữ liệu như cây Fenwick hoặc cây phân đoạn để duy trì số lượng thiên thạch cho tất cả các quốc gia. Khi di chuyển từ kiểm tra thời điểm $t_i` sang $t_{i+1}`, ta chỉ cần thêm hiệu ứng của các trận từ $t_i+1` đến $t_{i+1}` vào cấu trúc dữ liệu. Cách tiếp cận "cập nhật" này nhanh hơn nhiều so với tính lại từ đầu. Tổng độ phức tạp trở thành $O((N+K)\log N \log K)`.

## Bài tập

### Tìm kiếm nhị phân

- [LeetCode - Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/)
- [LeetCode - Search Insert Position](https://leetcode.com/problems/search-insert-position/)
- [LeetCode - First Bad Version](https://leetcode.com/problems/first-bad-version/)
- [LeetCode - Valid Perfect Square](https://leetcode.com/problems/valid-perfect-square/)
- [LeetCode - Find Peak Element](https://leetcode.com/problems/find-peak-element/)
- [LeetCode - Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/)
- [LeetCode - Find Right Interval](https://leetcode.com/problems/find-right-interval/)
- [Codeforces - Interesting Drink](https://codeforces.com/problemset/problem/706/B/)
- [Codeforces - Magic Powder - 1](https://codeforces.com/problemset/problem/670/D1)
- [Codeforces - Another Problem on Strings](https://codeforces.com/problemset/problem/165/C)
- [Codeforces - Frodo and pillows](https://codeforces.com/problemset/problem/760/B)
- [Codeforces - GukiZ hates Boxes](https://codeforces.com/problemset/problem/551/C)
- [Codeforces - Enduring Exodus](https://codeforces.com/problemset/problem/645/C)
- [Codeforces - Chip 'n Dale Rescue Rangers](https://codeforces.com/problemset/problem/590/B)
- [Codeforces - Points on Line](https://codeforces.com/problemset/problem/251/A)

### Tìm kiếm nhị phân song song

- [Szkopul - Meteors](https://szkopul.edu.pl/problemset/problem/7JrCYZ7LhEK4nBR5zbAXpcmM/site/?key=statement)
- [AtCoder - Stamp Rally](https://atcoder.jp/contests/agc002/tasks/agc002_d)
