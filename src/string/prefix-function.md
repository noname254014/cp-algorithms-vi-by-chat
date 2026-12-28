---
tags:
  - Translated
e_maxx_link: prefix_function
---

# Hàm tiền tố. Thuật toán Knuth–Morris–Pratt { #prefix-function-knuthmorrispratt-algorithm }

## Đặt vấn đề { #motivation }

Giả sử ta muốn tìm mọi lần xuất hiện của một xâu khác rỗng $s$ trong một văn bản $t$.
Bắt đầu từ vị trí $0$, ta so sánh $s[0]$ với $t[0]$, $s[1]$ với $t[1]$, và cứ thế, cho đến khi gặp chỗ không khớp hoặc khớp hết $s$.
Khi chuyển sang vị trí ứng viên tiếp theo, ta muốn tận dụng lại phần việc đã làm nhiều nhất có thể.

Giả sử ứng viên hiện tại bắt đầu tại $i$ và ta đã khớp đến hết vị trí $j$, tức là $t[i \dots j] = s[0 \dots j-i]$.
Sau khi gặp chỗ không khớp, hoặc sau khi báo một lần khớp trọn vẹn, một vị trí bắt đầu muộn hơn nằm trong đoạn này chỉ còn khả dĩ nếu hậu tố chồng lấn của $t[i \dots j]$ là một tiền tố của $s$.
Hậu tố dài nhất như vậy mà ngắn hơn cả đoạn cho ta vị trí bắt đầu sớm nhất chưa bị các ký tự đã khớp loại trừ; nếu nó rỗng thì vị trí đó là $j+1$.
Phép so sánh tiếp theo dùng $t[j+1]$ và ký tự của $s$ đứng sau tiền tố này, không cần kiểm tra lại phần chồng lấn.
Vì đoạn đã khớp bằng một tiền tố của $s$, các khả năng chồng lấn chỉ phụ thuộc vào $s$, không phụ thuộc vào $t$.
Hàm tiền tố ghi lại phần chồng lấn dài nhất như vậy cho mỗi tiền tố của $s$.

## Định nghĩa hàm tiền tố { #prefix-function-definition }

Cho một xâu $s$ độ dài $n$.
**Hàm tiền tố** của xâu này là một mảng $\pi$ độ dài $n$, trong đó $\pi[i]$ là độ dài của tiền tố dài nhất của $s$ trùng với một xâu con kết thúc tại vị trí $i$, không tính chính cả xâu con $s[0 \dots i]$.
Xâu trùng khớp đó là một **tiền tố thực sự** của $s[0 \dots i]$ (tiền tố ngắn hơn cả xâu con) đồng thời là hậu tố của nó.
Theo định nghĩa, $\pi[0] = 0$.

Về mặt toán học, định nghĩa của hàm tiền tố có thể viết như sau:

$$\pi[i] = \max_ {k = 0 \dots i} \{k : s[0 \dots k-1] = s[i-(k-1) \dots i] \}$$

Ví dụ, hàm tiền tố của xâu "abcabcd" là $[0, 0, 0, 1, 2, 3, 0]$, còn hàm tiền tố của xâu "aabaaab" là $[0, 1, 0, 1, 2, 2, 3]$.

## Thuật toán trực tiếp { #trivial-algorithm }

Thuật toán làm đúng theo định nghĩa của hàm tiền tố như sau:

```{.cpp file=prefix_slow}
vector<int> prefix_function(string s) {
    int n = (int)s.length();
    vector<int> pi(n);
    for (int i = 0; i < n; i++)
        for (int k = 0; k <= i; k++)
            if (s.substr(0, k) == s.substr(i-k+1, k))
                pi[i] = k;
    return pi;
}
```

Dễ thấy độ phức tạp của nó là $O(n^3)$, vẫn còn cải thiện được.

## Thuật toán hiệu quả { #efficient-algorithm }

Thuật toán này được Knuth và Pratt đề xuất, và được Morris tìm ra độc lập với họ, vào năm 1977.
Nó được dùng làm hàm chính của một thuật toán tìm xâu con.

### Tối ưu thứ nhất { #first-optimization }

Nhận xét quan trọng đầu tiên là giá trị của hàm tiền tố chỉ có thể tăng nhiều nhất một đơn vị.

Thật vậy, nếu ngược lại $\pi[i + 1] \gt \pi[i] + 1$, ta có thể lấy hậu tố kết thúc tại vị trí $i + 1$ có độ dài $\pi[i + 1]$ rồi bỏ ký tự cuối của nó.
Ta được một hậu tố kết thúc tại vị trí $i$ có độ dài $\pi[i + 1] - 1$, tốt hơn $\pi[i]$, tức là mâu thuẫn.

Hình minh họa sau đây cho thấy mâu thuẫn này.
Hậu tố thực sự dài nhất tại vị trí $i$ đồng thời là tiền tố có độ dài $2$, còn tại vị trí $i+1$ nó có độ dài $4$.
Do đó xâu $s_0 ~ s_1 ~ s_2 ~ s_3$ bằng xâu $s_{i-2} ~ s_{i-1} ~ s_i ~ s_{i+1}$, nghĩa là các xâu $s_0 ~ s_1 ~ s_2$ và $s_{i-2} ~ s_{i-1} ~ s_i$ cũng bằng nhau, nên $\pi[i]$ phải bằng $3$.

$$\underbrace{\overbrace{s_0 ~ s_1}^{\pi[i] = 2} ~ s_2 ~ s_3}_{\pi[i+1] = 4} ~ \dots ~ \underbrace{s_{i-2} ~ \overbrace{s_{i-1} ~ s_{i}}^{\pi[i] = 2} ~ s_{i+1}}_{\pi[i+1] = 4}$$

Vậy khi chuyển sang vị trí tiếp theo, giá trị hàm tiền tố chỉ có thể tăng một, giữ nguyên, hoặc giảm đi một lượng nào đó.
Riêng điều này đã cho phép giảm độ phức tạp của thuật toán xuống $O(n^2)$, vì trong một bước hàm tiền tố tăng nhiều nhất một.
Tổng cộng hàm có thể tăng nhiều nhất $n$ bước, và do đó cũng chỉ có thể giảm tổng cộng $n$ bước.
Nghĩa là ta chỉ phải thực hiện $O(n)$ phép so sánh xâu, và đạt độ phức tạp $O(n^2)$.

### Tối ưu thứ hai { #second-optimization }

Tiến xa hơn nữa, ta muốn loại bỏ các phép so sánh xâu.
Để làm được, ta phải dùng toàn bộ thông tin đã tính ở các bước trước.

Vậy ta hãy tính giá trị hàm tiền tố $\pi$ cho $i + 1$.
Nếu $s[i+1] = s[\pi[i]]$ thì ta khẳng định chắc chắn được rằng $\pi[i+1] = \pi[i] + 1$, vì ta đã biết hậu tố độ dài $\pi[i]$ tại vị trí $i$ bằng tiền tố độ dài $\pi[i]$.
Điều này lại được minh họa bằng một ví dụ.

$$\underbrace{\overbrace{s_0 ~ s_1 ~ s_2}^{\pi[i]} ~ \overbrace{s_3}^{s_3 = s_{i+1}}}_{\pi[i+1] = \pi[i] + 1} ~ \dots ~ \underbrace{\overbrace{s_{i-2} ~ s_{i-1} ~ s_{i}}^{\pi[i]} ~ \overbrace{s_{i+1}}^{s_3 = s_{i + 1}}}_{\pi[i+1] = \pi[i] + 1}$$

Nếu không phải như vậy, $s[i+1] \neq s[\pi[i]]$, thì ta phải thử một xâu ngắn hơn.
Để tăng tốc, ta muốn chuyển ngay đến độ dài lớn nhất $j \lt \pi[i]$ mà tính chất tiền tố tại vị trí $i$ vẫn đúng, tức là $s[0 \dots j-1] = s[i-j+1 \dots i]$:

$$\overbrace{\underbrace{s_0 ~ s_1}_j ~ s_2 ~ s_3}^{\pi[i]} ~ \dots ~ \overbrace{s_{i-3} ~ s_{i-2} ~ \underbrace{s_{i-1} ~ s_{i}}_j}^{\pi[i]} ~ s_{i+1}$$

Thật vậy, nếu tìm được độ dài $j$ như thế thì ta lại chỉ cần so sánh hai ký tự $s[i+1]$ và $s[j]$.
Nếu chúng bằng nhau thì ta gán $\pi[i+1] = j + 1$.
Nếu không, ta phải tìm giá trị lớn nhất nhỏ hơn $j$ mà tính chất tiền tố đúng, và cứ thế.
Có thể quá trình này kéo dài đến khi $j = 0$.
Khi đó nếu $s[i+1] = s[0]$ thì ta gán $\pi[i+1] = 1$, ngược lại $\pi[i+1] = 0$.

Vậy ta đã có sơ đồ chung của thuật toán.
Câu hỏi duy nhất còn lại là làm sao tìm các độ dài $j$ một cách hiệu quả.
Tóm lại:
với độ dài hiện tại $j$ tại vị trí $i$ mà tính chất tiền tố đúng, tức là $s[0 \dots j-1] = s[i-j+1 \dots i]$, ta muốn tìm $k \lt j$ lớn nhất mà tính chất tiền tố cũng đúng.

$$\overbrace{\underbrace{s_0 ~ s_1}_k ~ s_2 ~ s_3}^j ~ \dots ~ \overbrace{s_{i-3} ~ s_{i-2} ~ \underbrace{s_{i-1} ~ s_{i}}_k}^j ~s_{i+1}$$

Hình minh họa cho thấy đó phải là giá trị $\pi[j-1]$, mà ta đã tính từ trước.

### Thuật toán hoàn chỉnh { #final-algorithm }

Vậy cuối cùng ta xây dựng được một thuật toán không thực hiện phép so sánh xâu nào và chỉ thực hiện $O(n)$ thao tác.

Quy trình cuối cùng như sau:

- Ta tính các giá trị tiền tố $\pi[i]$ trong một vòng lặp từ $i = 1$ đến $i = n-1$ ($\pi[0]$ chỉ đơn giản được gán bằng $0$).
- Để tính giá trị $\pi[i]$ hiện tại, ta đặt biến $j$ là độ dài của hậu tố tốt nhất cho $i-1$. Ban đầu $j = \pi[i-1]$.
- Kiểm tra xem hậu tố độ dài $j+1$ có cũng là tiền tố không bằng cách so sánh $s[j]$ và $s[i]$.
Nếu chúng bằng nhau thì ta gán $\pi[i] = j + 1$, ngược lại ta giảm $j$ xuống $\pi[j-1]$ và lặp lại bước này.
- Nếu đã đến độ dài $j = 0$ mà vẫn chưa khớp thì ta gán $\pi[i] = 0$ và chuyển sang chỉ số tiếp theo $i + 1$.

### Cài đặt { #implementation }

Cài đặt thu được ngắn gọn và giàu sức diễn đạt đến bất ngờ.

```{.cpp file=prefix_fast}
vector<int> prefix_function(string s) {
    int n = (int)s.length();
    vector<int> pi(n);
    for (int i = 1; i < n; i++) {
        int j = pi[i-1];
        while (j > 0 && s[i] != s[j])
            j = pi[j-1];
        if (s[i] == s[j])
            j++;
        pi[i] = j;
    }
    return pi;
}
```

Đây là một thuật toán **trực tuyến** (online), nghĩa là nó xử lý dữ liệu ngay khi dữ liệu đến - ví dụ, bạn có thể đọc từng ký tự của xâu rồi xử lý ngay, tìm giá trị hàm tiền tố cho mỗi ký tự tiếp theo.
Thuật toán vẫn cần lưu chính xâu đó và các giá trị hàm tiền tố đã tính, nhưng nếu biết trước giá trị lớn nhất $M$ mà hàm tiền tố có thể nhận trên xâu, ta chỉ cần lưu $M+1$ ký tự đầu tiên của xâu và cùng số lượng giá trị hàm tiền tố.

## Ứng dụng { #applications }

### Tìm xâu con trong một xâu. Thuật toán Knuth-Morris-Pratt { #search-for-a-substring-in-a-string-the-knuth-morris-pratt-algorithm }

Bây giờ ta dùng hàm tiền tố để giải bài toán tìm xâu con nêu ở phần đặt vấn đề.
Đặt $n = |s|$ và $m = |t|$.

Ta tạo xâu $s + \# + t$, trong đó $\#$ là ký tự phân cách không xuất hiện trong cả $s$ lẫn $t$.
Ta tính hàm tiền tố cho xâu này.
Với một vị trí $i$ thuộc phần văn bản, ký tự phân cách đảm bảo rằng $\pi[i] \le n$.
Theo định nghĩa, $\pi[i] = n$ nghĩa là tại đó kết thúc một lần xuất hiện trọn vẹn của $s$.
Các vị trí ở đây được đánh số trong xâu ghép $s + \# + t$.

Vậy nếu tại vị trí $i$ nào đó ta có $\pi[i] = n$, thì tại vị trí $i - (n + 1) - n + 1 = i - 2n$ trong xâu $t$ xuất hiện xâu $s$.

Như đã nói khi mô tả cách tính hàm tiền tố, nếu biết các giá trị tiền tố không bao giờ vượt quá một mức nào đó thì ta không cần lưu cả xâu lẫn cả hàm, mà chỉ cần phần đầu của chúng.
Trong trường hợp này, điều đó nghĩa là ta chỉ cần lưu xâu $s + \#$ và các giá trị hàm tiền tố của nó.
Ta có thể đọc từng ký tự của xâu $t$ và tính giá trị hiện tại của hàm tiền tố.

Vậy thuật toán Knuth-Morris-Pratt giải bài toán trong $O(n + m)$ thời gian và $O(n)$ bộ nhớ.

### Đếm số lần xuất hiện của mỗi tiền tố { #counting-the-number-of-occurrences-of-each-prefix }

Ở đây ta bàn hai bài toán cùng lúc.
Cho một xâu $s$ độ dài $n$.
Ở biến thể thứ nhất, ta muốn đếm số lần xuất hiện của mỗi tiền tố $s[0 \dots i]$ trong chính xâu đó.
Ở biến thể thứ hai, cho thêm một xâu $t$ khác, ta muốn đếm số lần xuất hiện của mỗi tiền tố $s[0 \dots i]$ trong $t$.

Trước tiên ta giải bài toán thứ nhất.
Xét giá trị hàm tiền tố $\pi[i]$ tại một vị trí $i$.
Theo định nghĩa, nó có nghĩa là tiền tố độ dài $\pi[i]$ của xâu $s$ xuất hiện và kết thúc tại vị trí $i$, và không có tiền tố nào dài hơn thỏa điều này.
Đồng thời, các tiền tố ngắn hơn vẫn có thể kết thúc tại vị trí này.
Không khó để thấy rằng ta gặp đúng câu hỏi đã trả lời khi tính chính hàm tiền tố:
Cho một tiền tố độ dài $j$ là hậu tố kết thúc tại vị trí $i$, tiền tố nhỏ hơn tiếp theo $\lt j$ cũng là hậu tố kết thúc tại vị trí $i$ là gì.
Vậy tại vị trí $i$ có kết thúc tiền tố độ dài $\pi[i]$, tiền tố độ dài $\pi[\pi[i] - 1]$, tiền tố $\pi[\pi[\pi[i] - 1] - 1]$, và cứ thế, cho đến khi chỉ số bằng không.
Do đó ta tính được đáp án theo cách sau.

```{.cpp file=prefix_count_each_prefix}
vector<int> ans(n + 1);
for (int i = 0; i < n; i++)
    ans[pi[i]]++;
for (int i = n-1; i > 0; i--)
    ans[pi[i-1]] += ans[i];
for (int i = 0; i <= n; i++)
    ans[i]++;
```

Ở đây, với mỗi giá trị của hàm tiền tố, trước hết ta đếm số lần nó xuất hiện trong mảng $\pi$, rồi tính các đáp án cuối cùng:
nếu biết tiền tố độ dài $i$ xuất hiện đúng $\text{ans}[i]$ lần, thì phải cộng số này vào số lần xuất hiện của hậu tố dài nhất của nó đồng thời là tiền tố.
Cuối cùng ta cần cộng $1$ vào mỗi kết quả, vì còn phải đếm cả các tiền tố ban đầu.

Bây giờ ta xét bài toán thứ hai.
Ta áp dụng mẹo của Knuth-Morris-Pratt:
ta tạo xâu $s + \# + t$ và tính hàm tiền tố của nó.
Khác biệt duy nhất so với bài toán đầu là ta chỉ quan tâm đến các giá trị tiền tố thuộc về xâu $t$, tức là $\pi[i]$ với $i \ge n + 1$.
Với các giá trị đó, ta thực hiện đúng các phép tính như ở bài toán đầu.

<!-- vi:them -->
> **Ghi chú của người dịch:** Riêng bước cộng thêm $1$ ở cuối thì không làm ở bài toán này: lần xuất hiện ban đầu của tiền tố nằm trong $s$, không nằm trong $t$.
<!-- /vi:them -->

### Số xâu con khác nhau trong một xâu { #the-number-of-different-substring-in-a-string }

Cho một xâu $s$ độ dài $n$.
Ta muốn tính số xâu con khác nhau xuất hiện trong nó.

Ta sẽ giải bài toán này bằng cách lặp.
Cụ thể, khi đã biết số xâu con khác nhau hiện tại, ta sẽ học cách tính lại số này sau khi thêm một ký tự vào cuối.

Vậy gọi $k$ là số xâu con khác nhau hiện có trong $s$, và ta thêm ký tự $c$ vào cuối $s$.
Hiển nhiên sẽ xuất hiện một số xâu con mới kết thúc bằng $c$.
Ta muốn đếm những xâu con mới chưa từng xuất hiện trước đó.

Ta lấy xâu $t = s + c$ rồi đảo ngược nó.
Giờ nhiệm vụ trở thành tính xem có bao nhiêu tiền tố không xuất hiện ở bất kỳ chỗ nào khác.
Nếu ta tính giá trị lớn nhất của hàm tiền tố $\pi_{\text{max}}$ của xâu đảo ngược $t$, thì tiền tố dài nhất xuất hiện trong $s$ có độ dài $\pi_{\text{max}}$.
Rõ ràng mọi tiền tố ngắn hơn cũng xuất hiện trong đó.

Do đó số xâu con mới xuất hiện khi thêm ký tự mới $c$ là $|s| + 1 - \pi_{\text{max}}$.

Vậy với mỗi ký tự được thêm, ta tính được số xâu con mới trong $O(n)$ thời gian, cho tổng độ phức tạp thời gian $O(n^2)$.

Đáng chú ý là ta cũng có thể tính số xâu con khác nhau bằng cách thêm ký tự vào đầu, hoặc xóa ký tự ở đầu hay ở cuối.

### Nén một xâu { #compressing-a-string }

Cho một xâu $s$ độ dài $n$.
Ta muốn tìm biểu diễn "nén" ngắn nhất của xâu, tức là tìm một xâu $t$ có độ dài nhỏ nhất sao cho $s$ biểu diễn được bằng cách ghép một hoặc nhiều bản sao của $t$.

Rõ ràng ta chỉ cần tìm độ dài của $t$. Khi biết độ dài, đáp án của bài toán là tiền tố của $s$ có độ dài đó.

Ta tính hàm tiền tố cho $s$.
Dùng giá trị cuối cùng của nó, ta định nghĩa giá trị $k = n - \pi[n - 1]$.
Ta sẽ chứng minh rằng nếu $k$ là ước của $n$ thì $k$ là đáp án, ngược lại không có cách nén hiệu quả nào và đáp án là $n$.

Giả sử $n$ chia hết cho $k$.
Khi đó có thể chia xâu thành các khối độ dài $k$.
Theo định nghĩa của hàm tiền tố, tiền tố độ dài $n - k$ sẽ bằng hậu tố cùng độ dài.
Nhưng điều đó nghĩa là khối cuối bằng khối đứng trước nó.
Và khối đứng trước đó lại phải bằng khối đứng trước nữa.
Cứ như vậy.
Kết quả là mọi khối đều bằng nhau, do đó ta nén được xâu $s$ xuống độ dài $k$.

Tất nhiên ta vẫn cần chứng minh đây thực sự là tối ưu.
Thật vậy, nếu có cách nén ngắn hơn $k$ thì giá trị hàm tiền tố ở cuối sẽ lớn hơn $n - k$.
Vì vậy $k$ đúng là đáp án.

Bây giờ giả sử $n$ không chia hết cho $k$.
Ta chứng minh rằng khi đó độ dài của đáp án là $n$.
Ta chứng minh bằng phản chứng.
Giả sử tồn tại một đáp án, và cách nén có độ dài $p$ ($p$ là ước của $n$).
Khi đó giá trị cuối cùng của hàm tiền tố phải lớn hơn $n - p$, tức là hậu tố phủ một phần khối đầu tiên.
Bây giờ xét khối thứ hai của xâu.
Vì tiền tố bằng hậu tố, cả tiền tố và hậu tố đều phủ khối này, và độ lệch $k$ giữa chúng không phải là ước của độ dài khối $p$ (nếu không thì $k$ đã là ước của $n$), nên mọi ký tự của khối phải giống hệt nhau.
Nhưng khi đó xâu chỉ gồm một ký tự lặp đi lặp lại, nên ta nén được nó thành xâu độ dài $1$, tức là $k = 1$, và $k$ là ước của $n$.
Mâu thuẫn.

<!-- vi:them -->
> **Ghi chú của người dịch:** Bước suy ra "mọi ký tự của khối giống hệt nhau" chưa đúng: chỉ suy ra được xâu có chu kỳ $\gcd(k, p)$ (chẳng hạn khối "ababab" với $p = 6$ và độ lệch $4$). Kết luận vẫn đúng, vì $\gcd(k, p) < k$ mâu thuẫn với việc $k = n - \pi[n - 1]$ là chu kỳ nhỏ nhất của $s$.
<!-- /vi:them -->

$$\overbrace{s_0 ~ s_1 ~ s_2 ~ s_3}^p ~ \overbrace{s_4 ~ s_5 ~ s_6 ~ s_7}^p$$

$$s_0 ~ s_1 ~ s_2 ~ \underbrace{\overbrace{s_3 ~ s_4 ~ s_5 ~ s_6}^p ~ s_7}_{\pi[7] = 5}$$

$$s_4 = s_3, ~ s_5 = s_4, ~ s_6 = s_5, ~ s_7 = s_6 ~ \Rightarrow ~ s_0 = s_1 = s_2 = s_3$$

### Dựng automat theo hàm tiền tố { #building-an-automaton-according-to-the-prefix-function }

Hãy quay lại phép ghép hai xâu qua ký tự phân cách, tức là với hai xâu $s$ và $t$, ta tính hàm tiền tố cho xâu $s + \# + t$.
Hiển nhiên, vì $\#$ là ký tự phân cách, giá trị hàm tiền tố không bao giờ vượt quá $|s|$.
Từ đó, chỉ cần lưu xâu $s + \#$ và các giá trị hàm tiền tố của nó, còn hàm tiền tố cho mọi ký tự tiếp theo thì tính được ngay khi đọc đến:

$$\underbrace{s_0 ~ s_1 ~ \dots ~ s_{n-1} ~ \#}_{\text{cần lưu}} ~ \underbrace{t_0 ~ t_1 ~ \dots ~ t_{m-1}}_{\text{không cần lưu}}$$

Thật vậy, trong tình huống đó, biết ký tự tiếp theo $c \in t$ và giá trị hàm tiền tố ở vị trí trước là đủ thông tin để tính giá trị tiếp theo của hàm tiền tố, không cần dùng đến bất kỳ ký tự nào trước đó của xâu $t$ hay giá trị hàm tiền tố tại chúng.

Nói cách khác, ta có thể dựng một **automat** (máy trạng thái hữu hạn): trạng thái của nó là giá trị hiện tại của hàm tiền tố, và việc chuyển từ trạng thái này sang trạng thái khác được thực hiện qua ký tự tiếp theo.

Như vậy, ngay cả khi không có xâu $t$, ta vẫn dựng được một bảng chuyển $(\text{old}_\pi, c) \rightarrow \text{new}_\pi$ bằng chính thuật toán dùng để tính bảng chuyển:

<!-- vi:them -->
> **Ghi chú của người dịch:** Ý của câu này là: dùng chính thuật toán tính hàm tiền tố.
<!-- /vi:them -->

```{.cpp file=prefix_automaton_slow}
void compute_automaton(string s, vector<vector<int>>& aut) {
    s += '#';
    int n = s.size();
    vector<int> pi = prefix_function(s);
    aut.assign(n, vector<int>(26));
    for (int i = 0; i < n; i++) {
        for (int c = 0; c < 26; c++) {
            int j = i;
            while (j > 0 && 'a' + c != s[j])
                j = pi[j-1];
            if ('a' + c == s[j])
                j++;
            aut[i][c] = j;
        }
    }
}
```

Tuy nhiên, ở dạng này thuật toán chạy trong $O(n^2 26)$ thời gian với bảng chữ cái thường.
Lưu ý rằng ta có thể áp dụng quy hoạch động và dùng các phần đã tính của bảng.
Mỗi khi đi từ giá trị $j$ sang giá trị $\pi[j-1]$, thực chất ta đang nói rằng phép chuyển $(j, c)$ dẫn đến cùng trạng thái với phép chuyển $(\pi[j-1], c)$, mà đáp án này đã được tính chính xác rồi.

```{.cpp file=prefix_automaton_fast}
void compute_automaton(string s, vector<vector<int>>& aut) {
    s += '#';
    int n = s.size();
    vector<int> pi = prefix_function(s);
    aut.assign(n, vector<int>(26));
    for (int i = 0; i < n; i++) {
        for (int c = 0; c < 26; c++) {
            if (i > 0 && 'a' + c != s[i])
                aut[i][c] = aut[pi[i-1]][c];
            else
                aut[i][c] = i + ('a' + c == s[i]);
        }
    }
}
```

Kết quả là ta dựng được automat trong $O(26 n)$ thời gian.

Khi nào một automat như vậy có ích?
Trước hết, hãy nhớ rằng ta dùng hàm tiền tố cho xâu $s + \# + t$ và các giá trị của nó chủ yếu cho một mục đích duy nhất: tìm mọi lần xuất hiện của xâu $s$ trong xâu $t$.

Do đó lợi ích hiển nhiên nhất của automat này là **tăng tốc việc tính hàm tiền tố** cho xâu $s + \# + t$.
Khi dựng automat cho $s + \#$, ta không còn cần lưu xâu $s$ hay các giá trị hàm tiền tố trong đó.
Mọi phép chuyển đã được tính sẵn trong bảng.

Nhưng còn một ứng dụng thứ hai, ít hiển nhiên hơn.
Ta có thể dùng automat khi xâu $t$ là một **xâu khổng lồ được dựng theo một số quy tắc**.
Chẳng hạn đó có thể là các xâu Gray, hoặc một xâu tạo bởi phép kết hợp đệ quy của vài xâu ngắn trong dữ liệu vào.

Để đầy đủ, ta sẽ giải một bài toán như vậy:
cho một số $k \le 10^5$ và một xâu $s$ có độ dài $\le 10^5$.
Ta phải tính số lần xuất hiện của $s$ trong xâu Gray thứ $k$.
Nhắc lại rằng các xâu Gray được định nghĩa như sau:

$$\begin{align}
g_1 &= \text{"a"}\\
g_2 &= \text{"aba"}\\
g_3 &= \text{"abacaba"}\\
g_4 &= \text{"abacabadabacaba"}
\end{align}$$

Trong những trường hợp như thế, ngay cả việc dựng xâu $t$ cũng là bất khả thi, vì độ dài khổng lồ của nó.
Xâu Gray thứ $k$ dài $2^k-1$ ký tự.
Tuy nhiên, ta có thể tính hiệu quả giá trị hàm tiền tố ở cuối xâu chỉ cần biết giá trị hàm tiền tố ở đầu.

Ngoài bản thân automat, ta còn tính các giá trị $G[i][j]$ - giá trị của automat sau khi xử lý xâu $g_i$ bắt đầu từ trạng thái $j$.
Và ta tính thêm các giá trị $K[i][j]$ - số lần xuất hiện của $s$ trong $g_i$, trong quá trình xử lý $g_i$ bắt đầu từ trạng thái $j$.
Thực ra $K[i][j]$ là số lần hàm tiền tố nhận giá trị $|s|$ khi thực hiện các thao tác.
Đáp án của bài toán khi đó là $K[k][0]$.

Làm thế nào để tính các giá trị này?
Trước hết, các giá trị cơ sở là $G[0][j] = j$ và $K[0][j] = 0$.
Mọi giá trị tiếp theo đều tính được từ các giá trị trước đó bằng automat.
Để tính giá trị với một $i$ nào đó, ta nhớ rằng xâu $g_i$ gồm $g_{i-1}$, ký tự thứ $i$ của bảng chữ cái, và $g_{i-1}$.
Do đó automat sẽ đi vào trạng thái:

$$\text{mid} = \text{aut}[G[i-1][j]][i]$$

$$G[i][j] = G[i-1][\text{mid}]$$

Các giá trị $K[i][j]$ cũng dễ dàng đếm được.

$$K[i][j] = K[i-1][j] + (\text{mid} == |s|) + K[i-1][\text{mid}]$$

Vậy ta giải được bài toán cho các xâu Gray, và tương tự cho rất nhiều bài toán khác.
Ví dụ, đúng phương pháp này cũng giải được bài toán sau:
cho một xâu $s$ và một số mẫu $t_i$, mỗi mẫu được đặc tả như sau:
đó là một xâu gồm các ký tự thông thường, và có thể có các phép chèn đệ quy những xâu trước đó dưới dạng $t_k^{\text{cnt}}$, nghĩa là tại vị trí này ta phải chèn xâu $t_k$ $\text{cnt}$ lần.
Một ví dụ về các mẫu như vậy:

$$\begin{align}
t_1 &= \text{"abdeca"}\\
t_2 &= \text{"abc"} + t_1^{30} + \text{"abd"}\\
t_3 &= t_2^{50} + t_1^{100}\\
t_4 &= t_2^{10} + t_3^{100}
\end{align}$$

Các phép thế đệ quy làm xâu phình to, đến mức độ dài của chúng có thể đạt cỡ $100^{100}$.

Ta phải tìm số lần xâu $s$ xuất hiện trong mỗi xâu này.

Bài toán có thể giải theo cách tương tự: dựng automat của hàm tiền tố, rồi tính các phép chuyển cho từng mẫu bằng cách dùng các kết quả trước đó.

## Bài tập luyện tập { #practice-problems }

* [UVA # 455 "Periodic Strings"](http://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=396)
* [UVA # 11022 "String Factoring"](http://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=1963)
* [UVA # 11452 "Dancing the Cheeky-Cheeky"](http://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=2447)
* [UVA 12604 - Caesar Cipher](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=4282)
* [UVA 12467 - Secret Word](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=3911)
* [UVA 11019 - Matrix Matcher](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=1960)
* [SPOJ - Pattern Find](http://www.spoj.com/problems/NAJPF/)
* [SPOJ - A Needle in the Haystack](https://www.spoj.com/problems/NHAY/)
* [Codeforces - Anthem of Berland](http://codeforces.com/contest/808/problem/G)
* [Codeforces - MUH and Cube Walls](http://codeforces.com/problemset/problem/471/D)
* [Codeforces - Prefixes and Suffixes](https://codeforces.com/contest/432/problem/D)
