---
title: Manacher's Algorithm - Finding all sub-palindromes in O(N)
tags:
  - Translated
e_maxx_link: palindromes_count
---
# Thuật toán Manacher - Tìm mọi xâu con đối xứng trong $O(N)$ { #manachers-algorithm-finding-all-sub-palindromes-in-on }

## Phát biểu bài toán { #statement }

Cho xâu $s$ độ dài $n$. Hãy tìm mọi cặp $(i, j)$ sao cho xâu con $s[i\dots j]$ là xâu đối xứng (palindrome). Xâu $t$ là đối xứng khi $t = t_{rev}$ ($t_{rev}$ là xâu đảo ngược của $t$).

## Phát biểu chính xác hơn { #more-precise-statement }

Trong trường hợp xấu nhất, một xâu có thể có đến $O(n^2)$ xâu con đối xứng, và thoạt nhìn có vẻ không tồn tại thuật toán tuyến tính cho bài toán này.

Tuy nhiên thông tin về các xâu đối xứng có thể được lưu **một cách gọn**: với mỗi vị trí $i$, ta tìm số xâu đối xứng không rỗng có tâm tại vị trí đó.

Các xâu đối xứng có cùng tâm tạo thành một chuỗi liên tục, tức là nếu có một xâu đối xứng độ dài $l$ tâm tại $i$ thì cũng có các xâu đối xứng độ dài $l-2$, $l-4$, v.v. cùng tâm tại $i$. Vì vậy, theo cách này ta thu thập được thông tin về mọi xâu con đối xứng.

Xâu đối xứng độ dài lẻ và độ dài chẵn được tính riêng qua $d_{odd}[i]$ và $d_{even}[i]$. Với xâu đối xứng độ dài chẵn, ta quy ước tâm của nó ở vị trí $i$ nếu hai ký tự ở giữa là $s[i]$ và $s[i-1]$.

Ví dụ, xâu $s = abababc$ có ba xâu đối xứng độ dài lẻ với tâm tại vị trí $s[3] = b$, tức là $d_{odd}[3] = 3$:

$$a\ \overbrace{b\ a\ \underbrace{b}_{s_3}\ a\ b}^{d_{odd}[3]=3} c$$

Còn xâu $s = cbaabd$ có hai xâu đối xứng độ dài chẵn với tâm tại vị trí $s[3] = a$, tức là $d_{even}[3] = 2$:

$$c\ \overbrace{b\ a\ \underbrace{a}_{s_3}\ b}^{d_{even}[3]=2} d$$

Điều đáng ngạc nhiên là có một thuật toán đủ đơn giản tính được các "mảng tính đối xứng" $d_{odd}[]$ và $d_{even}[]$ này trong thời gian tuyến tính. Bài này mô tả thuật toán đó.

## Lời giải { #solution }

Nhìn chung bài toán này có nhiều lời giải: với [băm xâu](string-hashing.md) giải được trong $O(n\cdot \log n)$, còn với [cây hậu tố](suffix-tree-ukkonen.md) và LCA nhanh thì giải được trong $O(n)$.

Nhưng phương pháp mô tả ở đây đơn giản hơn **nhiều** và có hằng số ẩn nhỏ hơn cả về thời gian lẫn bộ nhớ. Thuật toán này do **Glenn K. Manacher** phát hiện năm 1975.

Một cách hiện đại khác để giải bài này, và để xử lý xâu đối xứng nói chung, là dùng cái gọi là cây palindrome, hay eertree.

## Thuật toán trực tiếp { #trivial-algorithm }

Để tránh nhập nhằng trong phần mô tả sau, ta nói rõ thế nào là "thuật toán trực tiếp".

Đó là thuật toán làm như sau. Với mỗi vị trí tâm $i$, nó thử tăng đáp án lên một chừng nào còn có thể, mỗi lần so sánh một cặp ký tự tương ứng.

Thuật toán như vậy chậm, nó chỉ tính được đáp án trong $O(n^2)$.

Cài đặt của thuật toán trực tiếp là:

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

Các ký tự chặn `$` và `^` được dùng để khỏi phải xử lý riêng hai đầu xâu.

## Thuật toán Manacher { #manachers-algorithm }

Ta mô tả thuật toán tìm mọi xâu con đối xứng độ dài lẻ, tức là tính $d_{odd}[]$.

Để tính nhanh, ta duy trì **các biên mở $(l, r)$** (không tính hai đầu) của xâu (con) đối xứng nằm lệch về bên phải nhất đã tìm được (tức là xâu đối xứng bên phải nhất hiện tại là $s[l+1] s[l+2] \dots s[r-1]$). Ban đầu ta đặt $l = 0, r = 1$, ứng với xâu rỗng.

Bây giờ ta muốn tính $d_{odd}[i]$ cho $i$ tiếp theo, và mọi giá trị trước đó trong $d_{odd}[]$ đã được tính. Ta làm như sau:

* Nếu $i$ nằm ngoài xâu con đối xứng hiện tại, tức là $i \geq r$, ta chỉ việc chạy thuật toán trực tiếp.
    
    Như vậy ta tăng dần $d_{odd}[i]$ và mỗi lần kiểm tra xem xâu con đang xét $[i - d_{odd}[i]\dots i + d_{odd}[i]]$ có đối xứng không. Khi gặp ký tự không khớp đầu tiên hoặc chạm biên của $s$ thì dừng. Lúc này ta đã tính xong $d_{odd}[i]$. Sau đó, đừng quên cập nhật $(l, r)$. $r$ phải được cập nhật sao cho nó là biên phải mở của xâu con đối xứng bên phải nhất hiện tại (do đó chỉ số cuối của xâu này là $r - 1$).

* Bây giờ xét trường hợp $i \le r$. Ta sẽ thử khai thác thông tin từ các giá trị đã tính trong $d_{odd}[]$. Cụ thể, hãy tìm vị trí "đối xứng" của $i$ trong xâu con đối xứng $(l, r)$, tức là vị trí $j = l + (r - i)$, rồi xem giá trị $d_{odd}[j]$. Vì $j$ là vị trí đối xứng với $i$ qua $(l+r)/2$, ta **hầu như luôn** có thể gán $d_{odd}[i] = d_{odd}[j]$. Hình minh họa (xâu đối xứng quanh $j$ thực chất được "sao chép" sang xâu đối xứng quanh $i$):
    
    $$
    \ldots\ 
    \overbrace{
        s_{l+1}\ \ldots\ 
        \underbrace{
            s_{j-d_{odd}[j]+1}\ \ldots\ s_j\ \ldots\ s_{j+d_{odd}[j]-1}\ 
        }_\text{đối xứng}\ 
        \ldots\ 
        \underbrace{
            s_{i-d_{odd}[j]+1}\ \ldots\ s_i\ \ldots\ s_{i+d_{odd}[j]-1}\ 
        }_\text{đối xứng}\ 
        \ldots\ s_{r-1}\ 
    }^\text{đối xứng}\ 
    \ldots
    $$
    
    Nhưng có một **trường hợp rắc rối** phải xử lý đúng: khi xâu đối xứng "bên trong" chạm đến biên của xâu "bên ngoài", tức là $j - d_{odd}[j] \le l$ (hay tương đương, $i + d_{odd}[j] \ge r$). Vì tính đối xứng bên ngoài xâu "bên ngoài" không được bảo đảm, chỉ gán $d_{odd}[i] = d_{odd}[j]$ sẽ sai: ta không có đủ dữ kiện để khẳng định xâu đối xứng tại vị trí $i$ có cùng độ dài.
    
    Thực ra, để xử lý đúng những tình huống này, trước mắt ta phải giới hạn độ dài xâu đối xứng, tức là gán $d_{odd}[i] = r - i$. Sau đó ta chạy thuật toán trực tiếp, nó sẽ thử tăng $d_{odd}[i]$ chừng nào còn có thể.
    
    Minh họa trường hợp này (xâu đối xứng tâm $j$ bị giới hạn để nằm trong xâu "bên ngoài"):
    
    $$
    \ldots\ 
    \overbrace{
        \underbrace{
            s_{l+1}\ \ldots\ s_j\ \ldots\ s_{j+(j-l)-1}\ 
        }_\text{đối xứng}\ 
        \ldots\ 
        \underbrace{
            s_{i-(r-i)+1}\ \ldots\ s_i\ \ldots\ s_{r-1}
        }_\text{đối xứng}\ 
    }^\text{đối xứng}\ 
    \underbrace{
        \ldots \ldots \ldots \ldots \ldots
    }_\text{thử mở rộng đến đây}
    $$
    
    Hình minh họa cho thấy xâu đối xứng tâm $j$ có thể lớn hơn và vượt ra ngoài xâu "bên ngoài", nhưng với $i$ làm tâm, ta chỉ dùng được phần nằm trọn trong xâu "bên ngoài". Tuy vậy đáp án cho vị trí $i$ ($d_{odd}[i]$) có thể lớn hơn phần này nhiều, nên tiếp theo ta chạy thuật toán trực tiếp để thử mở rộng nó ra ngoài xâu "bên ngoài", tức là sang vùng "thử mở rộng đến đây".

Một lần nữa, đừng quên cập nhật giá trị $(l, r)$ sau khi tính mỗi $d_{odd}[i]$.

## Độ phức tạp của thuật toán Manacher { #complexity-of-manachers-algorithm }

Thoạt nhìn không hiển nhiên là thuật toán này có độ phức tạp thời gian tuyến tính, vì ta thường chạy thuật toán ngây thơ khi tìm đáp án cho một vị trí.

Tuy nhiên, phân tích kỹ hơn cho thấy thuật toán là tuyến tính. Thực ra, [thuật toán xây dựng hàm Z](z-function.md), trông giống thuật toán này, cũng chạy trong thời gian tuyến tính.

Có thể thấy mỗi lần lặp của thuật toán trực tiếp làm $r$ tăng thêm một. Ngoài ra $r$ không thể giảm trong suốt thuật toán. Vì vậy thuật toán trực tiếp sẽ lặp tổng cộng $O(n)$ lần.

Các phần còn lại của thuật toán Manacher hiển nhiên chạy trong thời gian tuyến tính. Do đó ta được độ phức tạp thời gian $O(n)$.

## Cài đặt thuật toán Manacher { #implementation-of-manachers-algorithm }

Để tính $d_{odd}[]$, ta có đoạn mã sau. Một số điểm cần lưu ý:

 - $i$ là chỉ số của ký tự ở tâm xâu đối xứng hiện tại.
 - Nếu $i$ vượt quá $r$, $d_{odd}[i]$ được khởi tạo bằng 0.
 - Nếu $i$ không vượt quá $r$, $d_{odd}[i]$ được khởi tạo hoặc bằng $d_{odd}[j]$, trong đó $j$ là vị trí đối xứng của $i$ trong $(l,r)$, hoặc $d_{odd}[i]$ bị giới hạn theo kích thước của xâu đối xứng "bên ngoài".
 - Vòng while thể hiện thuật toán trực tiếp. Ta chạy nó bất kể giá trị của $k$.
 - Nếu kích thước xâu đối xứng tâm tại $i$ là $x$, thì $d_{odd}[i]$ lưu $\frac{x+1}{2}$.

 <!-- vi:them -->
 > **Ghi chú của người dịch:** Cài đặt hiện tại không có biến $k$; ý là vòng lặp while luôn được chạy sau bước khởi tạo.
 <!-- /vi:them -->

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

## Làm việc với tính chẵn lẻ { #working-with-parities }

Mặc dù có thể cài đặt thuật toán Manacher riêng cho độ dài lẻ và độ dài chẵn, cài đặt cho độ dài chẵn thường được xem là khó hơn, vì nó kém tự nhiên và dễ dẫn đến lỗi lệch một đơn vị.

Để khắc phục, có thể quy toàn bộ bài toán về trường hợp chỉ xử lý xâu đối xứng độ dài lẻ. Muốn vậy, ta chèn thêm ký tự `#` vào giữa các chữ cái của xâu, cũng như ở đầu và cuối xâu:

$$abcbcba \to \#a\#b\#c\#b\#c\#b\#a\#,$$

$$d = [1,2,1,2,1,4,1,8,1,4,1,2,1,2,1].$$

Như bạn thấy, $d[2i]=2 d_{even}[i]+1$ và $d[2i+1]=2 d_{odd}[i]$, trong đó $d$ là mảng Manacher cho xâu đối xứng độ dài lẻ trên xâu đã chèn `#`, còn $d_{odd}$ và $d_{even}$ ứng với các mảng định nghĩa ở trên cho xâu ban đầu.

Thật vậy, các ký tự `#` không ảnh hưởng đến các xâu đối xứng độ dài lẻ, tâm của chúng vẫn ở các ký tự của xâu ban đầu, còn các xâu đối xứng độ dài chẵn của xâu ban đầu giờ trở thành xâu đối xứng độ dài lẻ của xâu mới với tâm ở các ký tự `#`.

Lưu ý rằng $d[2i]$ và $d[2i+1]$ về bản chất là độ dài, cộng thêm $1$, của xâu đối xứng lẻ và chẵn lớn nhất có tâm tại $i$ tương ứng.

<!-- vi:them -->
> **Ghi chú của người dịch:** Thứ tự đúng phải ngược lại: $d[2i]$ ứng với xâu đối xứng độ dài chẵn, còn $d[2i+1]$ ứng với độ dài lẻ.
<!-- /vi:them -->

Phép quy về này được cài đặt như sau:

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

Để đơn giản, việc tách mảng thành $d_{odd}$ và $d_{even}$ cũng như tính tường minh chúng được bỏ qua.

## Bài tập { #problems }

- [Library Checker - Enumerate Palindromes](https://judge.yosupo.jp/problem/enumerate_palindromes)
- [Longest Palindrome](https://cses.fi/problemset/task/1111)
- [UVA 11475 - Extend to Palindrome](https://onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&category=26&page=show_problem&problem=2470)
- [GYM - (Q) QueryreuQ](https://codeforces.com/gym/101806/problem/Q)
- [CF - Prefix-Suffix Palindrome](https://codeforces.com/contest/1326/problem/D2)
- [SPOJ - Number of Palindromes](https://www.spoj.com/problems/NUMOFPAL/)
- [Kattis - Palindromes](https://open.kattis.com/problems/palindromes)

