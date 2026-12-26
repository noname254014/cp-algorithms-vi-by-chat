---
tags:
  - Translated
e_maxx_link: suffix_array
---

> **B?n d?ch:** [B?i g?c](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/string/suffix-array.md); gi?y ph?p [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Mảng hậu tố # 
## Định nghĩa
Giả sử $s$ là một chuỗi có độ dài $n$. Hậu tố $i$-th của $s$ là chuỗi con $s[i \ldots n - 1]$.
Mảng hậu tố **** sẽ chứa các số nguyên đại diện cho **chỉ mục bắt đầu** của tất cả các hậu tố của một chuỗi nhất định, sau khi các hậu tố nói trên được sắp xếp.
Để làm ví dụ, hãy xem chuỗi $s = abaab$.
Tất cả các hậu tố như sau
$$\begin{array}{ll}
0. & abaab \\
1. & baab \\
2. & aab \\
3. & ab \\
4. & b
\end{array}$$

Sau khi sắp xếp các chuỗi này:
$$\begin{array}{ll}
2. & aab \\
3. & ab \\
0. & abaab \\
4. & b \\
1. & baab
\end{array}$$

Do đó, mảng hậu tố cho $s$ sẽ là $(2,~ 3,~ 0,~ 4,~ 1)$.
Là một cấu trúc dữ liệu, nó được sử dụng rộng rãi trong các lĩnh vực như nén dữ liệu, tin sinh học và nói chung trong bất kỳ lĩnh vực nào liên quan đến chuỗi và các vấn đề khớp chuỗi.
## Xây dựng
Cách tiếp cận ### $O(n^2 \log n)$ {data-toc-label="O(n^2 log n) cách tiếp cận"}
Đây là cách tiếp cận ngây thơ nhất.
Nhận tất cả các hậu tố và sắp xếp chúng bằng cách sử dụng quicksort hoặc mergesort, đồng thời giữ lại các chỉ mục ban đầu của chúng.
Việc sắp xếp sử dụng các so sánh $O(n \log n)$ và vì việc so sánh hai chuỗi sẽ mất thêm thời gian $O(n)$ nên chúng ta có được độ phức tạp cuối cùng là $O(n^2 \log n)$.
Cách tiếp cận ### $O(n \log n)$ {data-toc-label="Phương pháp tiếp cận O(n log n)"}
Nói đúng ra, thuật toán sau sẽ không sắp xếp các hậu tố mà thay vào đó là sự dịch chuyển theo chu kỳ của một chuỗi.
Tuy nhiên, chúng ta có thể dễ dàng rút ra một thuật toán sắp xếp các hậu tố từ nó:
chỉ cần thêm một ký tự tùy ý vào cuối chuỗi nhỏ hơn bất kỳ ký tự nào trong chuỗi là đủ.
Người ta thường sử dụng ký hiệu \$.
Then the order of the sorted cyclic shifts is equivalent to the order of the sorted suffixes, as demonstrated here with the string $dabbb$.
$$\begin{array}{lll}
1. & abbb\$d & abbb \\
4. & b\$dabb & b \\
3. & bb\$dab & bb \\
2. & bbb\$da & bbb \\
0. & dabbb\$ & dabbb
\end{array}$$

Vì chúng ta sắp sắp xếp các dịch chuyển theo chu kỳ nên chúng ta sẽ xem xét các chuỗi con tuần hoàn ****.
Chúng tôi sẽ sử dụng ký hiệu $s[i \dots j]$ cho chuỗi con của $s$ ngay cả khi $i > j$.
Trong trường hợp này, chúng tôi thực sự muốn nói đến chuỗi $s[i \dots n-1] + s[0 \dots j]$.
Ngoài ra, chúng tôi sẽ lấy tất cả các chỉ số theo modulo theo độ dài của $s$ và sẽ bỏ qua thao tác modulo để đơn giản.
Thuật toán mà chúng ta thảo luận sẽ thực hiện các lần lặp $\lceil \log n \rceil + 1$.
Trong phép lặp thứ $k$ ($k = 0 \dots \lceil \log n \rceil$), chúng tôi sắp xếp các chuỗi con tuần hoàn $n$ của $s$ có độ dài $2^k$.
Sau lần lặp thứ $\lceil \log n \rceil$, các chuỗi con có độ dài $2^{\lceil \log n \rceil} \ge n$ sẽ được sắp xếp, do đó, điều này tương đương với việc sắp xếp hoàn toàn các dịch chuyển theo chu kỳ.
Trong mỗi lần lặp của thuật toán, ngoài hoán vị $p[0 \dots n-1]$, trong đó $p[i]$ là chỉ mục của chuỗi con thứ $i$ (bắt đầu từ $i$ và có độ dài $2^k$) theo thứ tự được sắp xếp, chúng tôi cũng sẽ duy trì một mảng $c[0 \dots n-1]$, trong đó $c[i]$ tương ứng với lớp tương đương **** mà chuỗi con thuộc về.
Bởi vì một số chuỗi con sẽ giống hệt nhau và thuật toán cần xử lý chúng như nhau.
Để thuận tiện, các lớp sẽ được dán nhãn bằng các số bắt đầu từ số 0.
Ngoài ra, các số $c[i]$ sẽ được chỉ định theo cách lưu giữ thông tin về đơn hàng:
nếu một chuỗi con nhỏ hơn chuỗi kia thì chuỗi đó cũng phải có nhãn lớp nhỏ hơn.
Số lượng các lớp tương đương sẽ được lưu trữ trong một biến $\text{classes}$.
Hãy xem một ví dụ.
Hãy xem xét chuỗi $s = aaba$.
Các chuỗi con tuần hoàn và các mảng tương ứng $p[]$ và $c[]$ được cung cấp cho mỗi lần lặp:
$$\begin{array}{cccc}
0: & (a,~ a,~ b,~ a) & p = (0,~ 1,~ 3,~ 2) & c = (0,~ 0,~ 1,~ 0)\\
1: & (aa,~ ab,~ ba,~ aa) & p = (0,~ 3,~ 1,~ 2) & c = (0,~ 1,~ 2,~ 0)\\
2: & (aaba,~ abaa,~ baaa,~ aaab) & p = (3,~ 0,~ 1,~ 2) & c = (1,~ 2,~ 3,~ 0)\\
\end{array}$$

Điều đáng chú ý là các giá trị của $p[]$ có thể khác nhau.
Ví dụ: trong lần lặp thứ $0$, mảng cũng có thể là $p = (3,~ 1,~ 0,~ 2)$ hoặc $p = (3,~ 0,~ 1,~ 2)$.
Tất cả các tùy chọn này hoán vị các chuỗi con thành một thứ tự được sắp xếp.
Vì vậy, tất cả chúng đều hợp lệ.
Đồng thời mảng $c[]$ được cố định, không thể có sự mơ hồ.
Bây giờ chúng ta tập trung vào việc thực hiện thuật toán.
Chúng ta sẽ viết một hàm nhận vào chuỗi $s$ và trả về các hoán vị của các dịch chuyển tuần hoàn đã được sắp xếp.
```{.cpp file=suffix_array_sort_cyclic1}
vector<int> sort_cyclic_shifts(string const& s) {
    int n = s.size();
    const int alphabet = 256;
```

Lúc đầu (trong **$0$ lần lặp thứ **), chúng ta phải sắp xếp các chuỗi con tuần hoàn có độ dài $1$, nghĩa là chúng ta phải sắp xếp tất cả các ký tự của chuỗi và chia chúng thành các lớp tương đương (các ký hiệu giống nhau được gán cho cùng một lớp).
Điều này có thể được thực hiện một cách đơn giản, ví dụ, bằng cách sử dụng **counting Sort**.
Đối với mỗi ký tự, chúng tôi đếm số lần nó xuất hiện trong chuỗi và sau đó sử dụng thông tin này để tạo mảng $p[]$.
Sau đó, chúng ta duyệt qua mảng $p[]$ và xây dựng $c[]$ bằng cách so sánh các ký tự liền kề.
```{.cpp file=suffix_array_sort_cyclic2}
    vector<int> p(n), c(n), cnt(max(alphabet, n), 0);
    for (int i = 0; i < n; i++)
        cnt[s[i]]++;
    for (int i = 1; i < alphabet; i++)
        cnt[i] += cnt[i-1];
    for (int i = 0; i < n; i++)
        p[--cnt[s[i]]] = i;
    c[p[0]] = 0;
    int classes = 1;
    for (int i = 1; i < n; i++) {
        if (s[p[i]] != s[p[i-1]])
            classes++;
        c[p[i]] = classes - 1;
    }
```

Bây giờ chúng ta phải nói về bước lặp.
Giả sử chúng ta đã thực hiện bước thứ $k-1$ và tính toán các giá trị của mảng $p[]$ và $c[]$ cho nó.
Chúng tôi muốn tính toán các giá trị cho bước thứ $k$ trong thời gian $O(n)$.
Vì chúng tôi thực hiện bước này $O(\log n)$ nhiều lần nên thuật toán hoàn chỉnh sẽ có độ phức tạp về thời gian là $O(n \log n)$.
Để thực hiện điều này, hãy lưu ý rằng các chuỗi con tuần hoàn có độ dài $2^k$ bao gồm hai chuỗi con có độ dài $2^{k-1}$ mà chúng ta có thể so sánh với nhau trong $O(1)$ bằng cách sử dụng thông tin từ giai đoạn trước - các giá trị của các lớp tương đương $c[]$.
Do đó, đối với hai chuỗi con có độ dài $2^k$ bắt đầu từ vị trí $i$ và $j$, tất cả thông tin cần thiết để so sánh chúng đều được chứa trong cặp $(c[i],~ c[i + 2^{k-1}])$ và $(c[j],~ c[j + 2^{k-1}])$.
$$\dots
\overbrace{
\underbrace{s_i \dots s_{i+2^{k-1}-1}}_{\text{length} = 2^{k-1},~ \text{class} = c[i]}
\quad
\underbrace{s_{i+2^{k-1}} \dots s_{i+2^k-1}}_{\text{length} = 2^{k-1},~ \text{class} = c[i + 2^{k-1}]}
}^{\text{length} = 2^k}
\dots
\overbrace{
\underbrace{s_j \dots s_{j+2^{k-1}-1}}_{\text{length} = 2^{k-1},~ \text{class} = c[j]}
\quad
\underbrace{s_{j+2^{k-1}} \dots s_{j+2^k-1}}_{\text{length} = 2^{k-1},~ \text{class} = c[j + 2^{k-1}]}
}^{\text{length} = 2^k}
\dots$$

Điều này cho chúng ta một giải pháp rất đơn giản:
**sort** các chuỗi con có độ dài $2^k$ **theo các cặp số** này.
Điều này sẽ cung cấp cho chúng tôi thứ tự yêu cầu $p[]$.
Tuy nhiên, một loại bình thường chạy trong thời gian $O(n \log n)$, điều này khiến chúng tôi không hài lòng.
Điều này sẽ chỉ cung cấp cho chúng ta một thuật toán để xây dựng một mảng hậu tố trong số lần $O(n \log^2 n)$.
Làm thế nào để chúng ta nhanh chóng thực hiện việc sắp xếp các cặp như vậy?
Vì các phần tử của các cặp không vượt quá $n$ nên chúng ta có thể sử dụng lại cách sắp xếp đếm.
Tuy nhiên, việc sắp xếp các cặp bằng cách sắp xếp đếm không phải là cách hiệu quả nhất.
Để đạt được hằng số ẩn tốt hơn về độ phức tạp, chúng ta sẽ sử dụng một thủ thuật khác.
Ở đây, chúng tôi sử dụng kỹ thuật dựa trên **radix Sort**: để sắp xếp các cặp, trước tiên chúng tôi sắp xếp chúng theo phần tử thứ hai, sau đó theo phần tử đầu tiên (với cách sắp xếp ổn định, tức là sắp xếp mà không vi phạm thứ tự tương đối của các phần tử bằng nhau).
Tuy nhiên, phần tử thứ hai đã được sắp xếp ở lần lặp trước.
Do đó, để sắp xếp các cặp theo phần tử thứ hai, chúng ta chỉ cần trừ $2^{k-1}$ khỏi các chỉ số trong $p[]$ (ví dụ: nếu chuỗi con nhỏ nhất có độ dài $2^{k-1}$ bắt đầu ở vị trí $i$, thì chuỗi con có độ dài $2^k$ với nửa thứ hai nhỏ nhất bắt đầu tại $i - 2^{k-1}$).
Vì vậy, chỉ bằng các phép trừ đơn giản, chúng ta có thể sắp xếp các phần tử thứ hai của các cặp trong $p[]$.
Bây giờ chúng ta cần thực hiện sắp xếp ổn định theo các phần tử đầu tiên.
Như đã đề cập, điều này có thể được thực hiện bằng cách sắp xếp đếm.
Điều duy nhất còn lại là tính toán các lớp tương đương $c[]$, nhưng như trước đây, điều này có thể được thực hiện bằng cách lặp lại hoán vị đã sắp xếp $p[]$ và so sánh các cặp lân cận.
Đây là cách thực hiện còn lại.
Chúng tôi sử dụng mảng tạm thời $pn[]$ và $cn[]$ để lưu trữ hoán vị của phần tử thứ hai và các chỉ mục lớp tương đương mới.
```{.cpp file=suffix_array_sort_cyclic3}
    vector<int> pn(n), cn(n);
    for (int h = 0; (1 << h) < n; ++h) {
        for (int i = 0; i < n; i++) {
            pn[i] = p[i] - (1 << h);
            if (pn[i] < 0)
                pn[i] += n;
        }
        fill(cnt.begin(), cnt.begin() + classes, 0);
        for (int i = 0; i < n; i++)
            cnt[c[pn[i]]]++;
        for (int i = 1; i < classes; i++)
            cnt[i] += cnt[i-1];
        for (int i = n-1; i >= 0; i--)
            p[--cnt[c[pn[i]]]] = pn[i];
        cn[p[0]] = 0;
        classes = 1;
        for (int i = 1; i < n; i++) {
            pair<int, int> cur = {c[p[i]], c[(p[i] + (1 << h)) % n]};
            pair<int, int> prev = {c[p[i-1]], c[(p[i-1] + (1 << h)) % n]};
            if (cur != prev)
                ++classes;
            cn[p[i]] = classes - 1;
        }
        c.swap(cn);
    }
    return p;
}
```
Thuật toán yêu cầu thời gian $O(n \log n)$ và bộ nhớ $O(n)$. Để đơn giản, chúng tôi sử dụng phạm vi ASCII hoàn chỉnh làm bảng chữ cái.
Nếu biết rằng chuỗi chỉ chứa một tập hợp con các ký tự, ví dụ: chỉ các chữ cái viết thường thì việc triển khai có thể được tối ưu hóa, nhưng hệ số tối ưu hóa có thể sẽ không đáng kể vì kích thước của bảng chữ cái chỉ quan trọng ở lần lặp đầu tiên. Mỗi lần lặp khác phụ thuộc vào số lượng lớp tương đương, lớp này có thể nhanh chóng đạt tới $O(n)$ ngay cả khi ban đầu nó là một chuỗi trên bảng chữ cái có kích thước $2$.
Cũng lưu ý rằng thuật toán này chỉ sắp xếp các ca thay đổi chu kỳ.
Như đã đề cập ở phần đầu của phần này, chúng ta có thể tạo thứ tự sắp xếp của các hậu tố bằng cách thêm một ký tự nhỏ hơn tất cả các ký tự khác của chuỗi và sắp xếp chuỗi kết quả này theo các dịch chuyển chu kỳ, ví dụ: bằng cách sắp xếp các dịch chuyển chu kỳ của $s + \$$.
Điều này rõ ràng sẽ cung cấp mảng hậu tố của $s$, tuy nhiên được thêm vào trước $|s|$.
```{.cpp file=suffix_array_construction}
vector<int> suffix_array_construction(string s) {
    s += "$";
    vector<int> sorted_shifts = sort_cyclic_shifts(s);
    sorted_shifts.erase(sorted_shifts.begin());
    return sorted_shifts;
}
```

## Ứng dụng
### Tìm độ dịch chu kỳ nhỏ nhất
Thuật toán ở trên sắp xếp tất cả các dịch chuyển theo chu kỳ (không thêm ký tự vào chuỗi) và do đó $p[0]$ đưa ra vị trí của dịch chuyển theo chu kỳ nhỏ nhất.
### Tìm chuỗi con trong chuỗi
Nhiệm vụ là tìm chuỗi $s$ bên trong một số văn bản $t$ trực tuyến - chúng tôi biết trước văn bản $t$, nhưng không biết chuỗi $s$.
Chúng ta có thể tạo mảng hậu tố cho văn bản $t$ trong thời gian $O(|t| \log |t|)$.
Bây giờ chúng ta có thể tìm chuỗi con $s$ theo cách sau.
Sự xuất hiện của $s$ phải là tiền tố của một số hậu tố từ $t$.
Vì chúng tôi đã sắp xếp tất cả các hậu tố nên chúng tôi có thể thực hiện tìm kiếm nhị phân cho $s$ trong $p$.
Việc so sánh hậu tố hiện tại và chuỗi con $s$ trong tìm kiếm nhị phân có thể được thực hiện trong thời gian $O(|s|)$, do đó độ phức tạp của việc tìm chuỗi con là $O(|s| \log |t|)$.
Cũng lưu ý rằng nếu chuỗi con xuất hiện nhiều lần trong $t$ thì tất cả các lần xuất hiện sẽ nằm cạnh nhau trong $p$.
Do đó, số lần xuất hiện có thể được tìm thấy bằng tìm kiếm nhị phân thứ hai và tất cả các lần xuất hiện có thể được in ra dễ dàng.
### So sánh hai chuỗi con của một chuỗi
Chúng tôi muốn có thể so sánh hai chuỗi con có cùng độ dài của một chuỗi nhất định $s$ trong thời gian $O(1)$, tức là kiểm tra xem chuỗi con thứ nhất có nhỏ hơn chuỗi con thứ hai hay không.
Để làm điều này, chúng tôi xây dựng mảng hậu tố theo thời gian $O(|s| \log |s|)$ và lưu trữ tất cả các kết quả trung gian của các lớp tương đương $c[]$.
Sử dụng thông tin này, chúng ta có thể so sánh hai chuỗi con bất kỳ có độ dài bằng lũy thừa hai trong O(1):
đối với điều này, chỉ cần so sánh các lớp tương đương của cả hai chuỗi con là đủ.
Bây giờ chúng tôi muốn khái quát hóa phương thức này thành các chuỗi con có độ dài tùy ý.
Hãy so sánh hai chuỗi con có độ dài $l$ với các chỉ số bắt đầu là $i$ và $j$.
Chúng tôi tìm thấy độ dài lớn nhất của khối được đặt bên trong chuỗi con có độ dài này: $k$ lớn nhất sao cho $2^k \le l$.
Khi đó việc so sánh hai chuỗi con có thể được thay thế bằng cách so sánh hai khối chồng chéo có độ dài $2^k$:
trước tiên bạn cần so sánh hai khối bắt đầu tại $i$ và $j$, và nếu chúng bằng nhau thì so sánh hai khối kết thúc ở vị trí $i + l - 1$ và $j + l - 1$:
$$\dots
\overbrace{\underbrace{s_i \dots s_{i+l-2^k} \dots s_{i+2^k-1}}_{2^k} \dots s_{i+l-1}}^{\text{first}}
\dots
\overbrace{\underbrace{s_j \dots s_{j+l-2^k} \dots s_{j+2^k-1}}_{2^k} \dots s_{j+l-1}}^{\text{giây}}\dots$$

$$\dots
\overbrace{s_i \dots \underbrace{s_{i+l-2^k} \dots s_{i+2^k-1} \dots s_{i+l-1}}_{2^k}}^{\text{first}}
\dots
\overbrace{s_j \dots \underbrace{s_{j+l-2^k} \dots s_{j+2^k-1} \dots s_{j+l-1}}_{2^k}}^{\text{second}}\dots$$

Đây là cách thực hiện so sánh.
Lưu ý rằng giả định rằng hàm được gọi với $k$ đã được tính toán.
$k$ có thể được tính toán bằng $\lfloor \log l \rfloor$, nhưng sẽ hiệu quả hơn khi tính toán trước tất cả các giá trị $k$ cho mỗi $l$.
Ví dụ: xem bài viết về [Bảng thưa](../data_structures/sparse-table.md), sử dụng ý tưởng tương tự và tính toán tất cả các giá trị $\log$.
```cpp
int compare(int i, int j, int l, int k) {
    pair<int, int> a = {c[k][i], c[k][(i+l-(1 << k))%n]};
    pair<int, int> b = {c[k][j], c[k][(j+l-(1 << k))%n]};
    return a == b ? 0 : a < b ? -1 : 1;
}
```

### Tiền tố chung dài nhất của hai chuỗi con có bộ nhớ bổ sung
Đối với một chuỗi $s$ nhất định, chúng tôi muốn tính tiền tố chung dài nhất (**LCP**) của hai hậu tố tùy ý với vị trí $i$ và $j$.
Phương pháp được mô tả ở đây sử dụng bộ nhớ bổ sung $O(|s| \log |s|)$.
Một cách tiếp cận hoàn toàn khác sẽ chỉ sử dụng một lượng bộ nhớ tuyến tính sẽ được mô tả trong phần tiếp theo.
Chúng tôi xây dựng mảng hậu tố trong thời gian $O(|s| \log |s|)$ và ghi nhớ các kết quả trung gian của mảng $c[]$ từ mỗi lần lặp.
Hãy tính LCP cho hai hậu tố bắt đầu tại $i$ và $j$.
Chúng ta có thể so sánh hai chuỗi con bất kỳ có độ dài bằng lũy ​​thừa hai trong $O(1)$.
Để làm điều này, chúng tôi so sánh các chuỗi theo lũy thừa hai (từ lũy thừa cao nhất đến lũy thừa thấp nhất) và nếu các chuỗi con có độ dài này giống nhau thì chúng tôi thêm độ dài bằng nhau vào câu trả lời và tiếp tục kiểm tra LCP ở bên phải của phần bằng nhau, tức là $i$ và $j$ được cộng theo lũy thừa hiện tại của hai.
```cpp
int lcp(int i, int j) {
    int ans = 0;
    for (int k = log_n; k >= 0; k--) {
        if (c[k][i % n] == c[k][j % n]) {
            ans += 1 << k;
            i += 1 << k;
            j += 1 << k;
        }
    }
    return ans;
}
```

Ở đây `log_n` biểu thị một hằng số bằng logarit của $n$ trong cơ số $2$ được làm tròn xuống.
### Tiền tố chung dài nhất của hai chuỗi con không có bộ nhớ bổ sung
Chúng ta có nhiệm vụ tương tự như ở phần trước.
Chúng tôi đã tính toán tiền tố chung dài nhất (**LCP**) cho hai hậu tố của chuỗi $s$.
Không giống như phương pháp trước, phương pháp này sẽ chỉ sử dụng bộ nhớ $O(|s|)$.
Kết quả của quá trình tiền xử lý sẽ là một mảng (bản thân mảng này là nguồn thông tin quan trọng về chuỗi và do đó cũng được sử dụng để giải quyết các tác vụ khác).
Các truy vấn LCP có thể được trả lời bằng cách thực hiện các truy vấn RMQ (phạm vi truy vấn tối thiểu) trong mảng này, do đó, đối với các cách triển khai khác nhau, có thể đạt được thời gian truy vấn logarit và thậm chí không đổi.
Cơ sở cho thuật toán này là ý tưởng sau:
chúng tôi sẽ tính toán tiền tố chung dài nhất cho mỗi cặp ** của các hậu tố liền kề theo thứ tự được sắp xếp**.
Nói cách khác, chúng ta xây dựng một mảng $\text{lcp}[0 \dots n-2]$, trong đó $\text{lcp}[i]$ bằng độ dài của tiền tố chung dài nhất trong các hậu tố bắt đầu từ $p[i]$ và $p[i+1]$.
Mảng này sẽ cho chúng ta câu trả lời cho hai hậu tố liền kề bất kỳ của chuỗi.
Khi đó, câu trả lời cho hai hậu tố tùy ý, không nhất thiết phải là các hậu tố lân cận, có thể thu được từ mảng này.
Trong thực tế, yêu cầu là tính LCP của các hậu tố $p[i]$ và $p[j]$.
Khi đó câu trả lời cho truy vấn này sẽ là $\min(lcp[i],~ lcp[i+1],~ \dots,~ lcp[j-1])$.
Do đó, nếu chúng ta có một mảng $\text{lcp}$ như vậy thì vấn đề sẽ giảm xuống còn [RMQ](../sequences/rmq.md), có nhiều giải pháp khác nhau với độ phức tạp khác nhau.
Vì vậy nhiệm vụ chính là phải **build** mảng $\text{lcp}$ này.
Chúng tôi sẽ sử dụng thuật toán ** của **Kasai, thuật toán này có thể tính toán mảng này trong thời gian $O(n)$.
Chúng ta hãy xem xét hai hậu tố liền kề theo thứ tự được sắp xếp (thứ tự của mảng hậu tố).
Đặt vị trí bắt đầu của chúng là $i$ và $j$ và $\text{lcp}$ của chúng bằng $k > 0$.
Nếu chúng ta loại bỏ chữ cái đầu tiên của cả hai hậu tố - tức là chúng ta lấy các hậu tố $i+1$ và $j+1$ - thì rõ ràng $\text{lcp}$ của hai hậu tố này là $k - 1$.
Tuy nhiên, chúng tôi không thể sử dụng giá trị này và ghi nó vào mảng $\text{lcp}$, vì hai hậu tố này có thể không nằm cạnh nhau theo thứ tự được sắp xếp.
Hậu tố $i+1$ tất nhiên sẽ nhỏ hơn hậu tố $j+1$, nhưng có thể có một số hậu tố giữa chúng.
Tuy nhiên, vì chúng ta biết rằng LCP giữa hai hậu tố là giá trị tối thiểu của tất cả các chuyển đổi, nên chúng ta cũng biết rằng LCP giữa hai cặp bất kỳ trong khoảng đó ít nhất phải bằng $k-1$, đặc biệt là giữa $i+1$ và hậu tố tiếp theo.
Và có thể nó có thể lớn hơn.
Bây giờ chúng ta đã có thể thực hiện thuật toán.
Chúng ta sẽ lặp lại các hậu tố theo thứ tự độ dài của chúng. Bằng cách này, chúng ta có thể sử dụng lại giá trị cuối cùng $k$, vì việc chuyển từ hậu tố $i$ sang hậu tố $i+1$ hoàn toàn giống với việc xóa chữ cái đầu tiên.
Chúng ta sẽ cần một mảng bổ sung $\text{rank}$, mảng này sẽ cung cấp cho chúng ta vị trí của một hậu tố trong danh sách các hậu tố được sắp xếp.
```{.cpp file=suffix_array_lcp_construction}
vector<int> lcp_construction(string const& s, vector<int> const& p) {
    int n = s.size();
    vector<int> rank(n, 0);
    for (int i = 0; i < n; i++)
        rank[p[i]] = i;

    int k = 0;
    vector<int> lcp(n-1, 0);
    for (int i = 0; i < n; i++) {
        if (rank[i] == n - 1) {
            k = 0;
            continue;
        }
        int j = p[rank[i] + 1];
        while (i + k < n && j + k < n && s[i+k] == s[j+k])
            k++;
        lcp[rank[i]] = k;
        if (k)
            k--;
    }
    return lcp;
}
```

Có thể dễ dàng nhận thấy rằng chúng tôi giảm $k$ nhiều nhất là $O(n)$ lần (mỗi lần lặp nhiều nhất một lần, ngoại trừ $\text{rank}[i] == n-1$, trong đó chúng tôi trực tiếp đặt lại thành $0$) và LCP giữa hai chuỗi tối đa là $n-1$, chúng tôi cũng sẽ chỉ tăng $k$ $O(n)$ lần.
Do đó, thuật toán chạy trong thời gian $O(n)$.
### Số lượng chuỗi con khác nhau
Chúng tôi xử lý trước chuỗi $s$ bằng cách tính toán mảng hậu tố và mảng LCP.
Sử dụng thông tin này chúng ta có thể tính toán số lượng chuỗi con khác nhau trong chuỗi.
Để làm điều này, chúng ta sẽ xem xét chuỗi con **new** nào bắt đầu ở vị trí $p[0]$, sau đó là $p[1]$, v.v.
Trong thực tế, chúng tôi lấy các hậu tố theo thứ tự được sắp xếp và xem tiền tố nào cung cấp chuỗi con mới.
Vì vậy, chúng tôi sẽ không vô tình bỏ qua bất kỳ điều gì.
Vì các hậu tố đã được sắp xếp nên rõ ràng hậu tố $p[i]$ hiện tại sẽ cung cấp chuỗi con mới cho tất cả các tiền tố của nó, ngoại trừ các tiền tố trùng với hậu tố $p[i-1]$.
Do đó, tất cả các tiền tố của nó ngoại trừ tiền tố $\text{lcp}[i-1]$ đầu tiên.
Vì độ dài của hậu tố hiện tại là $n - p[i]$ nên tiền tố mới $n - p[i] - \text{lcp}[i-1]$ bắt đầu tại $p[i]$.
Tổng hợp tất cả các hậu tố, chúng ta có câu trả lời cuối cùng:
$$\sum_{i=0}^{n-1} (n - p[i]) - \sum_{i=0}^{n-2} \text{lcp}[i] = \frac{n^2 + n}{2} - \sum_{i=0}^{n-2} \text{lcp}[i]$$

## Bài tập thực hành
* [Uva 760 - Giải trình tự DNA](http://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&category=24&page=show_problem&problem=701)
* [Uva 1223 - Trình chỉnh sửa](http://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&category=24&page=show_problem&problem=3664)
* [Codechef - Tandem](https://www.codechef.com/problems/TANDEM)
* [Codechef - Chuỗi con và sự lặp lại](https://www.codechef.com/problems/ANUSAR)
* [Codechef - Dây vướng víu](https://www.codechef.com/problems/TANGLED)
* [Codeforces - Chuỗi sao Hỏa](http://codeforces.com/problemset/problem/149/E)
* [Codeforces - Chú voi nhỏ và những sợi dây](http://codeforces.com/problemset/problem/204/E)
* [SPOJ - Ada và Terramorphing](http://www.spoj.com/problems/ADAPHOTO/)
* [SPOJ - Ada và chuỗi con](http://www.spoj.com/problems/ADASTRNG/)
* [UVA - 1227 - Gen không đổi dài nhất](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=3668)
* [SPOJ - Chuỗi con chung dài nhất](http://www.spoj.com/problems/LCS/en/)
* [UVA 11512 - GATTACA](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2507)
* [LA 7502 - Hậu tố và Bảng màu](https://vjudge.net/problem/UVALive-7502)
* [GYM - Por Costel và Ủy ban kiểm duyệt](http://codeforces.com/gym/100923/problem/D)
* [UVA 1254 - Top 10](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=3695)
* [UVA 12191 - Khôi phục tệp](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=3343)
* [UVA 12206 - Người ngoài hành tinh nói lắp](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=3358)
* [Codechef - Jarvis và LCP](https://www.codechef.com/problems/INSQ16F)
* [LA 3943 - Thư thích](https://vjudge.net/problem/UVALive-3943)
* [UVA 11107 - Các dạng sống](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2048)
* [UVA 12974 - Dây tinh tế](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&category=862&page=show_problem&problem=4853)
* [UVA 10526 - Sở hữu trí tuệ](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=1467)
* [UVA 12338 - Cặp chống vần](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=3760)
* [UVA 12191 - Khôi phục tệp](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=3343)
* [SPOJ - Mảng hậu tố](http://www.spoj.com/problems/SARRAY/)
* [LA 4513 - Người ngoài hành tinh nói lắp](https://vjudge.net/problem/UVALive-4513)
* [SPOJ - LCS2](http://www.spoj.com/problems/LCS2/)
* [Codeforces - Tin giả (cứng)](http://codeforces.com/contest/802/problem/I)
* [SPOJ - Chuỗi con Commong dài nhất](http://www.spoj.com/problems/LONGCS/)
* [SPOJ - Tìm kiếm chuỗi con từ điển](http://www.spoj.com/problems/SUBLEX/)
* [Codeforces - Chỉ số bị cấm](http://codeforces.com/contest/873/problem/F)* [Codeforces - Mật khẩu phức tạp và thông minh](http://codeforces.com/contest/30/problem/E)
* [LA 6856 - Vòng tròn chữ số](https://vjudge.net/problem/UVALive-6856)