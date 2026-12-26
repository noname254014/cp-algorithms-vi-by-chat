---
tags:
  - Translated
e_maxx_link: longest_increasing_subseq_log
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/dynamic_programming/longest_increasing_subsequence.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Dãy con tăng dài nhất

Cho mảng gồm $n$ số: $a[0 \dots n-1]$. Bài toán yêu cầu tìm dãy con **tăng nghiêm ngặt** dài nhất của $a$.

Nói chính xác, ta cần tìm dãy chỉ số dài nhất $i_1, \dots, i_k$ sao cho:

$$i_1 < i_2 < \dots < i_k,\quad
a[i_1] < a[i_2] < \dots < a[i_k]$$

Bài viết trình bày nhiều thuật toán giải bài toán này, cùng một số bài toán khác có thể quy về bài toán trên.

## Lời giải $O(n^2)$ bằng quy hoạch động {data-toc-label="Solution in O(n^2) with dynamic programming"}

Quy hoạch động là kỹ thuật tổng quát có thể giải một lớp rất lớn các bài toán. Ở đây, ta áp dụng kỹ thuật này cho bài toán cụ thể.

Trước tiên, chỉ tìm **độ dài** của dãy con tăng dài nhất; sau đó mới tìm cách khôi phục chính dãy con.

### Tìm độ dài

Đặt mảng $d[0 \dots n-1]$, trong đó $d[i]$ là độ dài dãy con tăng dài nhất kết thúc tại phần tử ở chỉ số $i$.

!!! example

    $$\begin{array}{ll}
    a &= \{8, 3, 4, 6, 5, 2, 0, 7, 9, 1\} \\
    d &= \{1, 1, 2, 3, 3, 1, 1, 4, 5, 2\}
    \end{array}$$

    Dãy con tăng dài nhất kết thúc ở chỉ số 4 là $\{3, 4, 5\}$, có độ dài 3. Dãy kết thúc ở chỉ số 8 là $\{3, 4, 5, 7, 9\}$ hoặc $\{3, 4, 6, 7, 9\}$, đều có độ dài 5. Dãy kết thúc ở chỉ số 9 là $\{0, 1\}$, có độ dài 2.

Ta tính mảng này lần lượt: trước tiên $d[0]$, rồi $d[1]$, v.v. Sau khi tính xong, đáp án của bài toán là giá trị lớn nhất trong mảng $d[]$.

Xét chỉ số hiện tại $i$. Ta cần tính $d[i]$, trong khi các giá trị $d[0], \dots, d[i-1]$ đã biết. Có hai trường hợp:

- $d[i]=1$: dãy con cần tìm chỉ gồm phần tử $a[i]$.
- $d[i]>1$: dãy con kết thúc bằng $a[i]$, và ngay trước nó là một phần tử $a[j]$ với $j<i$ và $a[j]<a[i]$.

  Dãy con kết thúc tại $a[j]$ phải là một trong những dãy con tăng dài nhất kết thúc tại $a[j]$. Phần tử $a[i]$ chỉ nối dài dãy đó thêm một phần tử.

  Vì vậy, ta có thể duyệt mọi $j<i$ thỏa $a[j]<a[i]$ và chọn dãy dài nhất thu được khi nối $a[i]$ vào dãy con tăng dài nhất kết thúc tại $a[j]$. Dãy đó có độ dài $d[j]$, nên sau khi nối thêm một phần tử, độ dài là $d[j]+1$.

  $$d[i] = \max_{\substack{j < i \\\\ a[j] < a[i]}} \left(d[j] + 1\right)$$

Gộp hai trường hợp, ta có đáp án cuối cùng cho $d[i]$:

$$d[i] = \max\left(1, \max_{\substack{j < i \\\\ a[j] < a[i]}} \left(d[j] + 1\right)\right)$$

### Cài đặt

Dưới đây là cách cài đặt thuật toán trên để tính độ dài dãy con tăng dài nhất:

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

### Khôi phục dãy con

Đến đây, ta mới chỉ tìm được độ dài dãy con, chưa biết chính dãy đó.

Để khôi phục dãy con, ta tạo thêm mảng phụ $p[0 \dots n-1]$ và tính đồng thời với $d[]$. $p[i]$ là chỉ số $j$ của phần tử đứng ngay trước phần tử cuối trong dãy con tăng dài nhất kết thúc tại $i$. Nói cách khác, $p[i]$ là chỉ số $j$ tại đó đạt được giá trị $d[i]$ lớn nhất. Theo một nghĩa nào đó, mảng phụ $p[]$ trỏ đến các tổ tiên.

Sau đó, bắt đầu từ chỉ số $i$ có $d[i]$ lớn nhất rồi lần theo các tổ tiên cho đến khi khôi phục toàn bộ dãy con, tức là đến phần tử có $d[i]=1$.

### Cài đặt khôi phục

Ta chỉnh sửa đôi chút mã ở phần trước: tính mảng $p[]$ cùng với $d[]$, rồi khôi phục dãy con.

Để thuận tiện, ban đầu gán $p[i]=-1$ cho các tổ tiên. Với phần tử có $d[i]=1$, giá trị tổ tiên vẫn là $-1$, giúp việc khôi phục thuận tiện hơn một chút.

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

### Cách khôi phục dãy con khác

Cũng có thể khôi phục dãy con mà không cần mảng phụ $p[]$. Ta chỉ cần tính lại giá trị hiện tại của $d[i]$ và đồng thời xác định giá trị lớn nhất đạt được bằng cách nào.

Cách này cho mã dài hơn một chút nhưng tiết kiệm bộ nhớ.

## Lời giải $O(n \log n)$ bằng quy hoạch động và tìm kiếm nhị phân {data-toc-label="Solution in O(n log n) with dynamic programming and binary search"}

Để giải bài toán nhanh hơn, ta xây dựng một lời giải quy hoạch động khác có độ phức tạp $O(n^2)$, rồi cải tiến thành $O(n \log n)$.

Ta dùng mảng quy hoạch động $d[0 \dots n]$. Lần này, $d[l]$ không tương ứng với phần tử $a[i]$ hay một tiền tố của mảng. $d[l]$ là phần tử nhỏ nhất mà tại đó kết thúc một dãy con tăng có độ dài $l$.

Ban đầu, đặt $d[0]=-\infty$ và $d[l]=\infty$ với mọi độ dài còn lại.

Ta tiếp tục xử lý lần lượt các số $a[0]$, $a[1]$, v.v.; ở mỗi bước, duy trì mảng $d[]$ sao cho nó phản ánh trạng thái hiện tại.

!!! example

    Cho mảng $a=\{8, 3, 4, 6, 5, 2, 0, 7, 9, 1\}$. Dưới đây là các tiền tố cùng mảng quy hoạch động tương ứng. Lưu ý rằng giá trị trong mảng không phải lúc nào cũng thay đổi ở cuối mảng.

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

Khi xử lý $a[i]$, ta cần xác định điều kiện để ghi số hiện tại $a[i]$ vào mảng $d[0 \dots n]$.

Ta đặt $d[l]=a[i]$ nếu có dãy con tăng dài nhất độ dài $l$ kết thúc tại $a[i]$, đồng thời không có dãy con tăng dài nhất độ dài $l$ nào kết thúc bằng số nhỏ hơn. Tương tự cách trước, nếu bỏ $a[i]$ khỏi dãy con tăng độ dài $l$, ta thu được một dãy con tăng độ dài $l-1$. Vì vậy, ta muốn nối $a[i]$ vào dãy con tăng độ dài $l-1$ kết thúc bằng phần tử nhỏ nhất; tức dãy kết thúc tại $d[l-1]$.

Ta có thể nối $a[i]$ vào một dãy con tăng độ dài $l-1$ khi và chỉ khi $d[l-1]<a[i]$. Do đó, ta có thể duyệt từng độ dài $l$ và kiểm tra điều kiện này.

Ngoài ra, cần kiểm tra xem ta đã tìm được dãy con tăng độ dài $l$ kết thúc bằng số nhỏ hơn hay chưa. Vì vậy, chỉ cập nhật nếu $a[i]<d[l]$.

Sau khi xử lý toàn bộ phần tử của $a[]$, độ dài dãy con cần tìm là $l$ lớn nhất sao cho $d[l]<\infty$.

Phần đệm $\pm\infty$ chỉ giúp phát biểu công thức truy hồi thuận tiện hơn; không cần lưu nó trong chương trình. Các cài đặt dưới đây chỉ giữ những phần tử ứng với độ dài đã đạt được. Khi đó, $d[]$ tăng nhiều nhất một phần tử sau mỗi bước; truy cập vượt quá cuối mảng biểu thị trường hợp $d[l]=\infty$, và đáp án đơn giản là kích thước của mảng.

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

Ta rút ra hai nhận xét quan trọng:

1. Mảng $d$ luôn được sắp xếp:
   $d[l-1]<d[l]$ với mọi $l=1 \dots n$.

   Điều này hiển nhiên: bỏ phần tử cuối khỏi dãy con tăng độ dài $l$, ta thu được dãy con tăng độ dài $l-1$ có phần tử kết thúc nhỏ hơn.

2. Phần tử $a[i]$ chỉ cập nhật nhiều nhất một giá trị $d[l]$.

   Điều này suy ra ngay từ cài đặt trên: trong mảng chỉ có nhiều nhất một vị trí thỏa $d[l-1]<a[i]<d[l]$.

Vì vậy, ta có thể tìm phần tử cần cập nhật trong mảng $d[]$ bằng [tìm kiếm nhị phân](../num_methods/binary_search.md) trong $O(\log n)$. Cụ thể, chỉ cần tìm phần tử đầu tiên trong $d[]$ lớn hơn nghiêm ngặt $a[i]$, rồi thử cập nhật phần tử đó như trong cài đặt trên.

### Cài đặt

Ta thu được cách cài đặt cải tiến $O(n \log n)$ sau; điểm khác biệt duy nhất so với cách trước là cách tìm vị trí:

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

### Khôi phục dãy con

Cũng có thể khôi phục dãy con theo cách tiếp cận này. Cách trực tiếp là duy trì hai mảng phụ: một mảng ánh xạ mỗi vị trí trong $d[]$ về chỉ số tương ứng trong $a[]$, và mảng “tổ tiên” $p[i]$ lưu chỉ số của phần tử đứng trước phần tử của dãy con tối ưu kết thúc tại $a[i]$.

Tuy nhiên, ta có thể tiết kiệm bộ nhớ hơn bằng cách chỉ dùng một mảng phụ $p[0 \dots n-1]$, được ghi lại như sản phẩm phụ của phép tìm kiếm nhị phân mà thuật toán vốn đã thực hiện. Đặt $p[i]$ là vị trí trong $d[]$ mà $a[i]$ được đặt vào; khi đó, dãy con tăng dài nhất kết thúc tại $a[i]$ có độ dài $p[i]+1$.

Giả sử độ dài LIS là $L$. Ta duyệt ngược $a[]$, chọn phần tử cuối cùng có $p[i]=L-1$, rồi chọn phần tử cuối cùng đứng trước nó có $p[i]=L-2$, tiếp tục như vậy đến $p[i]=0$. Mỗi phần tử được chọn là phần tử đứng trước hợp lệ của phần tử vừa chọn trước đó.

Thật vậy, giả sử ta đã chọn $a[j]$ với $p[j]=l+1$, và $a[i]$ là phần tử cuối cùng đứng trước nó có $p[i]=l$. Vì $d[l]$ luôn chứa phần tử gần nhất được đặt tại vị trí $l$, nên tại thời điểm xử lý $a[j]$, giá trị đó bằng $a[i]$. Thuật toán tìm kiếm nhị phân đặt $a[j]$ vào vị trí $l+1$ chính vì $d[l]<a[j]$; do đó $a[i]<a[j]$.

Thu thập các phần tử theo cách này rồi đảo ngược thứ tự sẽ thu được một dãy con tăng dài nhất.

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

## Lời giải $O(n \log n)$ bằng cấu trúc dữ liệu {data-toc-label="Solution in O(n log n) with data structures"}

Thay vì cách trên để tính dãy con tăng dài nhất trong $O(n \log n)$, ta có thể giải bằng một cách khác sử dụng các cấu trúc dữ liệu đơn giản.

Quay lại phương pháp đầu tiên. Ta có $d[i]=d[j]+1$ với $j<i$ và $a[j]<a[i]$.

Nếu định nghĩa mảng phụ $t[]$ sao cho:

$$t[a[i]] = d[i],$$

thì tính $d[i]$ tương đương với việc tìm **giá trị lớn nhất trên một tiền tố** của mảng $t[]$:

$$d[i] = \max\left(t[0 \dots a[i] - 1] + 1\right)$$

Tìm giá trị lớn nhất trên tiền tố của một mảng thay đổi là bài toán kinh điển, có thể giải bằng nhiều cấu trúc dữ liệu. Chẳng hạn, ta có thể dùng [cây đoạn](../data_structures/segment_tree.md) hoặc [cây Fenwick](../data_structures/fenwick.md).

Cách này có một số **nhược điểm**: độ dài và độ phức tạp khi cài đặt đều lớn hơn phương pháp tìm kiếm nhị phân. Ngoài ra, nếu các số đầu vào $a[i]$ quá lớn, ta phải dùng một số thủ thuật như nén tọa độ (đánh lại số từ $0$ đến $n-1$) hoặc dùng cây đoạn động (chỉ tạo các nhánh cây cần thiết). Nếu không, lượng bộ nhớ tiêu thụ sẽ quá lớn.

Mặt khác, cách này cũng có **ưu điểm**: ta không cần suy nghĩ về các tính chất khó của lời giải quy hoạch động. Hơn nữa, cách tiếp cận này cho phép tổng quát hóa bài toán rất dễ dàng (xem bên dưới).

## Các bài toán liên quan

Dưới đây là một số bài toán liên quan chặt chẽ đến bài toán tìm dãy con tăng dài nhất.

### Dãy con không giảm dài nhất

Bài toán này gần như giống hệt. Điểm khác biệt duy nhất là dãy con được phép chứa các số bằng nhau.

Lời giải về cơ bản cũng gần như vậy: chỉ cần đổi dấu bất đẳng thức và điều chỉnh nhẹ phép tìm kiếm nhị phân.

### Số lượng dãy con tăng dài nhất

Ta có thể dùng phương pháp đầu tiên đã trình bày, theo phiên bản $O(n^2)$ hoặc phiên bản dùng cấu trúc dữ liệu. Chỉ cần lưu thêm số cách tạo các dãy con tăng dài nhất kết thúc ở các giá trị $d[i]$.

Số cách tạo dãy con tăng dài nhất kết thúc tại $a[i]$ bằng tổng số cách của mọi dãy con tăng dài nhất kết thúc tại $j$ sao cho $d[j]$ đạt cực đại. Có thể có nhiều $j$ như vậy, nên cần cộng tất cả các cách đó.

Dùng cây đoạn, có thể cài đặt cách tiếp cận này trong $O(n \log n)$.

Không thể dùng phương pháp tìm kiếm nhị phân cho bài toán này.

### Số lượng ít nhất các dãy con không tăng phủ một dãy

Cho mảng gồm $n$ số $a[0 \dots n-1]$. Ta cần tô màu các số bằng số màu ít nhất sao cho mỗi màu tạo thành một dãy con không tăng.

Ta nhận thấy số màu tối thiểu cần dùng bằng độ dài dãy con tăng dài nhất.

**Chứng minh:** Ta cần chứng minh **tính đối ngẫu** của hai bài toán.

Gọi $x$ là độ dài dãy con tăng dài nhất và $y$ là số dãy con không tăng ít nhất tạo thành một phủ. Ta cần chứng minh $x=y$.

Hiển nhiên không thể có $y<x$, vì nếu có $x$ phần tử tăng nghiêm ngặt thì không có hai phần tử nào trong số đó cùng thuộc một dãy con không tăng. Do đó, $y \ge x$.

Tiếp theo, ta chứng minh bằng phản chứng rằng không thể có $y>x$. Giả sử $y>x$. Xét một tập tối ưu gồm $y$ dãy con không tăng bất kỳ. Ta biến đổi tập này như sau: chừng nào còn hai dãy con mà dãy thứ nhất bắt đầu trước dãy thứ hai và phần tử đầu của dãy thứ nhất lớn hơn hoặc bằng phần tử đầu của dãy thứ hai, ta tách phần tử đầu đó ra rồi gắn vào đầu dãy thứ hai. Sau hữu hạn bước, ta có $y$ dãy con mà các phần tử đầu của chúng tạo thành một dãy con tăng độ dài $y$. Vì giả sử $y>x$, ta đi đến mâu thuẫn.

Vậy $y=x$.

**Khôi phục các dãy con:** Có thể phân hoạch dãy thành các dãy con một cách tham lam. Duyệt từ trái sang phải và gán số hiện tại vào dãy con kết thúc bằng số nhỏ nhất nhưng lớn hơn hoặc bằng số hiện tại.

## Bài tập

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
