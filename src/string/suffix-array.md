---
tags:
  - Translated
e_maxx_link: suffix_array
---

# Mảng hậu tố { #suffix-array }

## Định nghĩa { #definition }

Cho $s$ là một xâu độ dài $n$. Hậu tố thứ $i$ của $s$ là xâu con $s[i \ldots n - 1]$.

**Mảng hậu tố** (suffix array) chứa các số nguyên là **chỉ số bắt đầu** của mọi hậu tố của một xâu cho trước, sau khi các hậu tố đó đã được sắp xếp.

Lấy ví dụ xâu $s = abaab$.
Tất cả các hậu tố là

$$\begin{array}{ll}
0. & abaab \\
1. & baab \\
2. & aab \\
3. & ab \\
4. & b
\end{array}$$

Sau khi sắp xếp các xâu này:

$$\begin{array}{ll}
2. & aab \\
3. & ab \\
0. & abaab \\
4. & b \\
1. & baab
\end{array}$$

Vậy mảng hậu tố của $s$ là $(2,~ 3,~ 0,~ 4,~ 1)$.

Là một cấu trúc dữ liệu, nó được dùng rộng rãi trong các lĩnh vực như nén dữ liệu, tin sinh học và nói chung là mọi lĩnh vực có liên quan đến xâu và các bài toán so khớp xâu.

## Xây dựng { #construction }

### Cách làm $O(n^2 \log n)$ { #on2-log-n-approach data-toc-label="Cách làm O(n^2 log n)" }

Đây là cách làm ngây thơ nhất.
Lấy tất cả các hậu tố rồi sắp xếp chúng bằng quicksort hoặc mergesort, đồng thời giữ lại chỉ số ban đầu của chúng.
Sắp xếp dùng $O(n \log n)$ phép so sánh, và vì so sánh hai xâu tốn thêm $O(n)$ thời gian, ta được độ phức tạp cuối cùng là $O(n^2 \log n)$.

### Cách làm $O(n \log n)$ { #on-log-n-approach data-toc-label="Cách làm O(n log n)" }

Nói cho chặt chẽ, thuật toán sau đây không sắp xếp các hậu tố mà sắp xếp các xâu dịch vòng (cyclic shift) của một xâu.
Tuy nhiên từ đó ta rất dễ suy ra thuật toán sắp xếp hậu tố:
chỉ cần thêm vào cuối xâu một ký tự bất kỳ nhỏ hơn mọi ký tự của xâu.
Người ta thường dùng ký hiệu \$.
Khi đó thứ tự của các xâu dịch vòng đã sắp xếp tương đương với thứ tự của các hậu tố đã sắp xếp, như minh họa dưới đây với xâu $dabbb$.

$$\begin{array}{lll}
1. & abbb\$d & abbb \\
4. & b\$dabb & b \\
3. & bb\$dab & bb \\
2. & bbb\$da & bbb \\
0. & dabbb\$ & dabbb
\end{array}$$

Vì sẽ sắp xếp các xâu dịch vòng, ta sẽ xét các **xâu con vòng** (cyclic substring).
Ta dùng ký hiệu $s[i \dots j]$ cho xâu con của $s$ ngay cả khi $i > j$.
Trong trường hợp này, ý ta muốn nói đến xâu $s[i \dots n-1] + s[0 \dots j]$.
Ngoài ra, mọi chỉ số đều được lấy theo modulo độ dài của $s$, và để đơn giản ta sẽ không viết phép modulo.

Thuật toán ta bàn đến sẽ thực hiện $\lceil \log n \rceil + 1$ lần lặp.
Ở lần lặp thứ $k$ ($k = 0 \dots \lceil \log n \rceil$), ta sắp xếp $n$ xâu con vòng của $s$ có độ dài $2^k$.
Sau lần lặp thứ $\lceil \log n \rceil$, các xâu con độ dài $2^{\lceil \log n \rceil} \ge n$ đã được sắp xếp, nên điều này tương đương với việc đã sắp xếp toàn bộ các xâu dịch vòng.

Ở mỗi lần lặp của thuật toán, ngoài hoán vị $p[0 \dots n-1]$, trong đó $p[i]$ là chỉ số của xâu con thứ $i$ (bắt đầu tại $i$ và có độ dài $2^k$) theo thứ tự đã sắp xếp, ta còn duy trì một mảng $c[0 \dots n-1]$, trong đó $c[i]$ ứng với **lớp tương đương** mà xâu con đó thuộc về.
Lý do là một số xâu con sẽ giống hệt nhau, và thuật toán cần đối xử với chúng như nhau.
Để tiện, các lớp được đánh số bắt đầu từ không.
Ngoài ra, các số $c[i]$ được gán sao cho chúng giữ được thông tin về thứ tự:
nếu một xâu con nhỏ hơn xâu con kia thì nhãn lớp của nó cũng phải nhỏ hơn.
Số lớp tương đương được lưu trong biến $\text{classes}$.

<!-- vi:them -->
> **Ghi chú của người dịch:** Nói chính xác: $p[i]$ là vị trí bắt đầu của xâu con đứng thứ $i$ trong thứ tự đã sắp xếp, còn $c[i]$ là lớp của xâu con bắt đầu tại vị trí $i$.
<!-- /vi:them -->

Hãy xem một ví dụ.
Xét xâu $s = aaba$.
Các xâu con vòng cùng các mảng $p[]$ và $c[]$ tương ứng ở mỗi lần lặp như sau:

$$\begin{array}{cccc}
0: & (a,~ a,~ b,~ a) & p = (0,~ 1,~ 3,~ 2) & c = (0,~ 0,~ 1,~ 0)\\
1: & (aa,~ ab,~ ba,~ aa) & p = (0,~ 3,~ 1,~ 2) & c = (0,~ 1,~ 2,~ 0)\\
2: & (aaba,~ abaa,~ baaa,~ aaab) & p = (3,~ 0,~ 1,~ 2) & c = (1,~ 2,~ 3,~ 0)\\
\end{array}$$

Đáng chú ý là các giá trị của $p[]$ có thể khác.
Ví dụ ở lần lặp thứ $0$, mảng này cũng có thể là $p = (3,~ 1,~ 0,~ 2)$ hoặc $p = (3,~ 0,~ 1,~ 2)$.
Mọi phương án này đều hoán vị các xâu con thành một thứ tự đã sắp xếp.
Vì vậy tất cả đều hợp lệ.
Trong khi đó mảng $c[]$ là cố định, không thể có sự nhập nhằng.

Bây giờ ta tập trung vào cài đặt của thuật toán.
Ta sẽ viết một hàm nhận xâu $s$ và trả về hoán vị ứng với các xâu dịch vòng đã sắp xếp.

```{.cpp file=suffix_array_sort_cyclic1}
vector<int> sort_cyclic_shifts(string const& s) {
    int n = s.size();
    const int alphabet = 256;
```

Lúc đầu (ở **lần lặp thứ $0$**) ta phải sắp xếp các xâu con vòng độ dài $1$, tức là phải sắp xếp mọi ký tự của xâu và chia chúng vào các lớp tương đương (các ký hiệu giống nhau được gán vào cùng một lớp).
Việc này làm được đơn giản, chẳng hạn bằng **sắp xếp đếm** (counting sort).
Với mỗi ký tự, ta đếm số lần nó xuất hiện trong xâu, rồi dùng thông tin này để tạo mảng $p[]$.
Sau đó ta duyệt mảng $p[]$ và dựng $c[]$ bằng cách so sánh các ký tự kề nhau.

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

Bây giờ ta phải nói về bước lặp.
Giả sử ta đã thực hiện bước thứ $k-1$ và đã tính được các mảng $p[]$ và $c[]$ cho bước đó.
Ta muốn tính các giá trị cho bước thứ $k$ trong $O(n)$ thời gian.
Vì bước này được thực hiện $O(\log n)$ lần, toàn bộ thuật toán sẽ có độ phức tạp thời gian $O(n \log n)$.

Để làm vậy, hãy để ý rằng mỗi xâu con vòng độ dài $2^k$ gồm hai xâu con độ dài $2^{k-1}$, mà ta có thể so sánh với nhau trong $O(1)$ nhờ thông tin từ pha trước - các giá trị lớp tương đương $c[]$.
Như vậy, với hai xâu con độ dài $2^k$ bắt đầu tại vị trí $i$ và $j$, mọi thông tin cần để so sánh chúng nằm trong hai cặp $(c[i],~ c[i + 2^{k-1}])$ và $(c[j],~ c[j + 2^{k-1}])$.

$$\dots
\overbrace{
\underbrace{s_i \dots s_{i+2^{k-1}-1}}_{\text{độ dài} = 2^{k-1},~ \text{lớp} = c[i]}
\quad
\underbrace{s_{i+2^{k-1}} \dots s_{i+2^k-1}}_{\text{độ dài} = 2^{k-1},~ \text{lớp} = c[i + 2^{k-1}]}
}^{\text{độ dài} = 2^k}
\dots
\overbrace{
\underbrace{s_j \dots s_{j+2^{k-1}-1}}_{\text{độ dài} = 2^{k-1},~ \text{lớp} = c[j]}
\quad
\underbrace{s_{j+2^{k-1}} \dots s_{j+2^k-1}}_{\text{độ dài} = 2^{k-1},~ \text{lớp} = c[j + 2^{k-1}]}
}^{\text{độ dài} = 2^k}
\dots
$$

Điều này cho ta một lời giải rất đơn giản:
**sắp xếp** các xâu con độ dài $2^k$ **theo các cặp số này**.
Ta sẽ được thứ tự $p[]$ cần tìm.
Tuy nhiên một phép sắp xếp thông thường chạy trong $O(n \log n)$ thời gian, và ta không hài lòng với điều đó.
Cách này chỉ cho ta một thuật toán dựng mảng hậu tố trong $O(n \log^2 n)$ thời gian.

Làm sao để sắp xếp các cặp như vậy một cách nhanh chóng?
Vì các phần tử của cặp không vượt quá $n$, ta có thể lại dùng sắp xếp đếm.
Tuy nhiên sắp xếp các cặp bằng sắp xếp đếm chưa phải cách hiệu quả nhất.
Để có hằng số ẩn tốt hơn trong độ phức tạp, ta sẽ dùng một mẹo khác.

Ở đây ta dùng kỹ thuật làm nền tảng cho **radix sort**: để sắp xếp các cặp, trước tiên ta sắp xếp theo phần tử thứ hai, rồi theo phần tử thứ nhất (bằng một phép sắp xếp ổn định, tức là sắp xếp mà không phá vỡ thứ tự tương đối của các phần tử bằng nhau).
Mà các phần tử thứ hai thì đã được sắp xếp ở lần lặp trước.
Do đó, để sắp xếp các cặp theo phần tử thứ hai, ta chỉ cần trừ $2^{k-1}$ vào các chỉ số trong $p[]$ (ví dụ, nếu xâu con nhỏ nhất độ dài $2^{k-1}$ bắt đầu tại vị trí $i$ thì xâu con độ dài $2^k$ có nửa sau nhỏ nhất bắt đầu tại $i - 2^{k-1}$).

Vậy chỉ bằng các phép trừ đơn giản, ta đã sắp xếp được các phần tử thứ hai của các cặp trong $p[]$.
Bây giờ ta cần thực hiện một phép sắp xếp ổn định theo phần tử thứ nhất.
Như đã nói, việc này làm được bằng sắp xếp đếm.

Việc còn lại chỉ là tính các lớp tương đương $c[]$, nhưng như trước, ta chỉ cần duyệt hoán vị $p[]$ đã sắp xếp và so sánh các cặp kề nhau.

Đây là phần cài đặt còn lại.
Ta dùng các mảng tạm $pn[]$ và $cn[]$ để lưu hoán vị theo phần tử thứ hai và các chỉ số lớp tương đương mới.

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
Thuật toán cần $O(n \log n)$ thời gian và $O(n)$ bộ nhớ. Để đơn giản, ta dùng toàn bộ bảng mã ASCII làm bảng chữ cái.

Nếu biết xâu chỉ chứa một tập con ký tự, chẳng hạn chỉ có chữ cái thường, thì có thể tối ưu cài đặt, nhưng mức lợi nhiều khả năng không đáng kể, vì kích thước bảng chữ cái chỉ quan trọng ở lần lặp đầu tiên. Mọi lần lặp khác phụ thuộc vào số lớp tương đương, con số này có thể nhanh chóng đạt đến $O(n)$ kể cả khi ban đầu là xâu trên bảng chữ cái kích thước $2$.

Cũng lưu ý rằng thuật toán này chỉ sắp xếp các xâu dịch vòng.
Như đã nói ở đầu mục này, ta có thể có thứ tự sắp xếp của các hậu tố bằng cách thêm một ký tự nhỏ hơn mọi ký tự khác của xâu, rồi sắp xếp xâu thu được theo các phép dịch vòng, chẳng hạn bằng cách sắp xếp các xâu dịch vòng của $s + \$$.
Cách này hiển nhiên cho mảng hậu tố của $s$, có điều ở đầu có thêm $|s|$.

```{.cpp file=suffix_array_construction}
vector<int> suffix_array_construction(string s) {
    s += "$";
    vector<int> sorted_shifts = sort_cyclic_shifts(s);
    sorted_shifts.erase(sorted_shifts.begin());
    return sorted_shifts;
}
```

## Ứng dụng { #applications }

### Tìm xâu dịch vòng nhỏ nhất { #finding-the-smallest-cyclic-shift }

Thuật toán trên sắp xếp mọi xâu dịch vòng (không thêm ký tự nào vào xâu), do đó $p[0]$ cho vị trí của xâu dịch vòng nhỏ nhất.

### Tìm một xâu con trong xâu { #finding-a-substring-in-a-string }

Bài toán là tìm một xâu $s$ bên trong một văn bản $t$ theo kiểu trực tuyến (online) - ta biết trước văn bản $t$, nhưng không biết trước xâu $s$.
Ta có thể tạo mảng hậu tố cho văn bản $t$ trong $O(|t| \log |t|)$ thời gian.
Bây giờ ta tìm xâu con $s$ theo cách sau.
Mỗi lần xuất hiện của $s$ phải là tiền tố của một hậu tố nào đó của $t$.
Vì đã sắp xếp mọi hậu tố, ta có thể tìm kiếm nhị phân $s$ trong $p$.
Việc so sánh hậu tố đang xét với xâu con $s$ trong lúc tìm kiếm nhị phân làm được trong $O(|s|)$ thời gian, nên độ phức tạp để tìm xâu con là $O(|s| \log |t|)$.
Cũng để ý rằng nếu xâu con xuất hiện nhiều lần trong $t$ thì mọi lần xuất hiện sẽ nằm cạnh nhau trong $p$.
Vì vậy số lần xuất hiện có thể tìm được bằng một lần tìm kiếm nhị phân thứ hai, và mọi lần xuất hiện đều in ra được dễ dàng.

### So sánh hai xâu con của một xâu { #comparing-two-substrings-of-a-string }

Ta muốn so sánh được hai xâu con cùng độ dài của một xâu $s$ cho trước trong $O(1)$ thời gian, tức là kiểm tra xem xâu con thứ nhất có nhỏ hơn xâu con thứ hai không.

Để làm vậy, ta dựng mảng hậu tố trong $O(|s| \log |s|)$ thời gian và lưu mọi kết quả trung gian của các lớp tương đương $c[]$.

Nhờ thông tin này, ta có thể so sánh trong O(1) hai xâu con bất kỳ có độ dài là lũy thừa của hai:
muốn vậy chỉ cần so sánh lớp tương đương của hai xâu con.
Bây giờ ta muốn tổng quát hóa phương pháp này cho xâu con độ dài bất kỳ.

Hãy so sánh hai xâu con độ dài $l$ có chỉ số bắt đầu là $i$ và $j$.
Ta tìm độ dài lớn nhất của một khối nằm lọt trong một xâu con độ dài này: số $k$ lớn nhất sao cho $2^k \le l$.
Khi đó việc so sánh hai xâu con có thể thay bằng so sánh hai khối gối lên nhau độ dài $2^k$:
trước tiên so sánh hai khối bắt đầu tại $i$ và $j$, nếu chúng bằng nhau thì so sánh hai khối kết thúc tại vị trí $i + l - 1$ và $j + l - 1$:

$$\dots
\overbrace{\underbrace{s_i \dots s_{i+l-2^k} \dots s_{i+2^k-1}}_{2^k} \dots s_{i+l-1}}^{\text{thứ nhất}}
\dots
\overbrace{\underbrace{s_j \dots s_{j+l-2^k} \dots s_{j+2^k-1}}_{2^k} \dots s_{j+l-1}}^{\text{thứ hai}}
\dots$$

$$\dots
\overbrace{s_i \dots \underbrace{s_{i+l-2^k} \dots s_{i+2^k-1} \dots s_{i+l-1}}_{2^k}}^{\text{thứ nhất}}
\dots
\overbrace{s_j \dots \underbrace{s_{j+l-2^k} \dots s_{j+2^k-1} \dots s_{j+l-1}}_{2^k}}^{\text{thứ hai}}
\dots$$

Đây là cài đặt của phép so sánh.
Lưu ý rằng ta giả định hàm được gọi với $k$ đã tính sẵn.
$k$ có thể tính bằng $\lfloor \log l \rfloor$, nhưng hiệu quả hơn là tính trước mọi giá trị $k$ cho mọi $l$.
Chẳng hạn xem bài về [Sparse Table](../data_structures/sparse-table.md), bài đó dùng ý tưởng tương tự và tính mọi giá trị $\log$.

```cpp
int compare(int i, int j, int l, int k) {
    pair<int, int> a = {c[k][i], c[k][(i+l-(1 << k))%n]};
    pair<int, int> b = {c[k][j], c[k][(j+l-(1 << k))%n]};
    return a == b ? 0 : a < b ? -1 : 1;
}
```

### Tiền tố chung dài nhất của hai xâu con khi dùng thêm bộ nhớ { #longest-common-prefix-of-two-substrings-with-additional-memory }

Cho một xâu $s$, ta muốn tính tiền tố chung dài nhất (**LCP**) của hai hậu tố bất kỳ tại vị trí $i$ và $j$.

Phương pháp mô tả ở đây dùng thêm $O(|s| \log |s|)$ bộ nhớ.
Một cách tiếp cận hoàn toàn khác, chỉ dùng lượng bộ nhớ tuyến tính, được trình bày ở mục tiếp theo.

Ta dựng mảng hậu tố trong $O(|s| \log |s|)$ thời gian và ghi nhớ các kết quả trung gian của mảng $c[]$ ở mỗi lần lặp.

Hãy tính LCP của hai hậu tố bắt đầu tại $i$ và $j$.
Ta có thể so sánh trong $O(1)$ hai xâu con bất kỳ có độ dài bằng một lũy thừa của hai.
Để tính, ta so sánh các xâu theo các lũy thừa của hai (từ lũy thừa lớn nhất đến nhỏ nhất), và nếu hai xâu con độ dài này giống nhau thì ta cộng độ dài đó vào đáp án rồi tiếp tục tìm LCP ở bên phải phần bằng nhau, tức là $i$ và $j$ được cộng thêm lũy thừa của hai hiện tại.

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

Ở đây `log_n` là một hằng số bằng logarit cơ số $2$ của $n$ làm tròn xuống.

### Tiền tố chung dài nhất của hai xâu con không dùng thêm bộ nhớ { #longest-common-prefix-of-two-substrings-without-additional-memory }

Ta có cùng bài toán như ở mục trước.
Ta phải tính tiền tố chung dài nhất (**LCP**) của hai hậu tố của một xâu $s$.

Khác với phương pháp trước, phương pháp này chỉ dùng $O(|s|)$ bộ nhớ.
Kết quả của bước tiền xử lý là một mảng (bản thân nó là một nguồn thông tin quan trọng về xâu, và vì thế cũng được dùng để giải các bài toán khác).
Các truy vấn LCP có thể được trả lời bằng các truy vấn RMQ (truy vấn giá trị nhỏ nhất trên đoạn) trên mảng này, nên tùy cách cài đặt mà đạt được thời gian truy vấn logarit, thậm chí hằng số.

Cơ sở của thuật toán này là ý tưởng sau:
ta sẽ tính tiền tố chung dài nhất cho từng **cặp hậu tố kề nhau trong thứ tự đã sắp xếp**.
Nói cách khác, ta dựng mảng $\text{lcp}[0 \dots n-2]$, trong đó $\text{lcp}[i]$ bằng độ dài tiền tố chung dài nhất của hai hậu tố bắt đầu tại $p[i]$ và $p[i+1]$.
Mảng này cho ta đáp án với mọi cặp hậu tố kề nhau của xâu.
Sau đó, đáp án cho hai hậu tố bất kỳ, không nhất thiết kề nhau, có thể thu được từ mảng này.
Thật vậy, giả sử cần tính LCP của hai hậu tố $p[i]$ và $p[j]$.
Khi đó đáp án của truy vấn này là $\min(lcp[i],~ lcp[i+1],~ \dots,~ lcp[j-1])$.

Như vậy, nếu có mảng $\text{lcp}$ này thì bài toán quy về [RMQ](../sequences/rmq.md), một bài toán có rất nhiều lời giải khác nhau với các độ phức tạp khác nhau.

Vậy nhiệm vụ chính là **dựng** mảng $\text{lcp}$ này.
Ta sẽ dùng **thuật toán Kasai**, thuật toán này tính được mảng trên trong $O(n)$ thời gian.

Hãy xét hai hậu tố kề nhau trong thứ tự đã sắp xếp (thứ tự của mảng hậu tố).
Giả sử vị trí bắt đầu của chúng là $i$ và $j$, và $\text{lcp}$ của chúng bằng $k > 0$.
Nếu bỏ chữ cái đầu tiên của cả hai hậu tố - tức là lấy hai hậu tố $i+1$ và $j+1$ - thì rõ ràng $\text{lcp}$ của hai hậu tố này là $k - 1$.
Tuy nhiên ta không thể lấy giá trị này ghi vào mảng $\text{lcp}$, vì hai hậu tố này có thể không đứng cạnh nhau trong thứ tự đã sắp xếp.
Hậu tố $i+1$ dĩ nhiên nhỏ hơn hậu tố $j+1$, nhưng giữa chúng có thể có một số hậu tố khác.
Tuy nhiên, vì biết rằng LCP giữa hai hậu tố là giá trị nhỏ nhất trên mọi bước chuyển giữa chúng, ta cũng biết rằng LCP của cặp bất kỳ trong đoạn đó phải ít nhất là $k-1$, đặc biệt là giữa $i+1$ và hậu tố kế tiếp.
Và nó còn có thể lớn hơn.

Giờ thì ta đã có thể cài đặt thuật toán.
Ta sẽ duyệt các hậu tố theo thứ tự độ dài của chúng. Bằng cách này ta có thể dùng lại giá trị $k$ trước đó, vì đi từ hậu tố $i$ sang hậu tố $i+1$ đúng là bỏ đi chữ cái đầu tiên.
Ta cần thêm một mảng $\text{rank}$, cho biết vị trí của một hậu tố trong danh sách hậu tố đã sắp xếp.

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

Dễ thấy ta giảm $k$ nhiều nhất $O(n)$ lần (mỗi lần lặp nhiều nhất một lần, trừ khi $\text{rank}[i] == n-1$, lúc đó ta đặt thẳng nó về $0$), và LCP giữa hai xâu nhiều nhất là $n-1$, nên ta cũng chỉ tăng $k$ $O(n)$ lần.
Do đó thuật toán chạy trong $O(n)$ thời gian.

### Số xâu con khác nhau { #number-of-different-substrings }

Ta tiền xử lý xâu $s$ bằng cách tính mảng hậu tố và mảng LCP.
Nhờ thông tin này, ta có thể tính số xâu con khác nhau trong xâu.

Để làm vậy, ta sẽ xét xem những xâu con **mới** nào bắt đầu tại vị trí $p[0]$, rồi tại $p[1]$, và cứ thế.
Thực chất là ta lấy các hậu tố theo thứ tự đã sắp xếp và xem những tiền tố nào cho xâu con mới.
Nhờ vậy ta sẽ không vô tình bỏ sót xâu nào.

Vì các hậu tố đã được sắp xếp, rõ ràng hậu tố hiện tại $p[i]$ sẽ cho các xâu con mới ứng với mọi tiền tố của nó, trừ những tiền tố trùng với tiền tố của hậu tố $p[i-1]$.
Như vậy, đó là mọi tiền tố của nó trừ $\text{lcp}[i-1]$ tiền tố đầu tiên.
Vì độ dài của hậu tố hiện tại là $n - p[i]$, có $n - p[i] - \text{lcp}[i-1]$ tiền tố mới bắt đầu tại $p[i]$.
Lấy tổng trên mọi hậu tố, ta được đáp án cuối cùng:

$$\sum_{i=0}^{n-1} (n - p[i]) - \sum_{i=0}^{n-2} \text{lcp}[i] = \frac{n^2 + n}{2} - \sum_{i=0}^{n-2} \text{lcp}[i]$$

## Bài tập luyện tập { #practice-problems }

* [Uva 760 - DNA Sequencing](http://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&category=24&page=show_problem&problem=701)
* [Uva 1223 - Editor](http://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&category=24&page=show_problem&problem=3664)
* [Codechef - Tandem](https://www.codechef.com/problems/TANDEM)
* [Codechef - Substrings and Repetitions](https://www.codechef.com/problems/ANUSAR)
* [Codechef - Entangled Strings](https://www.codechef.com/problems/TANGLED)
* [Codeforces - Martian Strings](http://codeforces.com/problemset/problem/149/E)
* [Codeforces - Little Elephant and Strings](http://codeforces.com/problemset/problem/204/E)
* [SPOJ - Ada and Terramorphing](http://www.spoj.com/problems/ADAPHOTO/)
* [SPOJ - Ada and Substring](http://www.spoj.com/problems/ADASTRNG/)
* [UVA - 1227 - The longest constant gene](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=3668)
* [SPOJ - Longest Common Substring](http://www.spoj.com/problems/LCS/en/)
* [UVA 11512 - GATTACA](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2507)
* [LA 7502 - Suffixes and Palindromes](https://vjudge.net/problem/UVALive-7502)
* [GYM - Por Costel and the Censorship Committee](http://codeforces.com/gym/100923/problem/D)
* [UVA 1254 - Top 10](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=3695)
* [UVA 12191 - File Recover](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=3343)
* [UVA 12206 - Stammering Aliens](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=3358)
* [Codechef - Jarvis and LCP](https://www.codechef.com/problems/INSQ16F)
* [LA 3943 - Liking's Letter](https://vjudge.net/problem/UVALive-3943)
* [UVA 11107 - Life Forms](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2048)
* [UVA 12974 - Exquisite Strings](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&category=862&page=show_problem&problem=4853)
* [UVA 10526 - Intellectual Property](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=1467)
* [UVA 12338 - Anti-Rhyme Pairs](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=3760)
* [UVA 12191 - File Recover](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=3343)
* [SPOJ - Suffix Array](http://www.spoj.com/problems/SARRAY/)
* [LA 4513 - Stammering Aliens](https://vjudge.net/problem/UVALive-4513)
* [SPOJ - LCS2](http://www.spoj.com/problems/LCS2/)
* [Codeforces - Fake News (hard)](http://codeforces.com/contest/802/problem/I)
* [SPOJ - Longest Commong Substring](http://www.spoj.com/problems/LONGCS/)
* [SPOJ - Lexicographical Substring Search](http://www.spoj.com/problems/SUBLEX/)
* [Codeforces - Forbidden Indices](http://codeforces.com/contest/873/problem/F)
* [Codeforces - Tricky and Clever Password](http://codeforces.com/contest/30/problem/E)
* [LA 6856 - Circle of digits](https://vjudge.net/problem/UVALive-6856)
