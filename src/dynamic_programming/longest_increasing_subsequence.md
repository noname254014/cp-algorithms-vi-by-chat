---
tags:
  - Translated
e_maxx_link: longest_increasing_subseq_log
---

# Dãy con tăng dài nhất { #longest-increasing-subsequence }

Cho một mảng gồm $n$ số: $a[0 \dots n-1]$.
Yêu cầu tìm dãy con tăng ngặt dài nhất của $a$.

Nói một cách hình thức, ta tìm dãy chỉ số dài nhất $i_1, \dots i_k$ sao cho

$$i_1 < i_2 < \dots < i_k,\quad
a[i_1] < a[i_2] < \dots < a[i_k]$$

Bài viết này trình bày nhiều thuật toán để giải bài toán trên.
Ta cũng sẽ bàn về một số bài toán khác có thể quy về bài toán này.

## Lời giải $O(n^2)$ bằng quy hoạch động { #solution-in-on2-with-dynamic-programming data-toc-label="Lời giải O(n^2) bằng quy hoạch động" }

Quy hoạch động là một kỹ thuật rất tổng quát, cho phép giải một lớp bài toán rất rộng.
Ở đây ta áp dụng kỹ thuật này cho bài toán cụ thể của mình.

Trước tiên ta chỉ tìm **độ dài** của dãy con tăng dài nhất, sau đó mới học cách khôi phục chính dãy con đó.

### Tìm độ dài { #finding-the-length }

Để làm việc này, ta định nghĩa mảng $d[0 \dots n-1]$, trong đó $d[i]$ là độ dài của dãy con tăng dài nhất kết thúc tại phần tử có chỉ số $i$.

!!! example "Ví dụ"

    $$\begin{array}{ll}
    a &= \{8, 3, 4, 6, 5, 2, 0, 7, 9, 1\} \\
    d &= \{1, 1, 2, 3, 3, 1, 1, 4, 5, 2\}
    \end{array}$$

    Dãy con tăng dài nhất kết thúc tại chỉ số 4 là $\{3, 4, 5\}$ với độ dài 3; dãy dài nhất kết thúc tại chỉ số 8 là $\{3, 4, 5, 7, 9\}$ hoặc $\{3, 4, 6, 7, 9\}$, đều có độ dài 5; còn dãy dài nhất kết thúc tại chỉ số 9 là $\{0, 1\}$ với độ dài 2.

Ta sẽ tính mảng này lần lượt: trước tiên là $d[0]$, rồi $d[1]$, và cứ thế.
Sau khi tính xong mảng này, đáp án của bài toán là giá trị lớn nhất trong mảng $d[]$.

Giả sử chỉ số đang xét là $i$.
Tức là ta muốn tính giá trị $d[i]$, còn mọi giá trị trước đó $d[0], \dots, d[i-1]$ đã biết.
Khi đó có hai khả năng:

-   $d[i] = 1$: dãy con cần tìm chỉ gồm phần tử $a[i]$.

-   $d[i] > 1$: dãy con kết thúc tại $a[i]$, và ngay trước nó là một số $a[j]$ nào đó với $j < i$ và $a[j] < a[i]$.

    Dễ thấy rằng dãy con kết thúc tại $a[j]$ đó cũng chính là một trong các dãy con tăng dài nhất kết thúc tại $a[j]$.
    Số $a[i]$ chỉ nối dài dãy con tăng dài nhất đó thêm đúng một số.

    Vì vậy, ta chỉ cần duyệt mọi $j < i$ có $a[j] < a[i]$, rồi lấy dãy dài nhất thu được khi nối $a[i]$ vào dãy con tăng dài nhất kết thúc tại $a[j]$.
    Dãy con tăng dài nhất kết thúc tại $a[j]$ có độ dài $d[j]$, nối thêm một phần tử thì được độ dài $d[j] + 1$.
  
    $$d[i] = \max_{\substack{j < i \\\\ a[j] < a[i]}} \left(d[j] + 1\right)$$

Kết hợp hai trường hợp này, ta được công thức cuối cùng cho $d[i]$:

$$d[i] = \max\left(1, \max_{\substack{j < i \\\\ a[j] < a[i]}} \left(d[j] + 1\right)\right)$$

### Cài đặt { #implementation }

Dưới đây là cài đặt của thuật toán vừa mô tả, tính độ dài của dãy con tăng dài nhất.

```{.cpp file=lis_n2}
int lis(vector<int> const& a) {
    int n = a.size();
    vector<int> d(n, 1);
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < i; j++) {
            if (a[j] < a[i])
                d[i] = max(d[i], d[j] + 1);
        }
    }

    int ans = d[0];
    for (int i = 1; i < n; i++) {
        ans = max(ans, d[i]);
    }
    return ans;
}
```

### Khôi phục dãy con { #restoring-the-subsequence }

Đến giờ ta mới biết cách tìm độ dài của dãy con, chưa biết cách tìm chính dãy con đó.

Để khôi phục được dãy con, ta tạo thêm một mảng phụ $p[0 \dots n-1]$, được tính song song với mảng $d[]$.
$p[i]$ là chỉ số $j$ của phần tử áp chót trong dãy con tăng dài nhất kết thúc tại $i$.
Nói cách khác, chỉ số $p[i]$ chính là chỉ số $j$ mà tại đó ta thu được giá trị $d[i]$ lớn nhất.
Theo một nghĩa nào đó, mảng phụ $p[]$ này trỏ đến các phần tử đứng trước.

Sau đó, để dựng lại dãy con, ta chỉ cần bắt đầu từ chỉ số $i$ có $d[i]$ lớn nhất, rồi lần theo các phần tử đứng trước cho đến khi suy ra toàn bộ dãy con, tức là đến khi gặp phần tử có $d[i] = 1$.

### Cài đặt phần khôi phục { #implementation-of-restoring }

Ta sửa đoạn mã ở các phần trước một chút.
Ta tính mảng $p[]$ song song với $d[]$, sau đó dựng lại dãy con.

Để tiện, ban đầu ta gán phần tử đứng trước là $p[i] = -1$.
Với các phần tử có $d[i] = 1$, giá trị này vẫn là $-1$, giúp việc khôi phục dãy con thuận tiện hơn đôi chút.

```{.cpp file=lis_n2_restore}
vector<int> lis(vector<int> const& a) {
    int n = a.size();
    vector<int> d(n, 1), p(n, -1);
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < i; j++) {
            if (a[j] < a[i] && d[i] < d[j] + 1) {
                d[i] = d[j] + 1;
                p[i] = j;
            }
        }
    }

    int ans = d[0], pos = 0;
    for (int i = 1; i < n; i++) {
        if (d[i] > ans) {
            ans = d[i];
            pos = i;
        }
    }

    vector<int> subseq;
    while (pos != -1) {
        subseq.push_back(a[pos]);
        pos = p[pos];
    }
    reverse(subseq.begin(), subseq.end());
    return subseq;
}
```

### Một cách khôi phục dãy con khác { #alternative-way-of-restoring-the-subsequence }

Cũng có thể khôi phục dãy con mà không cần mảng phụ $p[]$.
Ta chỉ cần tính lại giá trị hiện tại của $d[i]$ và xem giá trị lớn nhất đạt được từ đâu.

Cách này làm mã dài hơn một chút, nhưng đổi lại ta tiết kiệm được bộ nhớ.

## Lời giải $O(n \log n)$ bằng quy hoạch động và tìm kiếm nhị phân { #solution-in-on-log-n-with-dynamic-programming-and-binary-search data-toc-label="Lời giải O(n log n) bằng quy hoạch động và tìm kiếm nhị phân" }

Để có lời giải nhanh hơn, ta xây dựng một lời giải quy hoạch động khác chạy trong $O(n^2)$, sau đó cải tiến nó thành $O(n \log n)$.

Ta dùng mảng quy hoạch động $d[0 \dots n]$.
Lần này $d[l]$ không ứng với phần tử $a[i]$ hay một tiền tố của mảng.
$d[l]$ là phần tử nhỏ nhất mà một dãy con tăng độ dài $l$ kết thúc tại đó.

Ban đầu ta đặt $d[0] = -\infty$, còn với mọi độ dài khác $d[l] = \infty$.

Ta lại xử lý lần lượt các số, trước tiên là $a[0]$, rồi $a[1]$, v.v., và ở mỗi bước duy trì mảng $d[]$ sao cho nó luôn được cập nhật.

!!! example "Ví dụ"

    Với mảng $a = \{8, 3, 4, 6, 5, 2, 0, 7, 9, 1\}$, dưới đây là mọi tiền tố của nó cùng mảng quy hoạch động tương ứng.
    Lưu ý rằng các giá trị của mảng không phải lúc nào cũng thay đổi ở cuối.

    $$
    \begin{array}{ll}
    \text{prefix} = \{\} &\quad d = \{-\infty, \infty, \dots\}\\
    \text{prefix} = \{8\} &\quad d = \{-\infty, 8, \infty, \dots\}\\
    \text{prefix} = \{8, 3\} &\quad d = \{-\infty, 3, \infty, \dots\}\\
    \text{prefix} = \{8, 3, 4\} &\quad d = \{-\infty, 3, 4, \infty, \dots\}\\
    \text{prefix} = \{8, 3, 4, 6\} &\quad d = \{-\infty, 3, 4, 6, \infty, \dots\}\\
    \text{prefix} = \{8, 3, 4, 6, 5\} &\quad d = \{-\infty, 3, 4, 5, \infty, \dots\}\\
    \text{prefix} = \{8, 3, 4, 6, 5, 2\} &\quad d = \{-\infty, 2, 4, 5, \infty, \dots \}\\
    \text{prefix} = \{8, 3, 4, 6, 5, 2, 0\} &\quad d = \{-\infty, 0, 4, 5, \infty, \dots \}\\
    \text{prefix} = \{8, 3, 4, 6, 5, 2, 0, 7\} &\quad d = \{-\infty, 0, 4, 5, 7, \infty, \dots \}\\
    \text{prefix} = \{8, 3, 4, 6, 5, 2, 0, 7, 9\} &\quad d = \{-\infty, 0, 4, 5, 7, 9, \infty, \dots \}\\
    \text{prefix} = \{8, 3, 4, 6, 5, 2, 0, 7, 9, 1\} &\quad d = \{-\infty, 0, 1, 5, 7, 9, \infty, \dots \}\\
    \end{array}
    $$

Khi xử lý $a[i]$, ta có thể tự hỏi:
Phải thỏa điều kiện gì thì ta mới ghi số $a[i]$ đang xét vào mảng $d[0 \dots n]$?

Ta đặt $d[l] = a[i]$ nếu có một dãy tăng dài nhất độ dài $l$ kết thúc tại $a[i]$, và không có dãy tăng dài nhất độ dài $l$ nào kết thúc tại một số nhỏ hơn.
Tương tự cách làm trước, nếu bỏ số $a[i]$ khỏi dãy tăng dài nhất độ dài $l$, ta được một dãy tăng dài nhất khác có độ dài $l -1$.
Vậy ta muốn lấy một dãy tăng dài nhất độ dài $l - 1$ rồi nối thêm số $a[i]$, và hiển nhiên dãy tăng dài nhất độ dài $l - 1$ kết thúc bằng phần tử nhỏ nhất sẽ là tốt nhất, nói cách khác là dãy độ dài $l-1$ kết thúc tại phần tử $d[l-1]$.

Tồn tại một dãy tăng dài nhất độ dài $l - 1$ mà ta nối thêm được số $a[i]$ khi và chỉ khi $d[l-1] < a[i]$.
Vậy ta chỉ cần duyệt từng độ dài $l$ và xét điều kiện này để biết có nối dài được dãy tăng dài nhất độ dài $l - 1$ hay không.

Ngoài ra, ta cũng cần kiểm tra xem có lẽ mình đã tìm được một dãy tăng dài nhất độ dài $l$ với số cuối nhỏ hơn hay chưa.
Do đó ta chỉ cập nhật khi $a[i] < d[l]$.

Sau khi xử lý hết các phần tử của $a[]$, độ dài của dãy con cần tìm là $l$ lớn nhất thỏa $d[l] < \infty$.

Phần đệm $\pm\infty$ chỉ để phát biểu công thức truy hồi cho tiện; ta không bao giờ phải lưu nó.
Trong các cài đặt dưới đây, ta chỉ giữ những phần tử ứng với các độ dài đã thực sự đạt được.
Khi đó mỗi bước $d[]$ dài thêm nhiều nhất một phần tử, việc chạm tới một vị trí vượt quá cuối mảng chính là điều mà $d[l] = \infty$ biểu diễn, và đáp án đơn giản là kích thước của mảng.

```{.cpp file=lis_method2_n2}
int lis(vector<int> const& a) {
    vector<int> d;
    for (int x : a) {
        size_t l = 0;
        while (l < d.size() && d[l] < x)
            l++;
        if (l == d.size())
            d.push_back(x);
        else
            d[l] = x;
    }
    return d.size();
}
```

Bây giờ ta rút ra hai nhận xét quan trọng.

1.  Mảng $d$ luôn được sắp xếp:
    $d[l-1] < d[l]$ với mọi $l = 1 \dots n$.

    Điều này hiển nhiên, vì chỉ cần bỏ phần tử cuối khỏi dãy con tăng độ dài $l$, ta được một dãy con tăng độ dài $l-1$ có số cuối nhỏ hơn.

2.  Phần tử $a[i]$ chỉ cập nhật nhiều nhất một giá trị $d[l]$.

    Điều này suy ra ngay từ cài đặt ở trên.
    Trong mảng chỉ có thể có nhiều nhất một vị trí thỏa $d[l-1] < a[i] < d[l]$.

Vì vậy ta có thể tìm phần tử này trong mảng $d[]$ bằng [tìm kiếm nhị phân](../num_methods/binary_search.md) trong $O(\log n)$.
Thực ra, ta chỉ cần tìm trong mảng $d[]$ số đầu tiên lớn hơn hẳn $a[i]$, rồi thử cập nhật phần tử đó giống như cài đặt ở trên.

### Cài đặt { #implementation_1 }

Nhờ đó ta có cài đặt cải tiến $O(n \log n)$, chỉ khác cài đặt ở trên ở cách tìm vị trí:

```{.cpp file=lis_method2_nlogn}
int lis(vector<int> const& a) {
    vector<int> d;
    for (int x : a) {
        auto it = lower_bound(d.begin(), d.end(), x);
        if (it == d.end())
            d.push_back(x);
        else
            *it = x;
    }
    return d.size();
}
```

### Khôi phục dãy con { #restoring-the-subsequence_1 }

Với cách tiếp cận này cũng có thể khôi phục dãy con.
Cách đơn giản là duy trì hai mảng phụ: một mảng ánh xạ mỗi vị trí của $d[]$ về chỉ số tương ứng trong $a[]$, và một mảng "phần tử đứng trước" $p[i]$ lưu chỉ số của phần tử liền trước trong dãy con tối ưu kết thúc tại $a[i]$.

Tuy nhiên, ta có thể khôi phục dãy con theo cách tiết kiệm bộ nhớ hơn, chỉ dùng một mảng phụ $p[0 \dots n-1]$, được ghi lại như sản phẩm phụ của phép tìm kiếm nhị phân mà thuật toán vốn đã thực hiện.
Ta đặt $p[i]$ là vị trí trong $d[]$ mà $a[i]$ được đặt vào, như vậy dãy con tăng dài nhất kết thúc tại $a[i]$ có độ dài $p[i] + 1$.

Bây giờ giả sử độ dài LIS là $L$, ta duyệt $a[]$ từ cuối về đầu, chọn phần tử cuối cùng có $p[i] = L - 1$, rồi phần tử cuối cùng đứng trước nó có $p[i] = L - 2$, và cứ thế cho đến $p[i] = 0$.
Mỗi phần tử được chọn theo cách này đều có thể đứng ngay trước phần tử đã chọn trước đó.
Thật vậy, giả sử ta đã chọn $a[j]$ với $p[j] = l + 1$, và gọi $a[i]$ là phần tử cuối cùng đứng trước nó có $p[i] = l$.
Vì $d[l]$ luôn giữ phần tử mới nhất được đặt vào vị trí $l$, nên nó bằng $a[i]$ vào thời điểm $a[j]$ được xử lý.
Mà tìm kiếm nhị phân đặt $a[j]$ vào vị trí $l + 1$ chính là vì $d[l] < a[j]$, do đó $a[i] < a[j]$.

Gom các phần tử theo cách này rồi đảo ngược ở cuối, ta được một dãy con tăng dài nhất.

```{.cpp file=lis_method2_nlogn_restore}
vector<int> lis(vector<int> const& a) {
    int n = a.size();
    vector<int> d, p(n);

    for (int i = 0; i < n; i++) {
        auto it = lower_bound(d.begin(), d.end(), a[i]);
        p[i] = it - d.begin();
        if (it == d.end())
            d.push_back(a[i]);
        else
            *it = a[i];
    }

    int l = d.size() - 1;
    vector<int> subseq;
    for (int i = n - 1; i >= 0 && l >= 0; i--) {
        if (p[i] == l) {
            subseq.push_back(a[i]);
            l--;
        }
    }
    reverse(subseq.begin(), subseq.end());
    return subseq;
}
```

## Lời giải $O(n \log n)$ bằng cấu trúc dữ liệu { #solution-in-on-log-n-with-data-structures data-toc-label="Lời giải O(n log n) bằng cấu trúc dữ liệu" }

Thay cho phương pháp tính dãy con tăng dài nhất trong $O(n \log n)$ ở trên, ta cũng có thể giải bài toán theo cách khác: dùng một số cấu trúc dữ liệu đơn giản.

Hãy quay lại phương pháp đầu tiên.
Nhắc lại rằng $d[i]$ là giá trị $d[j] + 1$ với $j < i$ và $a[j] < a[i]$.

Do đó, nếu ta định nghĩa thêm một mảng $t[]$ sao cho

$$t[a[i]] = d[i],$$

thì việc tính giá trị $d[i]$ tương đương với việc tìm **giá trị lớn nhất trên một tiền tố** của mảng $t[]$:

$$d[i] = \max\left(t[0 \dots a[i] - 1] + 1\right)$$

Tìm giá trị lớn nhất trên một tiền tố của một mảng (có thay đổi) là bài toán chuẩn, giải được bằng nhiều cấu trúc dữ liệu khác nhau.
Chẳng hạn, ta có thể dùng [cây phân đoạn (Segment Tree)](../data_structures/segment_tree.md) hoặc [cây Fenwick](../data_structures/fenwick.md).

Rõ ràng phương pháp này có một số **nhược điểm**:
xét về độ dài và độ phức tạp của cài đặt, cách này kém hơn phương pháp dùng tìm kiếm nhị phân.
Ngoài ra, nếu các số đầu vào $a[i]$ đặc biệt lớn, ta sẽ phải dùng vài mẹo, như nén số (tức là đánh số lại chúng từ $0$ đến $n-1$), hoặc dùng cây phân đoạn động (chỉ sinh ra những nhánh cần thiết của cây).
Nếu không, lượng bộ nhớ tiêu tốn sẽ quá lớn.

Mặt khác, phương pháp này cũng có một số **ưu điểm**:
với phương pháp này, ta không phải nghĩ đến tính chất tinh tế nào trong lời giải quy hoạch động.
Và cách tiếp cận này cho phép tổng quát hóa bài toán rất dễ dàng (xem bên dưới).

## Các bài toán liên quan { #related-tasks }

Dưới đây là một số bài toán liên quan mật thiết đến bài toán tìm dãy con tăng dài nhất.

### Dãy con không giảm dài nhất { #longest-non-decreasing-subsequence }

Thực ra đây gần như là cùng một bài toán.
Chỉ khác là giờ được phép dùng các số bằng nhau trong dãy con.

Lời giải về cơ bản cũng gần như giống hệt.
Ta chỉ cần đổi dấu bất đẳng thức và sửa nhẹ phần tìm kiếm nhị phân.

### Số lượng dãy con tăng dài nhất { #number-of-longest-increasing-subsequences }

Ta có thể dùng phương pháp đầu tiên đã bàn, phiên bản $O(n^2)$ hoặc phiên bản dùng cấu trúc dữ liệu.
Ta chỉ cần lưu thêm số cách thu được các dãy con tăng dài nhất ứng với các giá trị $d[i]$.

Số cách tạo dãy con tăng dài nhất kết thúc tại $a[i]$ bằng tổng số cách của mọi dãy con tăng dài nhất kết thúc tại $j$ mà $d[j]$ lớn nhất.
Có thể có nhiều $j$ như vậy, nên ta phải cộng tất cả lại.

Dùng cây phân đoạn, cách này cũng có thể cài đặt trong $O(n \log n)$.

Không thể dùng cách tìm kiếm nhị phân cho bài toán này.

<!-- vi:them -->
> **Ghi chú của người dịch:** Câu trên theo đúng bản gốc, nhưng chưa chính xác. Vẫn đếm được trong O(n log n) bằng cách tìm kiếm nhị phân nếu với mỗi độ dài, ta lưu thêm các phần tử cuối đã gặp cùng tổng tiền tố số cách của chúng.
<!-- /vi:them -->

### Số dãy con không tăng ít nhất để phủ một dãy { #smallest-number-of-non-increasing-subsequences-covering-a-sequence }

Cho mảng gồm $n$ số $a[0 \dots n - 1]$, ta phải tô các số bằng ít màu nhất, sao cho mỗi màu tạo thành một dãy con không tăng.

Để giải bài này, ta nhận thấy số màu ít nhất cần dùng bằng độ dài của dãy con tăng dài nhất.

**Chứng minh**:
Ta cần chứng minh tính **đối ngẫu** của hai bài toán này.

Gọi $x$ là độ dài của dãy con tăng dài nhất và $y$ là số ít nhất các dãy con không tăng tạo thành một phủ.
Ta cần chứng minh $x = y$.

Rõ ràng không thể có $y < x$, vì nếu có $x$ phần tử tăng ngặt thì không có hai phần tử nào cùng thuộc một dãy con không tăng.
Do đó $y \ge x$.

Bây giờ ta chứng minh bằng phản chứng rằng không thể có $y > x$.
Giả sử $y > x$.
Khi đó ta xét một tập tối ưu bất kỳ gồm $y$ dãy con không tăng.
Ta biến đổi tập này như sau:
chừng nào còn hai dãy con mà dãy thứ nhất bắt đầu trước dãy thứ hai, và số đầu của dãy thứ nhất lớn hơn hoặc bằng số đầu của dãy thứ hai, ta tách số đầu đó ra và gắn vào đầu dãy thứ hai.
Sau hữu hạn bước, ta vẫn có $y$ dãy con, và các số đầu của chúng tạo thành một dãy con tăng độ dài $y$.
Vì đã giả sử $y > x$ nên ta gặp mâu thuẫn.

Từ đó suy ra $y = x$.

**Khôi phục các dãy**:
Việc phân hoạch dãy thành các dãy con như yêu cầu có thể làm bằng tham lam.
Cụ thể, duyệt từ trái sang phải và gán số đang xét vào dãy con có số cuối nhỏ nhất trong số những số cuối lớn hơn hoặc bằng nó.

## Bài tập luyện tập { #practice-problems }

- [ACMSGURU - "North-East"](http://codeforces.com/problemsets/acmsguru/problem/99999/521)
- [Codeforces - LCIS](http://codeforces.com/problemset/problem/10/D)
- [Codeforces - Tourist](http://codeforces.com/contest/76/problem/F)
- [SPOJ - DOSA](https://www.spoj.com/problems/DOSA/)
- [SPOJ - HMLIS](https://www.spoj.com/problems/HMLIS/)
- [SPOJ - ONEXLIS](https://www.spoj.com/problems/ONEXLIS/)
- [SPOJ - SUPPER](http://www.spoj.com/problems/SUPPER/)
- [Topcoder - AutoMarket](https://community.topcoder.com/stat?c=problem_statement&pm=3937&rd=6532)
- [Topcoder - BridgeArrangement](https://community.topcoder.com/stat?c=problem_statement&pm=2967&rd=5881)
- [Topcoder - IntegerSequence](https://community.topcoder.com/stat?c=problem_statement&pm=5922&rd=8075)
- [UVA - Back To Edit Distance](https://onlinejudge.org/external/127/12747.pdf)
- [UVA - Happy Birthday](https://onlinejudge.org/external/120/12002.pdf)
- [UVA - Tiling Up Blocks](https://onlinejudge.org/external/11/1196.pdf)