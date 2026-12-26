---
tags:
  - Translated
e_maxx_link: prefix_function
---

> **B?n d?ch:** [B?i g?c](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/string/prefix-function.md); gi?y ph?p [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Chức năng # Prefix. Thuật toán Knuth–Morris–Pratt
## Động lực
Giả sử chúng ta muốn tìm tất cả các lần xuất hiện của một chuỗi không trống $s$ trong văn bản $t$.
Bắt đầu từ vị trí $0$, chúng tôi so sánh $s[0]$ với $t[0]$, $s[1]$ với $t[1]$, v.v., cho đến khi chúng tôi tìm thấy sự không khớp hoặc khớp với tất cả $s$.
Khi chuyển sang vị trí ứng viên tiếp theo, chúng tôi mong muốn sử dụng lại công việc này càng nhiều càng tốt.
Giả sử ứng cử viên hiện tại bắt đầu ở $i$ và chúng tôi đã khớp thông qua vị trí $j$, vì vậy $t[i \dots j] = s[0 \dots j-i]$.
Sau khi không khớp hoặc sau khi báo cáo khớp hoàn toàn, việc bắt đầu muộn hơn trong khối này vẫn chỉ có thể thực hiện được nếu hậu tố chồng chéo của $t[i \dots j]$ là tiền tố của $s$.
Hậu tố dài nhất như vậy ngắn hơn toàn bộ khối cho biết thời điểm bắt đầu sớm nhất không bị loại trừ bởi các ký tự trùng khớp; nếu nó trống, điểm bắt đầu đó là $j+1$.
Phép so sánh tiếp theo sử dụng $t[j+1]$ và ký tự của $s$ theo tiền tố này mà không kiểm tra lại phần chồng chéo.
Vì khối phù hợp bằng tiền tố của $s$ nên khả năng chồng lấp chỉ phụ thuộc vào $s$, không phụ thuộc vào $t$.
Hàm tiền tố ghi lại sự chồng chéo dài nhất như vậy cho mỗi tiền tố của $s$.
Định nghĩa hàm ## Prefix
Bạn được cấp một chuỗi $s$ có độ dài $n$.
Hàm tiền tố **** cho chuỗi này là một mảng $\pi$ có độ dài $n$, trong đó $\pi[i]$ là độ dài của tiền tố dài nhất của $s$ khớp với chuỗi con kết thúc ở vị trí $i$, không bao gồm toàn bộ chuỗi con Bản thân $s[0 \dots i]$.
Chuỗi phù hợp là tiền tố **proper** của $s[0 \dots i]$ (tiền tố ngắn hơn toàn bộ chuỗi con) và cũng là hậu tố của chuỗi đó.
Theo định nghĩa, $\pi[0] = 0$.
Về mặt toán học, định nghĩa của hàm tiền tố có thể được viết như sau:
$$\pi[i] = \max_ {k = 0 \dots i} \{k : s[0 \dots k-1] = s[i-(k-1) \dots i] \}$$

Ví dụ: hàm tiền tố của chuỗi "abcabcd" là $[0, 0, 0, 1, 2, 3, 0]$ và hàm tiền tố của chuỗi "aabaaab" là $[0, 1, 0, 1, 2, 2, 3]$.
## Thuật toán tầm thường
Một thuật toán tuân theo định nghĩa của hàm tiền tố chính xác như sau:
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

Có thể dễ dàng nhận thấy độ phức tạp của nó là $O(n^3)$, vẫn còn chỗ để cải thiện.
## Thuật toán hiệu quả
Thuật toán này được Knuth và Pratt đề xuất và độc lập với họ bởi Morris vào năm 1977. 
Nó được sử dụng làm chức năng chính của thuật toán tìm kiếm chuỗi con.
### Tối ưu hóa đầu tiên
Quan sát quan trọng đầu tiên là các giá trị của hàm tiền tố chỉ có thể tăng tối đa một.
Thật vậy, ngược lại, nếu $\pi[i + 1] \gt \pi[i] + 1$ thì chúng ta có thể lấy hậu tố này kết thúc ở vị trí $i + 1$ với độ dài $\pi[i + 1]$ và xóa ký tự cuối cùng khỏi nó.
Chúng ta thu được một hậu tố kết thúc ở vị trí $i$ với độ dài $\pi[i + 1] - 1$, tốt hơn $\pi[i]$, tức là chúng ta gặp mâu thuẫn.
Hình minh họa sau đây cho thấy sự mâu thuẫn này.
Hậu tố thích hợp dài nhất tại vị trí $i$ cũng là tiền tố có độ dài $2$, và tại vị trí $i+1$, nó có độ dài $4$.
Do đó, chuỗi $s_0 ~ s_1 ~ s_2 ~ s_3$ bằng với chuỗi $s_{i-2} ~ s_{i-1} ~ s_i ~ s_{i+1}$, có nghĩa là các chuỗi $s_0 ~ s_1 ~ s_2$ và $s_{i-2} ~ s_{i-1} ~ s_i$ cũng bằng nhau, do đó $\pi[i]$ phải là $3$.
$$\underbrace{\overbrace{s_0 ~ s_1}^{\pi[i] = 2} ~ s_2 ~ s_3}_{\pi[i+1] = 4} ~ \dots ~ \underbrace{s_{i-2} ~ \overbrace{s_{i-1} ~ s_{i}}^{\pi[i] = 2} ~ s_{i+1}}_{\pi[i+1] = 4}$$

Do đó, khi di chuyển đến vị trí tiếp theo, giá trị của hàm tiền tố có thể tăng thêm một, giữ nguyên hoặc giảm một lượng.
Thực tế này đã cho phép chúng ta giảm độ phức tạp của thuật toán xuống $O(n^2)$, bởi vì trong một bước, hàm tiền tố có thể tăng tối đa một.
Tổng cộng, hàm có thể tăng ở hầu hết các bước $n$ và do đó cũng chỉ có thể giảm tổng số bước $n$.
Điều này có nghĩa là chúng ta chỉ phải thực hiện so sánh chuỗi $O(n)$ và đạt đến độ phức tạp $O(n^2)$.
### Tối ưu hóa thứ hai
Hãy đi xa hơn, chúng tôi muốn loại bỏ sự so sánh chuỗi.
Để thực hiện được điều này, chúng ta phải sử dụng tất cả thông tin được tính toán ở các bước trước.
Vì vậy, chúng ta hãy tính giá trị của hàm tiền tố $\pi$ cho $i + 1$.
Nếu $s[i+1] = s[\pi[i]]$ thì chúng ta có thể nói chắc chắn rằng $\pi[i+1] = \pi[i] + 1$, vì chúng ta đã biết rằng hậu tố tại vị trí $i$ có độ dài $\pi[i]$ bằng với tiền tố có độ dài $\pi[i]$.
Điều này được minh họa một lần nữa bằng một ví dụ.
$$\underbrace{\overbrace{s_0 ~ s_1 ~ s_2}^{\pi[i]} ~ \overbrace{s_3}^{s_3 = s_{i+1}}}_{\pi[i+1] = \pi[i] + 1} ~ \dots ~ \underbrace{\overbrace{s_{i-2} ~ s_{i-1} ~ s_{i}}^{\pi[i]} ~ \overbrace{s_{i+1}}^{s_3 = s_{i + 1}}}_{\pi[i+1] = \pi[i] + 1}$$

Nếu không đúng như vậy, $s[i+1] \neq s[\pi[i]]$, thì chúng ta cần thử một chuỗi ngắn hơn.
Để tăng tốc mọi thứ, chúng tôi muốn chuyển ngay sang $j \lt \pi[i]$ có độ dài dài nhất, sao cho thuộc tính tiền tố ở vị trí $i$ giữ, tức là $s[0 \dots j-1] = s[i-j+1 \dots i]$:
$$\overbrace{\underbrace{s_0 ~ s_1}_j ~ s_2 ~ s_3}^{\pi[i]} ~ \dots ~ \overbrace{s_{i-3} ~ s_{i-2} ~ \underbrace{s_{i-1} ~ s_{i}}_j}^{\pi[i]} ~ s_{i+1}$$

Thật vậy, nếu chúng ta tìm thấy $j$ có độ dài như vậy thì chúng ta lại chỉ cần so sánh các ký tự $s[i+1]$ và $s[j]$.
Nếu chúng bằng nhau thì chúng ta có thể gán $\pi[i+1] = j + 1$.
Nếu không, chúng ta sẽ cần tìm giá trị lớn nhất nhỏ hơn $j$ mà thuộc tính tiền tố giữ, v.v.
Có thể điều này sẽ xảy ra cho đến tận $j = 0$.
Nếu thì $s[i+1] = s[0]$, chúng tôi chỉ định $\pi[i+1] = 1$, và ngược lại là $\pi[i+1] = 0$.
Như vậy chúng ta đã có sơ đồ tổng quát của thuật toán.
Câu hỏi duy nhất còn lại là làm thế nào để chúng ta tìm được độ dài của $j$ một cách hiệu quả.
Hãy tóm tắt lại:
đối với độ dài hiện tại $j$ tại vị trí $i$ mà thuộc tính tiền tố giữ, tức là $s[0 \dots j-1] = s[i-j+1 \dots i]$, chúng tôi muốn tìm $k \lt j$ lớn nhất mà thuộc tính tiền tố giữ.
$$\overbrace{\underbrace{s_0 ~ s_1}_k ~ s_2 ~ s_3}^j ~ \dots ~ \overbrace{s_{i-3} ~ s_{i-2} ~ \underbrace{s_{i-1} ~ s_{i}}_k}^j ~s_{i+1}$$

Hình minh họa cho thấy rằng đây phải là giá trị của $\pi[j-1]$ mà chúng tôi đã tính toán trước đó.
### Thuật toán cuối cùng
Vì vậy, cuối cùng chúng ta có thể xây dựng một thuật toán không thực hiện bất kỳ so sánh chuỗi nào và chỉ thực hiện các hành động $O(n)$.
Đây là thủ tục cuối cùng:
- Chúng tôi tính toán các giá trị tiền tố $\pi[i]$ trong một vòng lặp bằng cách lặp từ $i = 1$ đến $i = n-1$ ($\pi[0]$ chỉ được gán với $0$).
- Để tính giá trị hiện tại $\pi[i]$ chúng ta đặt biến $j$ biểu thị độ dài của hậu tố tốt nhất cho $i-1$. Ban đầu $j = \pi[i-1]$.
- Test xem hậu tố có độ dài $j+1$ cũng là tiền tố bằng cách so sánh $s[j]$ và $s[i]$.
Nếu chúng bằng nhau thì chúng tôi gán $\pi[i] = j + 1$, nếu không chúng tôi giảm $j$ thành $\pi[j-1]$ và lặp lại bước này.
- Nếu chúng tôi đã đạt đến độ dài $j = 0$ mà vẫn không khớp thì chúng tôi chỉ định $\pi[i] = 0$ và chuyển đến chỉ mục tiếp theo $i + 1$.
### Thực hiện
Quá trình thực hiện kết thúc ngắn gọn và mang tính biểu cảm một cách đáng ngạc nhiên.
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

Đây là thuật toán **online**, tức là nó xử lý dữ liệu khi nó đến - ví dụ: bạn có thể đọc từng ký tự chuỗi và xử lý chúng ngay lập tức, tìm giá trị của hàm tiền tố cho mỗi ký tự tiếp theo.
Thuật toán vẫn yêu cầu lưu trữ chính chuỗi đó và các giá trị được tính toán trước đó của hàm tiền tố, nhưng nếu chúng ta biết trước giá trị tối đa $M$ mà hàm tiền tố có thể đảm nhận trên chuỗi thì chúng ta chỉ có thể lưu trữ $M+1$ các ký tự đầu tiên của chuỗi và cùng số giá trị của hàm tiền tố.
## Ứng dụng
### Tìm kiếm chuỗi con trong chuỗi. Thuật toán Knuth-Morris-Pratt
Bây giờ chúng ta giải quyết vấn đề tìm kiếm chuỗi con từ động cơ sử dụng hàm tiền tố.
Hãy để $n = |s|$ và $m = |t|$.
Chúng tôi tạo chuỗi $s + \# + t$, trong đó $\#$ là dấu phân cách không xuất hiện trong $s$ cũng như trong $t$.
Hãy tính hàm tiền tố cho chuỗi này.
Đối với vị trí $i$ trong phần văn bản, dấu phân cách đảm bảo rằng $\pi[i] \le n$.
Theo định nghĩa, $\pi[i] = n$ có nghĩa là sự xuất hiện đầy đủ của $s$ kết thúc ở đó.
Các vị trí ở đây được lập chỉ mục trong chuỗi kết hợp $s + \# + t$.
Do đó, nếu tại một vị trí nào đó $i$ chúng ta có $\pi[i] = n$, thì tại vị trí $i - (n + 1) - n + 1 = i - 2n$ trong chuỗi $t$, chuỗi $s$ sẽ xuất hiện.
Như đã đề cập trong phần mô tả tính toán hàm tiền tố, nếu chúng ta biết rằng các giá trị tiền tố không bao giờ vượt quá một giá trị nhất định, thì chúng ta không cần lưu trữ toàn bộ chuỗi và toàn bộ hàm mà chỉ lưu trữ phần đầu của nó.
Trong trường hợp của chúng tôi, điều này có nghĩa là chúng tôi chỉ cần lưu trữ chuỗi $s + \#$ và các giá trị của hàm tiền tố cho chuỗi đó.
Chúng ta có thể đọc từng ký tự một trong chuỗi $t$ và tính giá trị hiện tại của hàm tiền tố.
Do đó, thuật toán Knuth-Morris-Pratt giải quyết được vấn đề về thời gian $O(n + m)$ và bộ nhớ $O(n)$.
### Đếm số lần xuất hiện của mỗi tiền tố
Ở đây chúng ta thảo luận hai vấn đề cùng một lúc.
Cho một chuỗi $s$ có độ dài $n$.
Trong biến thể đầu tiên của bài toán, chúng ta muốn đếm số lần xuất hiện của mỗi tiền tố $s[0 \dots i]$ trong cùng một chuỗi.
Trong biến thể thứ hai của bài toán, một chuỗi khác $t$ được đưa ra và chúng tôi muốn đếm số lần xuất hiện của mỗi tiền tố $s[0 \dots i]$ trong $t$.
Đầu tiên chúng ta giải quyết vấn đề đầu tiên.
Xét giá trị của hàm tiền tố $\pi[i]$ tại vị trí $i$.
Theo định nghĩa, điều đó có nghĩa là tiền tố có độ dài $\pi[i]$ của chuỗi $s$ xảy ra và kết thúc tại vị trí $i$, và không còn tiền tố nào tuân theo định nghĩa này nữa.
Đồng thời tiền tố ngắn hơn có thể kết thúc ở vị trí này.
Không khó để nhận ra rằng chúng ta có cùng một câu hỏi mà chúng ta đã trả lời khi tính toán hàm tiền tố:
Cho tiền tố có độ dài $j$ là hậu tố kết thúc ở vị trí $i$, tiền tố nhỏ hơn tiếp theo $\lt j$ cũng là hậu tố kết thúc ở vị trí $i$ là gì.
Do đó, tại vị trí $i$ kết thúc tiền tố có độ dài $\pi[i]$, tiền tố có độ dài $\pi[\pi[i] - 1]$, tiền tố $\pi[\pi[\pi[i] - 1] - 1]$, v.v., cho đến khi chỉ số trở về 0.
Vì vậy, chúng ta có thể tính toán câu trả lời theo cách sau.
```{.cpp file=prefix_count_each_prefix}
vector<int> ans(n + 1);
for (int i = 0; i < n; i++)
    ans[pi[i]]++;
for (int i = n-1; i > 0; i--)
    ans[pi[i-1]] += ans[i];
for (int i = 0; i <= n; i++)
    ans[i]++;
```

Ở đây, đối với mỗi giá trị của hàm tiền tố, trước tiên chúng ta đếm số lần nó xuất hiện trong mảng $\pi$, sau đó tính toán các câu trả lời cuối cùng:
nếu chúng ta biết rằng tiền tố độ dài $i$ xuất hiện chính xác số lần $\text{ans}[i]$, thì con số này phải được cộng vào số lần xuất hiện của hậu tố dài nhất cũng là tiền tố.
Cuối cùng, chúng ta cần thêm $1$ vào mỗi kết quả, vì chúng ta cũng cần đếm các tiền tố gốc.
Bây giờ chúng ta hãy xem xét vấn đề thứ hai.
Chúng tôi áp dụng thủ thuật từ Knuth-Morris-Pratt:
chúng tôi tạo chuỗi $s + \# + t$ và tính toán hàm tiền tố của nó.
Sự khác biệt duy nhất so với nhiệm vụ đầu tiên là chúng ta chỉ quan tâm đến các giá trị tiền tố liên quan đến chuỗi $t$, tức là $\pi[i]$ cho $i \ge n + 1$.
Với những giá trị đó, chúng ta có thể thực hiện các phép tính giống hệt như trong nhiệm vụ đầu tiên.
### Số chuỗi con khác nhau trong một chuỗi
Cho một chuỗi $s$ có độ dài $n$.
Chúng tôi muốn tính toán số lượng chuỗi con khác nhau xuất hiện trong đó.
Chúng tôi sẽ giải quyết vấn đề này lặp đi lặp lại.
Cụ thể là chúng ta sẽ tìm hiểu, biết số lượng chuỗi con khác nhau hiện tại, cách tính lại số này bằng cách thêm một ký tự vào cuối.
Vì vậy, hãy đặt $k$ là số chuỗi con khác nhau hiện tại trong $s$ và chúng ta thêm ký tự $c$ vào cuối $s$.
Rõ ràng một số chuỗi con mới kết thúc bằng $c$ sẽ xuất hiện.
Chúng tôi muốn đếm những chuỗi con mới chưa từng xuất hiện trước đó.
Chúng tôi lấy chuỗi $t = s + c$ và đảo ngược nó.
Bây giờ nhiệm vụ được chuyển thành tính toán xem có bao nhiêu tiền tố không xuất hiện ở bất kỳ nơi nào khác.
Nếu chúng ta tính giá trị tối đa của hàm tiền tố $\pi_{\text{max}}$ của chuỗi đảo ngược $t$, thì tiền tố dài nhất xuất hiện trong $s$ là $\pi_{\text{max}}$ dài.
Rõ ràng tất cả các tiền tố có độ dài nhỏ hơn cũng xuất hiện trong đó.
Do đó số chuỗi con mới xuất hiện khi chúng ta thêm ký tự mới $c$ là $|s| + 1 - \pi_{\text{max}}$.
Vì vậy, đối với mỗi ký tự được thêm vào, chúng ta có thể tính toán số lượng chuỗi con mới theo số lần $O(n)$, điều này mang lại tổng độ phức tạp về thời gian là $O(n^2)$.
Điều đáng chú ý là chúng ta cũng có thể tính số lượng chuỗi con khác nhau bằng cách thêm các ký tự vào đầu hoặc bằng cách xóa các ký tự ở đầu hoặc cuối.
### Nén một chuỗi
Cho một chuỗi $s$ có độ dài $n$.
Chúng tôi muốn tìm cách biểu diễn chuỗi "nén" ngắn nhất, tức là chúng tôi muốn tìm một chuỗi $t$ có độ dài nhỏ nhất sao cho $s$ có thể được biểu diễn dưới dạng nối của một hoặc nhiều bản sao của $t$.
Rõ ràng là chúng ta chỉ cần tìm độ dài của $t$. Biết được độ dài thì đáp án của bài toán sẽ là tiền tố của $s$ có độ dài này.
Hãy tính hàm tiền tố cho $s$.
Sử dụng giá trị cuối cùng của nó, chúng tôi xác định giá trị $k = n - \pi[n - 1]$.
Chúng tôi sẽ chỉ ra rằng nếu $k$ chia $n$ thì $k$ sẽ là câu trả lời, nếu không thì không có phép nén hiệu quả và câu trả lời là $n$.
Đặt $n$ chia hết cho $k$.
Sau đó, chuỗi có thể được phân chia thành các khối có độ dài $k$.
Theo định nghĩa của hàm tiền tố, tiền tố có độ dài $n - k$ sẽ bằng với hậu tố của nó.
Nhưng điều này có nghĩa là khối cuối cùng bằng khối trước đó.
Và khối trước nó phải bằng khối trước nó.
Và vân vân.
Kết quả là tất cả các khối đều bằng nhau, do đó chúng ta có thể nén chuỗi $s$ thành độ dài $k$.
Tất nhiên chúng ta vẫn cần chứng minh rằng đây thực sự là điều tối ưu.
Thật vậy, nếu có độ nén nhỏ hơn $k$ thì hàm tiền tố ở cuối sẽ lớn hơn $n - k$.
Vì vậy $k$ thực sự là câu trả lời.
Bây giờ chúng ta giả sử rằng $n$ không chia hết cho $k$.
Chúng tôi chứng minh rằng điều này ngụ ý rằng độ dài của câu trả lời là $n$.
Chúng tôi chứng minh điều đó bằng phản chứng.
Giả sử tồn tại câu trả lời và quá trình nén có độ dài $p$ ($p$ chia $n$).
Khi đó, giá trị cuối cùng của hàm tiền tố phải lớn hơn $n - p$, tức là hậu tố sẽ bao phủ một phần khối đầu tiên.
Bây giờ hãy xem xét khối thứ hai của chuỗi.
Vì tiền tố bằng với hậu tố và cả tiền tố và hậu tố đều bao trùm khối này và độ dịch chuyển của chúng so với nhau $k$ không chia độ dài khối $p$ (nếu không thì $k$ chia $n$), nên tất cả các ký tự của khối phải giống hệt nhau.
Nhưng khi đó, chuỗi chỉ bao gồm một ký tự được lặp đi lặp lại, do đó chúng ta có thể nén nó thành một chuỗi có kích thước $1$, kết quả là $k = 1$ và $k$ chia $n$.
Sự mâu thuẫn.
$$\overbrace{s_0 ~ s_1 ~ s_2 ~ s_3}^p ~ \overbrace{s_4 ~ s_5 ~ s_6 ~ s_7}^p$$

$$s_0 ~ s_1 ~ s_2 ~ \underbrace{\overbrace{s_3 ~ s_4 ~ s_5 ~ s_6}^p ~ s_7}_{\pi[7] = 5}$$

$$s_4 = s_3, ~ s_5 = s_4, ~ s_6 = s_5, ~ s_7 = s_6 ~ \Rightarrow ~ s_0 = s_1 = s_2 = s_3$$

### Xây dựng máy tự động theo chức năng tiền tố
Hãy quay lại phép nối hai chuỗi thông qua dấu phân cách, tức là đối với chuỗi $s$ và $t$, chúng ta tính hàm tiền tố cho chuỗi $s + \# + t$.
Rõ ràng, vì $\#$ là dấu phân cách nên giá trị của hàm tiền tố sẽ không bao giờ vượt quá $|s|$.
Theo đó, chỉ cần lưu trữ chuỗi $s + \#$ và các giá trị của hàm tiền tố cho chuỗi đó là đủ và chúng ta có thể tính toán hàm tiền tố cho tất cả ký tự tiếp theo một cách nhanh chóng:
$$\underbrace{s_0 ~ s_1 ~ \dots ~ s_{n-1} ~ \#}_{\text{need to store}} ~ \underbrace{t_0 ~ t_1 ~ \dots ~ t_{m-1}}_{\text{do not need to store}}$$

Thật vậy, trong tình huống như vậy, việc biết ký tự tiếp theo $c \in t$ và giá trị của hàm tiền tố của vị trí trước đó là đủ thông tin để tính giá trị tiếp theo của hàm tiền tố mà không cần sử dụng bất kỳ ký tự nào trước đó của chuỗi $t$ và giá trị của hàm tiền tố trong đó.
Nói cách khác, chúng ta có thể xây dựng một **automaton** (một máy trạng thái hữu hạn): trạng thái trong đó là giá trị hiện tại của hàm tiền tố và việc chuyển đổi từ trạng thái này sang trạng thái khác sẽ được thực hiện thông qua ký tự tiếp theo.
Do đó, ngay cả khi không có chuỗi $t$, chúng ta có thể xây dựng bảng chuyển đổi $(\text{old}_\pi, c) \rightarrow \text{new}_\pi$ bằng cách sử dụng thuật toán tương tự như khi tính toán bảng chuyển đổi:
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

Tuy nhiên, ở dạng này, thuật toán chạy trong thời gian $O(n^2 26)$ cho các chữ cái viết thường trong bảng chữ cái.
Lưu ý rằng chúng ta có thể áp dụng quy hoạch động và sử dụng các phần đã tính toán của bảng.
Bất cứ khi nào chúng tôi chuyển từ giá trị $j$ sang giá trị $\pi[j-1]$, chúng tôi thực sự muốn nói rằng quá trình chuyển đổi $(j, c)$ dẫn đến trạng thái giống như quá trình chuyển đổi như $(\pi[j-1], c)$ và câu trả lời này đã được tính toán chính xác.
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

Kết quả là chúng tôi xây dựng máy tự động trong thời gian $O(26 n)$.
Khi nào một máy tự động như vậy hữu ích?
Để bắt đầu, hãy nhớ rằng chúng ta sử dụng hàm tiền tố cho chuỗi $s + \# + t$ và các giá trị của nó chủ yếu cho một mục đích duy nhất: tìm tất cả các lần xuất hiện của chuỗi $s$ trong chuỗi $t$.
Do đó, lợi ích rõ ràng nhất của máy tự động này là ** tăng tốc tính toán tiền tố function** cho chuỗi $s + \# + t$.
Bằng cách xây dựng máy tự động cho $s + \#$, chúng tôi không còn cần lưu trữ chuỗi $s$ hoặc các giá trị của hàm tiền tố trong đó nữa.
Tất cả các chuyển đổi đã được tính toán trong bảng.
Nhưng có một ứng dụng thứ hai, ít rõ ràng hơn.
Chúng ta có thể sử dụng máy tự động khi chuỗi $t$ là một chuỗi **khổng lồ được xây dựng bằng cách sử dụng một số quy tắc**.
Ví dụ: đây có thể là chuỗi Gray hoặc chuỗi được hình thành bởi sự kết hợp đệ quy của một số chuỗi ngắn từ đầu vào.
Để hoàn thiện, chúng tôi sẽ giải quyết một vấn đề như vậy:
cho một số $k \le 10^5$ và một chuỗi $s$ có độ dài $\le 10^5$.
Chúng ta phải tính số lần xuất hiện của $s$ trong chuỗi $k$-th Gray.
Hãy nhớ lại rằng các chuỗi của Gray được xác định theo cách sau:
$$\begin{align}
g_1 &= \text{"a"}\\
g_2 &= \text{"aba"}\\
g_3 &= \text{"abacaba"}\\
g_4 &= \text{"abacabadabacaba"}
\end{align}$$

Trong những trường hợp như vậy, ngay cả việc xây dựng chuỗi $t$ cũng không thể thực hiện được vì độ dài vô cùng lớn của nó.
Chuỗi màu xám $k$-th có độ dài ký tự $2^k-1$.
Tuy nhiên, chúng ta có thể tính giá trị của hàm tiền tố ở cuối chuỗi một cách hiệu quả bằng cách chỉ biết giá trị của hàm tiền tố ở đầu chuỗi.
Ngoài chính máy tự động, chúng tôi còn tính toán các giá trị $G[i][j]$ - giá trị của máy tự động sau khi xử lý chuỗi $g_i$ bắt đầu bằng trạng thái $j$.
Ngoài ra, chúng tôi tính toán các giá trị $K[i][j]$ - số lần xuất hiện của $s$ trong $g_i$, trước khi xử lý $g_i$ bắt đầu bằng trạng thái $j$.
Trên thực tế, $K[i][j]$ là số lần hàm tiền tố nhận giá trị $|s|$ trong khi thực hiện các thao tác.
Câu trả lời cho vấn đề khi đó sẽ là $K[k][0]$.
Làm thế nào chúng ta có thể tính toán những giá trị này?
Đầu tiên, các giá trị cơ bản là $G[0][j] = j$ và $K[0][j] = 0$.
Và tất cả các giá trị tiếp theo có thể được tính từ các giá trị trước đó và sử dụng máy tự động.
Để tính giá trị cho một số $i$, chúng ta nhớ rằng chuỗi $g_i$ bao gồm $g_{i-1}$, ký tự $i$ của bảng chữ cái và $g_{i-1}$.
Do đó, máy tự động sẽ chuyển sang trạng thái:
$$\text{mid} = \text{aut}[G[i-1][j]][i]$$

$$G[i][j] = G[i-1][\text{mid}]$$

Các giá trị của $K[i][j]$ cũng có thể được đếm dễ dàng.
$$K[i][j] = K[i-1][j] + (\text{mid} == |s|) + K[i-1][\text{mid}]$$

Vì vậy, chúng ta có thể giải bài toán cho chuỗi Gray và tương tự như vậy cũng có rất nhiều bài toán tương tự khác.
Ví dụ: phương pháp tương tự cũng giải quyết được vấn đề sau:
chúng ta được cấp một chuỗi $s$ và một số mẫu $t_i$, mỗi mẫu được chỉ định như sau:
nó là một chuỗi ký tự thông thường và có thể có một số lần chèn đệ quy của các chuỗi trước đó có dạng $t_k^{\text{cnt}}$, có nghĩa là tại vị trí này chúng ta phải chèn chuỗi $t_k$ $\text{cnt}$ lần.
Một ví dụ về các mẫu như vậy:
$$\begin{align}
t_1 &= \text{"abdeca"}\\
t_2 &= \text{"abc"} + t_1^{30} + \text{"abd"}\\
t_3 &= t_2^{50} + t_1^{100}\\
t_4 &= t_2^{10} + t_3^{100}
\end{align}$$

Các phép thay thế đệ quy sẽ làm tăng chuỗi lên để độ dài của chúng có thể đạt tới thứ tự $100^{100}$.
Chúng ta phải tìm số lần chuỗi $s$ xuất hiện trong mỗi chuỗi.
Vấn đề có thể được giải quyết theo cách tương tự bằng cách xây dựng máy tự động của hàm tiền tố và sau đó chúng tôi tính toán các chuyển đổi cho từng mẫu bằng cách sử dụng các kết quả trước đó.
## Bài tập thực hành
* [UVA # 455 "Chuỗi định kỳ"](http://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=396)
* [UVA # 11022 "Bao thanh toán chuỗi"](http://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=1963)
* [UVA #11452 "Khiêu vũ táo bạo"](http://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=2447)
* [UVA 12604 - Mật mã Caesar](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=4282)
* [UVA 12467 - Từ bí mật](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=3911)
* [UVA 11019 - Bộ so khớp ma trận](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=1960)
* [SPOJ - Tìm mẫu](http://www.spoj.com/problems/NAJPF/)
* [SPOJ - Cây kim đáy bể](https://www.spoj.com/problems/NHAY/)
* [Codeforces - Quốc ca Berland](http://codeforces.com/contest/808/problem/G)
* [Codeforces - MUH và Tường khối](http://codeforces.com/problemset/problem/471/D)
* [Codeforces - Tiền tố và Hậu tố](https://codeforces.com/contest/432/problem/D)