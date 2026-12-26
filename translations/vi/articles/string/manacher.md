---
title: Manacher's Algorithm - Finding all sub-palindromes in O(N)
tags:
  - Translated
e_maxx_link: palindromes_count
---

> **B?n d?ch:** [B?i g?c](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/string/manacher.md); gi?y ph?p [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Thuật toán # Manacher - Tìm tất cả các palindrome phụ trong $O(N)$
## Tuyên bố
Cho chuỗi $s$ có độ dài $n$. Tìm tất cả các cặp $(i, j)$ sao cho chuỗi con $s[i\dots j]$ là một chuỗi palindrome. Chuỗi $t$ là một chuỗi palindrome khi $t = t_{rev}$ ($t_{rev}$ là một chuỗi đảo ngược cho $t$).
## Tuyên bố chính xác hơn
Trong trường hợp xấu nhất, chuỗi có thể có tới các chuỗi con palindromic $O(n^2)$ và thoạt nhìn có vẻ như không có thuật toán tuyến tính nào cho vấn đề này.
Nhưng thông tin về các palindromes có thể được lưu giữ **in một cách ngắn gọn**: với mỗi vị trí $i$, chúng ta sẽ tìm thấy số lượng palindrome không trống tập trung ở vị trí này.
Các palindrome có tâm chung tạo thành một chuỗi liền kề, nghĩa là nếu chúng ta có một palindrome có độ dài $l$ có tâm ở $i$ thì chúng ta cũng có các palindrome có độ dài $l-2$, $l-4$, v.v. cũng có tâm ở $i$. Do đó, chúng tôi sẽ thu thập thông tin về tất cả các chuỗi con palindromic theo cách này.
Các palindrome có độ dài chẵn và lẻ được tính riêng thành $d_{odd}[i]$ và $d_{even}[i]$. Đối với các bảng màu có độ dài chẵn, chúng tôi giả định rằng chúng được căn giữa ở vị trí $i$ nếu hai ký tự trung tâm của chúng là $s[i]$ và $s[i-1]$.
Ví dụ: chuỗi $s = abababc$ có ba palindrome có độ dài lẻ với tâm ở vị trí $s[3] = b$, i. đ. $d_{odd}[3] = 3$:
$$a\ \overbrace{b\ a\ \underbrace{b}_{s_3}\ a\ b}^{d_{odd}[3]=3} c$$

Và chuỗi $s = cbaabd$ có hai palindrome có độ dài bằng nhau với tâm ở vị trí $s[3] = a$, i. đ. $d_{even}[3] = 2$:
$$c\ \overbrace{b\ a\ \underbrace{a}_{s_3}\ b}^{d_{even}[3]=2} d$$

Một thực tế đáng ngạc nhiên là có một thuật toán đủ đơn giản để tính toán các "mảng palindromity" $d_{odd}[]$ và $d_{even}[]$ này theo thời gian tuyến tính. Thuật toán được mô tả trong bài viết này.
Giải pháp ## 
Nói chung, vấn đề này có nhiều giải pháp: với [Băm chuỗi](string-hashing.md), vấn đề này có thể được giải quyết trong $O(n\cdot \log n)$, và với [Cây hậu tố](suffix-tree-ukkonen.md) và LCA nhanh, vấn đề này có thể được giải quyết trong $O(n)$.
Nhưng phương pháp được mô tả ở đây là ** đủ ** đơn giản hơn và có ít hằng số ẩn hơn về thời gian cũng như độ phức tạp của bộ nhớ. Thuật toán này được phát hiện bởi **Glenn K. Manacher** vào năm 1975.
Một cách hiện đại khác để giải quyết vấn đề này và xử lý các palindrome nói chung là thông qua cái gọi là cây palindromic, hay eertree.
## Thuật toán tầm thường
Để tránh sự mơ hồ trong phần mô tả sâu hơn, chúng tôi biểu thị "thuật toán tầm thường" là gì.
Đó là thuật toán thực hiện như sau. Đối với mỗi vị trí trung tâm $i$, nó cố gắng tăng câu trả lời lên một miễn là có thể, mỗi lần so sánh một cặp ký tự tương ứng.
Thuật toán như vậy chậm, nó chỉ có thể tính toán câu trả lời trong $O(n^2)$.
Việc thực hiện thuật toán tầm thường là:
```cpp
vector<int> manacher_odd_trivial(string s) {
    int n = s.size();
    s = "$" + s + "^";
    vector<int> p(n + 2);
    for(int i = 1; i <= n; i++) {
        while(s[i - p[i]] == s[i + p[i]]) {
            p[i]++;
        }
    }
    return vector<int>(begin(p) + 1, end(p) - 1);
}
```

Ký tự đầu cuối `$` và `^` được sử dụng để tránh xử lý riêng các đầu của chuỗi.
Thuật toán của ## Manacher
Chúng tôi mô tả thuật toán để tìm tất cả các palindrome con có độ dài lẻ, i. đ. để tính toán $d_{odd}[]$.
Để tính toán nhanh, chúng tôi sẽ duy trì các đường viền độc quyền **clusive $(l, r)$** của palindrome (phụ) ngoài cùng bên phải được tìm thấy (tức là palindrome (phụ) ngoài cùng bên phải hiện tại là $s[l+1] s[l+2] \dots s[r-1]$). Ban đầu chúng tôi đặt $l = 0, r = 1$, tương ứng với chuỗi trống.
Vì vậy, chúng tôi muốn tính $d_{odd}[i]$ cho $i$ tiếp theo và tất cả các giá trị trước đó trong $d_{odd}[]$ đã được tính toán. Chúng tôi làm như sau:
* Nếu $i$ nằm ngoài bảng màu phụ hiện tại, i. đ. $i \geq r$, chúng ta sẽ khởi chạy thuật toán tầm thường.    
Vì vậy, chúng tôi sẽ tăng $d_{odd}[i]$ liên tục và kiểm tra mỗi lần xem chuỗi con ngoài cùng bên phải hiện tại $[i - d_{odd}[i]\dots i + d_{odd}[i]]$ có phải là một bảng màu hay không. Khi chúng tôi tìm thấy điểm không khớp đầu tiên hoặc đáp ứng các ranh giới của $s$, chúng tôi sẽ dừng lại. Trong trường hợp này, cuối cùng chúng tôi đã tính được $d_{odd}[i]$. Sau này, chúng ta không được quên cập nhật $(l, r)$. $r$ nên được cập nhật để nó đại diện cho đường viền bên phải độc quyền của palindrome phụ ngoài cùng bên phải hiện tại (do đó chỉ mục cuối cùng của nó là $r - 1$).
* Bây giờ hãy xem xét trường hợp khi $i \le r$. Chúng tôi sẽ cố gắng trích xuất một số thông tin từ các giá trị đã được tính toán trong $d_{odd}[]$. Vì vậy, hãy tìm vị trí "gương" của $i$ trong bảng màu phụ $(l, r)$, tức là chúng ta sẽ nhận được vị trí $j = l + (r - i)$ và chúng ta kiểm tra giá trị của $d_{odd}[j]$. Bởi vì $j$ là vị trí đối xứng với $i$ đối với $(l+r)/2$, nên chúng ta có thể **hầu như luôn luôn** gán $d_{odd}[i] = d_{odd}[j]$. Minh họa điều này (palindrome xung quanh $j$ thực sự được "sao chép" vào palindrome xung quanh $i$):    
    $$
\ldots\ 
    \overbrace{
        s_{l+1}\ \ldots\ 
        \underbrace{
            s_{j-d_{odd[j]+1}\ \ldots\ s_j\ \ldots\ s_{j+d_{odd[j]-1}\ 
        }_\văn bản{palindrome}\ 
        \ldots\ 
        \underbrace{
            s_{i-d_{odd[j]+1}\ \ldots\ s_i\ \ldots\ s_{i+d_{odd[j]-1}\ 
        }_\văn bản{palindrome}\ 
        \ldots\ s_{r-1}\ 
    }^\text{palindrome}\ 
    \ldots    $$
    
Nhưng có một trường hợp khó xử lý **** một cách chính xác: khi bảng màu "bên trong" đạt đến đường viền của bảng màu "bên ngoài", i. đ. $j - d_{odd}[j] \le l$ (hoặc tương tự, $i + d_{odd}[j] \ge r$). Bởi vì tính đối xứng bên ngoài palindrome "bên ngoài" không được đảm bảo nên chỉ gán $d_{odd}[i] = d_{odd}[j]$ sẽ không chính xác: chúng tôi không có đủ dữ liệu để tuyên bố rằng palindrome ở vị trí $i$ có cùng độ dài.    
Trên thực tế, hiện tại chúng ta nên hạn chế độ dài của palindrome, tức là. đ. chỉ định $d_{odd}[i] = r - i$ để xử lý chính xác các tình huống đó. Sau đó, chúng tôi sẽ chạy thuật toán tầm thường để cố gắng tăng $d_{odd}[i]$ khi có thể.    
Minh họa trường hợp này (palindrome có trung tâm $j$ bị hạn chế để phù hợp với palindrome "bên ngoài"):    
    $$
\ldots\ 
    \overbrace{
        \underbrace{
            s_{l+1}\ \ldots\ s_j\ \ldots\ s_{j+(j-l)-1}\ 
        }_\văn bản{palindrome}\ 
        \ldots\ 
        \underbrace{
            s_{i-(r-i)+1}\ \ldots\ s_i\ \ldots\ s_{r-1}
        }_\văn bản{palindrome}\ 
    }^\text{palindrome}\ 
    \underbrace{
        \ldots \ldots \ldots \ldots \ldots
    }_\text{thử di chuyển tới đây}    $$
    
Trong hình minh họa cho thấy rằng bảng màu có tâm $j$ có thể lớn hơn và nằm ngoài bảng màu "bên ngoài", nhưng, với $i$ làm trung tâm, chúng ta chỉ có thể sử dụng phần hoàn toàn phù hợp với bảng màu "bên ngoài". Nhưng câu trả lời cho vị trí $i$ ($d_{odd}[i]$) có thể lớn hơn nhiều so với phần này, vì vậy tiếp theo chúng ta sẽ chạy thuật toán tầm thường để cố gắng phát triển nó bên ngoài bảng màu "bên ngoài" của chúng ta, tức là. đ. đến khu vực "thử di chuyển đến đây".
Một lần nữa, chúng ta không nên quên cập nhật các giá trị $(l, r)$ sau khi tính toán từng $d_{odd}[i]$.
## Độ phức tạp của thuật toán Manacher
Thoạt nhìn, không rõ ràng rằng thuật toán này có độ phức tạp thời gian tuyến tính, bởi vì chúng ta thường chạy thuật toán đơn giản trong khi tìm kiếm câu trả lời cho một vị trí cụ thể.
Tuy nhiên, phân tích cẩn thận hơn cho thấy thuật toán là tuyến tính. Trên thực tế, [Thuật toán xây dựng hàm Z](z-function.md), trông giống với thuật toán này, cũng hoạt động theo thời gian tuyến tính.
Chúng ta có thể nhận thấy rằng mỗi lần lặp lại thuật toán tầm thường sẽ tăng $r$ lên một. Ngoài ra, $r$ không thể giảm trong quá trình thuật toán. Vì vậy, thuật toán tầm thường sẽ thực hiện tổng số lần lặp $O(n)$.
Các phần khác của thuật toán Manacher hoạt động rõ ràng theo thời gian tuyến tính. Do đó, chúng ta nhận được độ phức tạp về thời gian $O(n)$.
## Thực hiện thuật toán Manacher
Để tính $d_{odd}[]$, chúng tôi nhận được đoạn mã sau. Những điều cần lưu ý:
 - $i$ là chỉ mục của chữ cái ở giữa của bảng màu hiện tại.
 - Nếu $i$ vượt quá $r$, $d_{odd}[i]$ được khởi tạo thành 0.
 - Nếu $i$ không vượt quá $r$, $d_{odd}[i]$ được khởi tạo thành $d_{odd}[j]$, trong đó $j$ là vị trí phản chiếu của $i$ trong $(l,r)$, hoặc $d_{odd}[i]$ bị giới hạn ở kích thước của bảng màu "bên ngoài".
 - Vòng lặp while biểu thị thuật toán tầm thường. Chúng tôi khởi chạy nó bất kể giá trị của $k$.
 - Nếu kích thước của bảng màu có tâm tại $i$ là $x$ thì $d_{odd}[i]$ lưu trữ $\frac{x+1}{2}$.
```{.cpp file=manacher_odd}
vector<int> manacher_odd(string s) {
    int n = s.size();
    s = "$" + s + "^";
    vector<int> p(n + 2);
    int l = 0, r = 1;
    for(int i = 1; i <= n; i++) {
        if(i <= r) {
            p[i] = min(r - i, p[l + (r - i)]);
        }
        while(s[i - p[i]] == s[i + p[i]]) {
            p[i]++;
        }
        if(i + p[i] > r) {
            l = i - p[i], r = i + p[i];
        }
    }
    return vector<int>(begin(p) + 1, end(p) - 1);
}
```

## Làm việc với các số chẵn lẻ
Mặc dù có thể triển khai thuật toán Manacher cho các độ dài chẵn và lẻ riêng biệt, nhưng việc triển khai phiên bản cho các độ dài chẵn thường được coi là khó khăn hơn vì nó kém tự nhiên hơn và dễ dẫn đến các lỗi riêng lẻ.
Để giảm thiểu điều này, có thể quy toàn bộ vấn đề về trường hợp chúng ta chỉ xử lý các palindrome có độ dài lẻ. Để làm điều này, chúng ta có thể đặt một ký tự `#` bổ sung giữa mỗi chữ cái trong chuỗi cũng như ở đầu và cuối chuỗi:
$$abcbcba \to \#a\#b\#c\#b\#c\#b\#a\#,$$

$$d = [1,2,1,2,1,4,1,8,1,4,1,2,1,2,1].$$

Như bạn có thể thấy, $d[2i]=2 d_{even}[i]+1$ và $d[2i+1]=2 d_{odd}[i]$ trong đó $d$ biểu thị mảng Manacher cho các bảng màu có độ dài lẻ trong chuỗi được nối với `#`, trong khi $d_{odd}$ và $d_{even}$ tương ứng với các mảng được xác định ở trên trong chuỗi ban đầu.
Thật vậy, các ký tự `#` không ảnh hưởng đến các palindrome có độ dài lẻ, vốn vẫn được căn giữa trong các ký tự của chuỗi ban đầu, nhưng giờ đây các palindrome có độ dài chẵn của chuỗi ban đầu là các palindrome có độ dài lẻ của chuỗi mới được căn giữa bằng các ký tự `#`.
Lưu ý rằng $d[2i]$ và $d[2i+1]$ về cơ bản là độ dài tăng thêm $1$ của các palindrome có độ dài chẵn và lẻ lớn nhất có tâm tương ứng ở $i$.
Việc giảm được thực hiện như sau:
```cpp
vector<int> manacher(string s) {
    string t;
    for(auto c: s) {
        t += string("#") + c;
    }
    auto res = manacher_odd(t + "#");
    return vector<int>(begin(res) + 1, end(res) - 1);
}
```

Để đơn giản, việc chia mảng thành $d_{odd}$ và $d_{even}$ cũng như tính toán rõ ràng của chúng sẽ bị bỏ qua.
## Sự cố
- [Trình kiểm tra thư viện - Liệt kê các bảng màu](https://judge.yosupo.jp/problem/enumerate_palindromes)
- [Bảng màu dài nhất](https://cses.fi/problemset/task/1111)
- [UVA 11475 - Mở rộng sang Palindrome](https://onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&category=26&page=show_problem&problem=2470)
- [GYM - (Q) QueryreuQ](https://codeforces.com/gym/101806/problem/Q)
- [CF - Palindrome Tiền tố-Hậu tố](https://codeforces.com/contest/1326/problem/D2)
- [SPOJ - Số lượng Palindromes](https://www.spoj.com/problems/NUMOFPAL/)
- [Katis - Palindromes](https://open.kattis.com/problems/palindromes)
