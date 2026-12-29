---
tags:
  - Original
---

# Tìm kiếm nhị phân { #binary-search }

**Tìm kiếm nhị phân** là một phương pháp cho phép tìm một đối tượng nhanh hơn bằng cách chia đôi khoảng tìm kiếm. Ứng dụng phổ biến nhất của nó là tìm giá trị trong các mảng đã sắp xếp, tuy nhiên ý tưởng chia đôi còn đóng vai trò quan trọng trong nhiều bài toán điển hình khác.

## Tìm kiếm trong mảng đã sắp xếp { #search-in-sorted-arrays }

Bài toán điển hình nhất dẫn đến tìm kiếm nhị phân như sau. Cho một mảng đã sắp xếp $A_0 \leq A_1 \leq \dots \leq A_{n-1}$, hãy kiểm tra xem $k$ có xuất hiện trong dãy hay không. Cách giải đơn giản nhất là kiểm tra từng phần tử một và so sánh với $k$ (một phép tìm kiếm tuyến tính). Cách này chạy trong $O(n)$, nhưng không tận dụng được việc mảng đã sắp xếp.

<center>
<img src="https://upload.wikimedia.org/wikipedia/commons/8/83/Binary_Search_Depiction.svg" width="800px">
<br>
<i>Tìm kiếm nhị phân giá trị $7$ trong một mảng</i>.
<br>
<i><a href="https://commons.wikimedia.org/wiki/File:Binary_Search_Depiction.svg">Hình ảnh</a> của <a href="https://commons.wikimedia.org/wiki/User:AlwaysAngry">AlwaysAngry</a> được phát hành theo giấy phép <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.en">CC BY-SA 4.0</a></i>.
</center>

Giờ giả sử ta biết hai chỉ số $L < R$ sao cho $A_L \leq k \leq A_R$. Vì mảng đã sắp xếp, ta suy ra được $k$ hoặc xuất hiện trong các phần tử $A_L, A_{L+1}, \dots, A_R$, hoặc không xuất hiện trong mảng. Nếu ta chọn một chỉ số bất kỳ $M$ sao cho $L < M < R$ và kiểm tra xem $k$ nhỏ hơn hay lớn hơn $A_M$. Ta có hai trường hợp có thể:

1. $A_L \leq k \leq A_M$. Trong trường hợp này, ta thu nhỏ bài toán từ $[L, R]$ còn $[L, M]$;
1. $A_M \leq k \leq A_R$. Trong trường hợp này, ta thu nhỏ bài toán từ $[L, R]$ còn $[M, R]$.

Khi không thể chọn $M$, tức là khi $R = L + 1$, ta so sánh trực tiếp $k$ với $A_L$ và $A_R$. Nếu không, ta muốn chọn $M$ sao cho nó thu nhỏ đoạn đang xét xuống còn một phần tử nhanh nhất có thể _trong trường hợp xấu nhất_.

Vì trong trường hợp xấu nhất ta luôn thu nhỏ về đoạn lớn hơn trong hai đoạn $[L, M]$ và $[M, R]$. Như vậy, trong kịch bản xấu nhất, phép thu nhỏ sẽ đưa độ dài từ $R-L$ xuống $\max(M-L, R-M)$. Để cực tiểu hóa giá trị này, ta nên chọn $M \approx \frac{L+R}{2}$, khi đó

$$
M-L \approx \frac{R-L}{2} \approx R-M.
$$

Nói cách khác, xét theo trường hợp xấu nhất thì luôn chọn $M$ ở giữa $[L, R]$ và chia đôi là tối ưu. Như vậy, đoạn đang xét giảm một nửa sau mỗi bước cho đến khi còn kích thước $1$. Vậy nếu quá trình cần $h$ bước, cuối cùng nó đưa hiệu giữa $R$ và $L$ từ $R-L$ xuống $\frac{R-L}{2^h} \approx 1$, cho ta phương trình $2^h \approx R-L$.

Lấy $\log_2$ hai vế, ta được $h \approx \log_2(R-L) \in O(\log n)$.

Số bước logarith tốt hơn hẳn so với tìm kiếm tuyến tính. Ví dụ, với $n \approx 2^{20} \approx 10^6$, tìm kiếm tuyến tính cần khoảng một triệu phép toán, còn tìm kiếm nhị phân chỉ cần khoảng $20$ phép.

### Cận dưới và cận trên { #lower-bound-and-upper-bound }

Thường thì tiện hơn nếu ta tìm vị trí của phần tử đầu tiên lớn hơn hoặc bằng $k$ (gọi là cận dưới của $k$ trong mảng) hoặc vị trí của phần tử đầu tiên lớn hơn $k$ (gọi là cận trên của $k$), thay vì vị trí chính xác của phần tử.

Cùng nhau, cận dưới và cận trên tạo ra một nửa khoảng (có thể rỗng) gồm các phần tử của mảng bằng $k$. Để kiểm tra $k$ có trong mảng hay không, chỉ cần tìm cận dưới của nó và kiểm tra phần tử tương ứng có bằng $k$ không.

### Cài đặt { #implementation }

Phần giải thích trên mới chỉ phác thảo thuật toán. Để cài đặt, ta cần chính xác hơn.

Ta sẽ duy trì một cặp $L < R$ sao cho $A_L \leq k < A_R$. Nghĩa là khoảng tìm kiếm đang xét là $[L, R)$. Ta dùng nửa khoảng ở đây thay vì đoạn $[L, R]$ vì hóa ra nó đỡ phải xử lý các trường hợp biên hơn.

Khi $R = L+1$, từ các định nghĩa trên ta suy ra $R$ là cận trên của $k$. Tiện lợi là khởi tạo $R$ bằng chỉ số vượt quá cuối mảng, tức $R=n$, và $L$ bằng chỉ số trước phần tử đầu tiên, tức $L=-1$. Điều này ổn miễn là thuật toán không bao giờ truy cập trực tiếp $A_L$ và $A_R$, mà coi chúng một cách hình thức là $A_L = -\infty$ và $A_R = +\infty$.

Cuối cùng, để cụ thể về giá trị $M$ ta chọn, ta sẽ dùng $M = \lfloor \frac{L+R}{2} \rfloor$.

Khi đó cài đặt có thể trông như sau:

```cpp
... // một mảng đã sắp xếp được lưu dưới dạng a[0], a[1], ..., a[n-1]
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

Trong quá trình chạy thuật toán, ta không bao giờ truy cập $A_L$ lẫn $A_R$, vì $L < M < R$. Cuối cùng, $L$ sẽ là chỉ số của phần tử cuối cùng không lớn hơn $k$ (hoặc $-1$ nếu không có phần tử nào như vậy), và $R$ sẽ là chỉ số của phần tử đầu tiên lớn hơn $k$ (hoặc $n$ nếu không có phần tử nào như vậy).

**Lưu ý.** Tính `m` bằng `m = (r + l) / 2` có thể gây tràn số nếu `l` và `r` là hai số nguyên dương, và lỗi này tồn tại khoảng 9 năm trong JDK như mô tả trong [bài blog](https://ai.googleblog.com/2006/06/extra-extra-read-all-about-it-nearly.html). Một số cách khác gồm viết `m = l + (r - l) / 2`, cách này luôn đúng với `l` và `r` nguyên dương, nhưng vẫn có thể tràn nếu `l` là số âm. Nếu bạn dùng C++20, nó cung cấp một cách khác dưới dạng `m = std::midpoint(l, r)` luôn cho kết quả đúng.

## Tìm kiếm theo vị từ tùy ý { #search-on-arbitrary-predicate }

Cho $f : \{0,1,\dots, n-1\} \to \{0, 1\}$ là một hàm boolean xác định trên $0,1,\dots,n-1$ và tăng đơn điệu, tức là

$$
f(0) \leq f(1) \leq \dots \leq f(n-1).
$$

Tìm kiếm nhị phân, theo cách mô tả ở trên, tìm sự phân chia mảng theo vị từ $f(M)$, vốn giữ giá trị boolean của biểu thức $k < A_M$.
Ta có thể dùng một vị từ đơn điệu tùy ý thay cho $k < A_M$. Điều này đặc biệt hữu ích khi việc tính $f(k)$ tốn quá nhiều thời gian để thực sự tính nó cho mọi giá trị có thể.
Nói cách khác, tìm kiếm nhị phân tìm chỉ số duy nhất $L$ sao cho $f(L) = 0$ và $f(R)=f(L+1)=1$ nếu tồn tại _điểm chuyển_ như vậy, hoặc cho ta $L = n-1$ nếu $f(0) = \dots = f(n-1) = 0$ và $L = -1$ nếu $f(0) = \dots = f(n-1) = 1$.

Chứng minh tính đúng khi giả sử tồn tại điểm chuyển, tức $f(0)=0$ và $f(n-1)=1$: Cài đặt duy trì _bất biến vòng lặp_ $f(l)=0, f(r)=1$. Khi $r - l > 1$, cách chọn $m$ đảm bảo $r-l$ luôn giảm. Vòng lặp kết thúc khi $r - l = 1$, cho ta điểm chuyển mong muốn.

```cpp
... // f(i) là một hàm boolean sao cho f(0) <= ... <= f(n-1)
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

### Tìm kiếm nhị phân trên đáp án { #binary-search-on-the-answer }

Tình huống này thường xảy ra khi ta được yêu cầu tính một giá trị nào đó, nhưng chỉ có thể kiểm tra xem giá trị đó có ít nhất là $i$ hay không. Ví dụ, cho một mảng $a_1,\dots,a_n$ và yêu cầu tìm giá trị trung bình làm tròn xuống lớn nhất

$$
\left \lfloor \frac{a_l + a_{l+1} + \dots + a_r}{r-l+1} \right\rfloor
$$

trên tất cả các cặp $l,r$ có thể có sao cho $r-l \geq x$. Một trong những cách đơn giản để giải bài này là kiểm tra xem đáp án có ít nhất là $\lambda$ hay không, tức là có tồn tại cặp $l, r$ thỏa mãn:

$$
\frac{a_l + a_{l+1} + \dots + a_r}{r-l+1} \geq \lambda.
$$

Tương đương, nó được viết lại thành

$$
(a_l - \lambda) + (a_{l+1} - \lambda) + \dots + (a_r - \lambda) \geq 0,
$$

vậy bây giờ ta cần kiểm tra có tồn tại một đoạn con của mảng mới $a_i - \lambda$ có độ dài ít nhất $x+1$ và tổng không âm hay không, việc này làm được bằng một số phép tính tổng tiền tố.

## Tìm kiếm liên tục { #continuous-search }

Cho $f : \mathbb R \to \mathbb R$ là một hàm thực liên tục trên đoạn $[L, R]$.

Không mất tính tổng quát, giả sử $f(L) \leq f(R)$. Từ [định lý giá trị trung gian](https://en.wikipedia.org/wiki/Intermediate_value_theorem) suy ra rằng với mọi $y \in [f(L), f(R)]$ tồn tại $x \in [L, R]$ sao cho $f(x) = y$. Lưu ý rằng, khác với các đoạn trước, hàm _không_ bắt buộc phải đơn điệu.

Giá trị $x$ có thể được xấp xỉ sai số $\pm\delta$ trong thời gian $O\left(\log \frac{R-L}{\delta}\right)$ với mọi giá trị $\delta$ cụ thể. Ý tưởng về cơ bản vẫn vậy: nếu ta lấy $M \in (L, R)$ thì có thể thu hẹp khoảng tìm kiếm về $[L, M]$ hoặc $[M, R]$ tùy theo $f(M)$ lớn hơn hay nhỏ hơn $y$. Một ví dụ thường gặp là tìm nghiệm của các đa thức bậc lẻ.

Ví dụ, cho $f(x)=x^3 + ax^2 + bx + c$. Khi đó $f(L) \to -\infty$ và $f(R) \to +\infty$ khi $L \to -\infty$ và $R \to +\infty$. Nghĩa là luôn có thể tìm $L$ đủ nhỏ và $R$ đủ lớn sao cho $f(L) < 0$ và $f(R) > 0$. Sau đó, có thể dùng tìm kiếm nhị phân để tìm một khoảng chứa $x$ nhỏ tùy ý sao cho $f(x)=0$.

## Tìm kiếm bằng lũy thừa của 2 { #search-with-powers-of-2 }

Một cách đáng chú ý khác để thực hiện tìm kiếm nhị phân là, thay vì duy trì một đoạn đang xét, ta duy trì con trỏ hiện tại $i$ và lũy thừa hiện tại $k$. Con trỏ bắt đầu tại $i=L$, rồi ở mỗi vòng lặp ta kiểm tra vị từ tại điểm $i+2^k$. Nếu vị từ vẫn là $0$, con trỏ tiến từ $i$ đến $i+2^k$, nếu không nó giữ nguyên, sau đó lũy thừa $k$ giảm đi $1$.

Mô hình này được dùng rộng rãi trong các bài toán về cây, chẳng hạn tìm tổ tiên chung gần nhất của hai đỉnh hoặc tìm một tổ tiên của một đỉnh cụ thể có độ cao nhất định. Nó cũng có thể được thích nghi để ví dụ tìm phần tử khác 0 thứ $k$ trong cây Fenwick.

## Tìm kiếm nhị phân song song { #parallel-binary-search }

Khi ta đối mặt với nhiều truy vấn mà mỗi truy vấn đều có thể giải bằng tìm kiếm nhị phân, đôi khi giải từng cái một sẽ quá chậm. Tìm kiếm nhị phân song song (Parallel Binary Search) là kỹ thuật cho phép giải tất cả các truy vấn đó đồng thời, thường mang lại cải thiện hiệu năng đáng kể. Ý tưởng chính là thực hiện tìm kiếm nhị phân cho mọi truy vấn cùng một lúc (song song), từng bước một. Điều này đặc biệt hiệu quả khi hàm kiểm tra của tìm kiếm nhị phân tốn kém và có thể được tối ưu bằng cách xử lý truy vấn theo lô.

Xét tình huống ta có $Q$ truy vấn, và với mỗi truy vấn $q$, ta cần tìm giá trị nhỏ nhất $x$ thỏa mãn một điều kiện $P(q, x)$. Nếu $P(q, x)$ đơn điệu theo $x$, ta có thể dùng tìm kiếm nhị phân cho mỗi truy vấn. Điều này cho độ phức tạp tổng $O(Q \cdot \log(range) \cdot T_{check})$, trong đó $T_{check}$ là thời gian đánh giá $P(q, x)$.

Tìm kiếm nhị phân song song tối ưu điều này bằng cách đổi thứ tự thao tác. Thay vì xử lý từng truy vấn độc lập, ta xử lý tất cả truy vấn đồng thời, từng bước một. Trong mỗi bước của tìm kiếm nhị phân, ta tính các điểm giữa $m_i$ cho tất cả truy vấn và nhóm các truy vấn theo điểm giữa của chúng. Điều này đặc biệt mạnh nếu hàm kiểm tra $P(q, x)$ có cấu trúc cho phép gom lô hoặc cập nhật hiệu quả.

Cụ thể, lợi ích hiệu năng lớn đến từ hai tình huống:

1. **Gom lô các phép kiểm tra tốn kém:** Nếu nhiều truy vấn cần kiểm tra cùng một giá trị $m$ trong một bước, ta chỉ cần thực hiện phần tốn kém của phép kiểm tra một lần và dùng lại kết quả.
2. **Các phép kiểm tra cập nhật hiệu quả:** Thường thì phép kiểm tra cho giá trị $m$ (ví dụ, "xử lý $m$ sự kiện đầu tiên") có thể thực hiện nhanh hơn nhiều nếu ta đã tính trạng thái cho $m-1$. Bằng cách xử lý các giá trị kiểm tra $m$ theo thứ tự tăng dần, ta có thể cập nhật trạng thái từ lần kiểm tra này sang lần kiểm tra tiếp theo, thay vì tính lại từ đầu mỗi lần. Đây là một mô hình rất phổ biến trong các bài toán liên quan đến thời gian hoặc một chuỗi cập nhật.

Việc xử lý "ngoại tuyến" (offline) các truy vấn này, khi ta gom tất cả truy vấn và trả lời chúng cùng nhau theo cách thuận tiện cho cấu trúc dữ liệu, chính là ý tưởng cốt lõi của tìm kiếm nhị phân song song.

### Cài đặt { #implementation_1 }

Hãy tưởng tượng ta muốn trả lời $Z$ truy vấn về chỉ số của giá trị lớn nhất nhỏ hơn hoặc bằng một giá trị $X_i$ nào đó (với $i=1,2,\ldots,Z$) trong một mảng $A$ đã sắp xếp, đánh chỉ số từ 0. Đương nhiên, mỗi truy vấn đều có thể trả lời bằng tìm kiếm nhị phân.

Cụ thể, xét mảng sau $A = [1,3,5,7,9,9,13,15]$
với các truy vấn: $X = [8,11,4,5]$. Ta có thể dùng tìm kiếm nhị phân cho từng truy vấn lần lượt.

| Truy vấn    |                            \( X_1 = 8 \)                             |                            \( X_2 = 11 \)                            |                            \( X_3 = 4 \)                             |                            \( X_4 = 5 \)                             |
| ---------- | :------------------------------------------------------------------: | :------------------------------------------------------------------: | :------------------------------------------------------------------: | :------------------------------------------------------------------: |
| **Bước 1** | Trả lời trong \([0,8)\) <br> Kiểm tra \( A_4 \) <br> \( X_1 < A_4 = 9 \)   | Trả lời trong \([0,8)\) <br> Kiểm tra \( A_4 \) <br> \( X_2 \geq A_4 = 9 \) | Trả lời trong \([0,8)\) <br> Kiểm tra \( A_4 \) <br> \( X_3 < A_4 = 9 \)   | Trả lời trong \([0,8)\) <br> Kiểm tra \( A_4 \) <br> \( X_4 < A_4 = 9 \)   |
| **Bước 2** | Trả lời trong \([0,4)\) <br> Kiểm tra \( A_2 \) <br> \( X_1 \geq A_2 = 5 \) | Trả lời trong \([4,8)\) <br> Kiểm tra \( A_6 \) <br> \( X_2 < A_6 = 13 \)  | Trả lời trong \([0,4)\) <br> Kiểm tra \( A_2 \) <br> \( X_3 < A_2 = 5 \)   | Trả lời trong \([0,4)\) <br> Kiểm tra \( A_2 \) <br> \( X_4 \geq A_2 = 5 \) |
| **Bước 3** | Trả lời trong \([2,4)\) <br> Kiểm tra \( A_3 \) <br> \( X_1 \geq A_3 = 7 \) | Trả lời trong \([4,6)\) <br> Kiểm tra \( A_5 \) <br> \( X_2 \geq A_5 = 9 \) | Trả lời trong \([0,2)\) <br> Kiểm tra \( A_1 \) <br> \( X_3 \geq A_1 = 3 \) | Trả lời trong \([2,4)\) <br> Kiểm tra \( A_3 \) <br> \( X_4 < A_3 = 7 \)   |
| **Bước 4** |               Trả lời trong \([3,4)\) <br> chỉ số = 3               |               Trả lời trong \([5,6)\) <br> chỉ số = 5               |               Trả lời trong \([1,2)\) <br> chỉ số = 1               |               Trả lời trong \([2,3)\) <br> chỉ số = 2               |

Ta thường xử lý bảng này theo cột (truy vấn), nhưng hãy chú ý rằng trong mỗi hàng ta thường truy cập lặp lại một số giá trị của mảng. Để hạn chế việc truy cập các giá trị này, ta có thể xử lý bảng theo hàng (bước). Điều này không tạo ra khác biệt lớn trong bài ví dụ nhỏ của ta (vì ta có thể truy cập mọi phần tử trong $O(1)$), nhưng trong các bài toán phức tạp hơn, nơi việc tính các giá trị này tốn kém hơn, nó có thể là điều cần thiết để giải các bài toán đó một cách hiệu quả. Hơn nữa, lưu ý rằng ta có thể tùy ý chọn thứ tự trả lời các câu hỏi trong một hàng. Hãy xem mã cài đặt cách tiếp cận này.

```{.cpp file=parallel_binary_search}
// Tính chỉ số của giá trị lớn nhất trong mảng đã sắp xếp A nhỏ hơn hoặc bằng X_i với mọi i.
vector<int> parallel_binary_search(vector<int>& A, vector<int>& X) {
    int N = A.size();
    int Z = X.size();
    vector<int> l(Z, -1), r(Z, N);

    for (int step = 1; step <= ceil(log2(N + 1)); ++step) {
        // Vector của các vector để lưu chỉ số truy vấn cho mỗi điểm giữa.
        vector<vector<int>> m_to_queries(N);

        // Nhóm các truy vấn theo điểm giữa của chúng.
        for (int i = 0; i < Z; ++i) {
            if (l[i] < r[i] - 1) {
                int m = l[i] + (r[i] - l[i]) / 2;
                m_to_queries[m].push_back(i);
            }
        }

        // Xử lý từng nhóm truy vấn.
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

??? note "Ví dụ lời giải: Meteors"

    Một bài toán khá nổi tiếng dùng phương pháp này là "Meteors", và được liệt kê trong phần bài tập. Cho $N$ quốc gia, và với mỗi quốc gia, một số lượng thiên thạch mục tiêu cần thu thập. Ta cũng được cho một chuỗi $K$ trận mưa sao băng, mỗi trận ảnh hưởng đến một dải quốc gia. Mục tiêu là tìm, với mỗi quốc gia, thời điểm sớm nhất (tức là trận mưa sao băng nào) họ đạt mục tiêu.

    Với một quốc gia đơn lẻ, ta có thể tìm kiếm nhị phân đáp án từ $1$ đến $K$. Phép kiểm tra cho một thời điểm $t$ cho trước sẽ gồm việc cộng dồn số thiên thạch từ $t$ trận mưa đầu tiên cho quốc gia đó. Một phép kiểm tra trực tiếp mất $O(t)$ thời gian, dẫn đến độ phức tạp tổng $O(K \log K)$ cho một quốc gia, và $O(N \cdot K \log K)$ cho tất cả, quá chậm.

    Với tìm kiếm nhị phân song song, ta tìm đáp án cho cả $N$ quốc gia cùng một lúc. Trong mỗi bước trong số $O(\log K)$ bước, ta có một tập các giá trị kiểm tra $t_i$ cho các quốc gia. Ta có thể xử lý các $t_i$ này theo thứ tự tăng dần. Để thực hiện phép kiểm tra cho thời điểm $t$, ta có thể dùng một cấu trúc dữ liệu như cây Fenwick hoặc cây phân đoạn để duy trì số lượng thiên thạch cho tất cả các quốc gia. Khi chuyển từ kiểm tra thời điểm $t_i$ sang $t_{i+1}$, ta chỉ cần thêm ảnh hưởng của các trận mưa từ $t_i+1$ đến $t_{i+1}$ vào cấu trúc dữ liệu. Cách "cập nhật" này nhanh hơn nhiều so với tính lại từ đầu. Độ phức tạp tổng trở thành $O((N+K)\log N \log K)$.

## Bài tập { #practice-problems }

### Tìm kiếm nhị phân { #binary-search_1 }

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

### Tìm kiếm nhị phân song song { #parallel-binary-search_1 }

- [Szkopul - Meteors](https://szkopul.edu.pl/problemset/problem/7JrCYZ7LhEK4nBR5zbAXpcmM/site/?key=statement)
- [AtCoder - Stamp Rally](https://atcoder.jp/contests/agc002/tasks/agc002_d)
