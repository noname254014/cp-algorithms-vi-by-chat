---
tags:
  - Translated
e_maxx_link: string_hashes
---

> **B?n d?ch:** [B?i g?c](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/string/string-hashing.md); gi?y ph?p [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Băm chuỗi
Thuật toán băm rất hữu ích trong việc giải quyết rất nhiều vấn đề.
Chúng tôi muốn giải quyết vấn đề so sánh chuỗi một cách hiệu quả.
Cách mạnh mẽ để làm như vậy chỉ là so sánh các chữ cái của cả hai chuỗi, có độ phức tạp về thời gian là $O(\min(n_1, n_2))$ nếu $n_1$ và $n_2$ là kích thước của hai chuỗi.
Chúng tôi muốn làm tốt hơn.
Ý tưởng đằng sau việc băm chuỗi như sau: chúng tôi ánh xạ từng chuỗi thành một số nguyên và so sánh các chuỗi đó thay vì các chuỗi.
Việc làm này cho phép chúng tôi giảm thời gian thực hiện so sánh chuỗi với $O(1)$.
Để chuyển đổi, chúng ta cần cái gọi là hàm **hash**.
Mục tiêu của nó là chuyển đổi một chuỗi thành một số nguyên, được gọi là **hash** của chuỗi.
Phải thỏa mãn điều kiện sau: nếu hai chuỗi $s$ và $t$ bằng nhau ($s = t$), thì giá trị băm của chúng cũng phải bằng nhau ($\text{hash}(s) = \text{hash}(t)$).
Nếu không, chúng ta sẽ không thể so sánh các chuỗi.
Lưu ý, hướng ngược lại không nhất thiết phải giữ nguyên.
Nếu số băm bằng nhau ($\text{hash}(s) = \text{hash}(t)$), thì các chuỗi không nhất thiết phải bằng nhau.
Ví dụ. hàm băm hợp lệ sẽ chỉ đơn giản là $\text{hash}(s) = 0$ cho mỗi $s$.
Bây giờ, đây chỉ là một ví dụ ngu ngốc, vì hàm này sẽ hoàn toàn vô dụng, nhưng nó là hàm băm hợp lệ.
Lý do tại sao hướng ngược lại không nhất thiết phải giữ là vì có nhiều dây theo cấp số nhân.
Nếu chúng ta chỉ muốn hàm băm này phân biệt giữa tất cả các chuỗi bao gồm các ký tự chữ thường có độ dài nhỏ hơn 15, thì hàm băm sẽ không vừa với số nguyên 64 bit (ví dụ: dài không dấu) nữa, vì có quá nhiều ký tự như vậy.
Và tất nhiên, chúng ta không muốn so sánh các số nguyên dài tùy ý, vì điều này cũng sẽ có độ phức tạp $O(n)$.
Vì vậy, thông thường chúng ta muốn hàm băm ánh xạ các chuỗi thành các số có phạm vi cố định $[0, m)$, khi đó việc so sánh các chuỗi chỉ là so sánh hai số nguyên có độ dài cố định.
Và tất nhiên, chúng tôi muốn $\text{hash}(s) \neq \text{hash}(t)$ rất có khả năng xảy ra nếu $s \neq t$.
Đó là phần quan trọng mà bạn phải ghi nhớ.
Việc sử dụng hàm băm sẽ không chính xác 100% vì hai chuỗi hoàn toàn khác nhau có thể có cùng một hàm băm (các hàm băm va chạm nhau).
Tuy nhiên, trong phần lớn các nhiệm vụ, điều này có thể được bỏ qua một cách an toàn vì xác suất băm của hai chuỗi khác nhau va chạm vẫn rất nhỏ.
Và chúng ta sẽ thảo luận về một số kỹ thuật trong bài viết này để giữ xác suất va chạm ở mức rất thấp.
## Tính toán hàm băm của chuỗi
Cách tốt và được sử dụng rộng rãi để xác định hàm băm của chuỗi $s$ có độ dài $n$ là
$$\begin{align}
\text{hash}(s) &= s[0] + s[1] \cdot p + s[2] \cdot p^2 + ... + s[n-1] \cdot p^{n-1} \mod m \\
&= \sum_{i=0}^{n-1} s[i] \cdot p^i \mod m,
\end{align}$$

trong đó $p$ và $m$ là một số số dương được chọn.
Nó được gọi là hàm băm cuộn đa thức ****.
Thật hợp lý khi đặt $p$ thành số nguyên tố gần bằng số ký tự trong bảng chữ cái đầu vào.
Ví dụ: nếu đầu vào chỉ bao gồm các chữ cái viết thường trong bảng chữ cái tiếng Anh thì $p = 31$ là một lựa chọn tốt.
Nếu đầu vào có thể chứa cả chữ hoa và chữ thường thì $p = 53$ là một lựa chọn khả thi.
Mã trong bài viết này sẽ sử dụng $p = 31$.
Rõ ràng $m$ phải là một con số lớn vì xác suất hai chuỗi ngẫu nhiên va chạm là khoảng $\approx \frac{1}{m}$.
Đôi khi $m = 2^{64}$ được chọn, do đó việc tràn số nguyên của số nguyên 64 bit hoạt động chính xác giống như phép toán modulo.
Tuy nhiên, tồn tại một phương thức tạo ra các chuỗi va chạm (hoạt động độc lập với việc lựa chọn $p$).
Vì vậy trong thực tế, $m = 2^{64}$ không được khuyến khích.
Một lựa chọn tốt cho $m$ là một số nguyên tố lớn.
Mã trong bài viết này sẽ chỉ sử dụng $m = 10^9+9$.
Đây là một con số lớn nhưng vẫn đủ nhỏ để chúng ta có thể thực hiện phép nhân hai giá trị bằng số nguyên 64 bit.
Dưới đây là ví dụ về tính toán hàm băm của chuỗi $s$, chuỗi chỉ chứa các chữ cái viết thường.
Chúng tôi chuyển đổi từng ký tự của $s$ thành số nguyên.
Ở đây chúng tôi sử dụng chuyển đổi $a \rightarrow 1$, $b \rightarrow 2$, $\dots$, $z \rightarrow 26$.
Chuyển đổi $a \rightarrow 0$ không phải là một ý tưởng hay, vì khi đó giá trị băm của các chuỗi $a$, $aa$, $aaa$, $\dots$ đều có giá trị là $0$.
```{.cpp file=hashing_function}
long long compute_hash(string const& s) {
    const int p = 31;
    const int m = 1e9 + 9;
    long long hash_value = 0;
    long long p_pow = 1;
    for (char c : s) {
        hash_value = (hash_value + (c - 'a' + 1) * p_pow) % m;
        p_pow = (p_pow * p) % m;
    }
    return hash_value;
}
```

Việc tính toán trước sức mạnh của $p$ có thể giúp tăng hiệu suất.
## Tác vụ mẫu
### Tìm kiếm các chuỗi trùng lặp trong một chuỗi các chuỗi
Vấn đề: Đưa ra danh sách các chuỗi $n$ $s_i$, mỗi chuỗi không dài hơn $m$ ký tự, hãy tìm tất cả các chuỗi trùng lặp và chia chúng thành các nhóm.
Từ thuật toán rõ ràng liên quan đến việc sắp xếp các chuỗi, chúng ta sẽ nhận được độ phức tạp về thời gian là $O(n m \log n)$ trong đó việc sắp xếp yêu cầu so sánh $O(n \log n)$ và mỗi so sánh mất thời gian $O(m)$.
Tuy nhiên, bằng cách sử dụng hàm băm, chúng tôi giảm thời gian so sánh xuống $O(1)$, cung cấp cho chúng tôi thuật toán chạy trong thời gian $O(n m + n \log n)$.
Chúng tôi tính toán hàm băm cho mỗi chuỗi, sắp xếp các hàm băm cùng với các chỉ mục và sau đó nhóm các chỉ mục theo các hàm băm giống hệt nhau.
```{.cpp file=hashing_group_identical_strings}
vector<vector<int>> group_identical_strings(vector<string> const& s) {
    int n = s.size();
    vector<pair<long long, int>> hashes(n);
    for (int i = 0; i < n; i++)
        hashes[i] = {compute_hash(s[i]), i};

    sort(hashes.begin(), hashes.end());

    vector<vector<int>> groups;
    for (int i = 0; i < n; i++) {
        if (i == 0 || hashes[i].first != hashes[i-1].first)
            groups.emplace_back();
        groups.back().push_back(hashes[i].second);
    }
    return groups;
}
```

### Tính toán băm nhanh các chuỗi con của chuỗi đã cho
Bài toán: Cho một chuỗi $s$ và các chỉ số $i$ và $j$, hãy tìm hàm băm của chuỗi con $s [i \dots j]$.
Theo định nghĩa, chúng ta có:
$$\text{hash}(s[i \dots j]) = \sum_{k = i}^j s[k] \cdot p^{k-i} \mod m$$

Nhân với $p^i$ sẽ có:
$$\begin{align}
\text{hash}(s[i \dots j]) \cdot p^i &= \sum_{k = i}^j s[k] \cdot p^k \mod m \\
&= \text{hash}(s[0 \dots j]) - \text{hash}(s[0 \dots i-1]) \mod m
\end{align}$$

Vì vậy, bằng cách biết giá trị băm của từng tiền tố của chuỗi $s$, chúng ta có thể tính toán hàm băm của bất kỳ chuỗi con nào trực tiếp bằng công thức này.
Vấn đề duy nhất mà chúng ta gặp phải khi tính toán nó là chúng ta phải có khả năng chia $\text{hash}(s[0 \dots j]) - \text{hash}(s[0 \dots i-1])$ cho $p^i$.
Vì vậy, chúng ta cần tìm [nghịch đảo nhân mô-đun](../algebra/module-inverse.md) của $p^i$ và sau đó thực hiện phép nhân với nghịch đảo này.
Chúng tôi có thể tính toán trước nghịch đảo của mọi $p^i$, điều này cho phép tính toán hàm băm của bất kỳ chuỗi con nào của $s$ trong thời gian $O(1)$.
Tuy nhiên, vẫn tồn tại một cách dễ dàng hơn.
Trong hầu hết các trường hợp, thay vì tính toán chính xác giá trị băm của chuỗi con, việc tính giá trị băm nhân với lũy thừa nào đó của $p$ là đủ.
Giả sử chúng ta có hai giá trị băm của hai chuỗi con, một chuỗi con nhân với $p^i$ và chuỗi kia nhân với $p^j$.
Nếu $i < j$ thì chúng tôi nhân hàm băm đầu tiên với $p^{j-i}$, nếu không, chúng tôi nhân hàm băm thứ hai với $p^{i-j}$.
Bằng cách này, chúng tôi nhận được cả hai giá trị băm được nhân với cùng một lũy thừa của $p$ (là mức tối đa của $i$ và $j$) và giờ đây, những giá trị băm này có thể được so sánh dễ dàng mà không cần bất kỳ phép chia nào.
## Ứng dụng băm
Dưới đây là một số ứng dụng điển hình của Hashing:
* [Thuật toán Rabin-Karp](rabin-karp.md) để khớp mẫu trong chuỗi trong thời gian $O(n)$
* Tính số lượng chuỗi con khác nhau của một chuỗi trong $O(n^2)$ (xem bên dưới)
* Tính số chuỗi con palindromic trong một chuỗi.
### Xác định số lượng chuỗi con khác nhau trong một chuỗi
Bài toán: Cho một chuỗi $s$ có độ dài $n$, chỉ gồm các chữ cái tiếng Anh viết thường, hãy tìm số chuỗi con khác nhau trong chuỗi này.
Để giải quyết vấn đề này, chúng tôi lặp lại tất cả độ dài chuỗi con $l = 1 \dots n$.
Đối với mỗi độ dài chuỗi con $l$, chúng tôi xây dựng một mảng băm của tất cả các chuỗi con có độ dài $l$ nhân với cùng lũy ​​thừa của $p$.
Số phần tử khác nhau trong mảng bằng số chuỗi con riêng biệt có độ dài $l$ trong chuỗi.
Con số này được thêm vào câu trả lời cuối cùng.
Để thuận tiện, chúng tôi sẽ sử dụng $h[i]$ làm hàm băm của tiền tố với các ký tự $i$ và xác định $h[0] = 0$.
```{.cpp file=hashing_count_unique_substrings}
int count_unique_substrings(string const& s) {
    int n = s.size();
    
    const int p = 31;
    const int m = 1e9 + 9;
    vector<long long> p_pow(n);
    p_pow[0] = 1;
    for (int i = 1; i < n; i++)
        p_pow[i] = (p_pow[i-1] * p) % m;

    vector<long long> h(n + 1, 0);
    for (int i = 0; i < n; i++)
        h[i+1] = (h[i] + (s[i] - 'a' + 1) * p_pow[i]) % m;

    int cnt = 0;
    for (int l = 1; l <= n; l++) {
        unordered_set<long long> hs;
        for (int i = 0; i <= n - l; i++) {
            long long cur_h = (h[i + l] + m - h[i]) % m;
            cur_h = (cur_h * p_pow[n-i-1]) % m;
            hs.insert(cur_h);
        }
        cnt += hs.size();
    }
    return cnt;
}
```

Lưu ý rằng $O(n^2)$ không phải là độ phức tạp về thời gian tốt nhất có thể cho vấn đề này.
Một giải pháp với $O(n \log n)$ được mô tả trong bài viết về [Mảng hậu tố](suffix-array.md) và thậm chí có thể tính toán nó trong $O(n)$ bằng cách sử dụng [Cây hậu tố](./suffix-tree-ukkonen.md) hoặc [Suffix Automaton](./suffix-automaton.md).
## Cải thiện khả năng không va chạm
Thông thường, hàm băm đa thức được đề cập ở trên là đủ tốt và sẽ không có xung đột nào xảy ra trong quá trình thử nghiệm.
Hãy nhớ rằng, xác suất xảy ra va chạm chỉ là $\approx \frac{1}{m}$.
Đối với $m = 10^9 + 9$, xác suất là $\approx 10^{-9}$ khá thấp.
Nhưng hãy lưu ý rằng chúng tôi chỉ thực hiện một so sánh.
Điều gì sẽ xảy ra nếu chúng ta so sánh một chuỗi $s$ với các chuỗi $10^6$ khác.
Xác suất để xảy ra ít nhất một va chạm lúc này là $\approx 10^{-3}$.
Và nếu chúng ta muốn so sánh các chuỗi khác nhau của $10^6$ với nhau (ví dụ: bằng cách đếm xem có bao nhiêu chuỗi duy nhất tồn tại), thì xác suất xảy ra ít nhất một xung đột đã là $\approx 1$.
Có khá nhiều đảm bảo rằng nhiệm vụ này sẽ kết thúc bằng một vụ va chạm và trả về kết quả sai.
Có một mẹo thực sự dễ dàng để có được xác suất tốt hơn.
Chúng ta chỉ có thể tính toán hai giá trị băm khác nhau cho mỗi chuỗi (bằng cách sử dụng hai $p$ khác nhau và/hoặc $m$ khác nhau) và thay vào đó so sánh các cặp này.
Nếu $m$ bằng khoảng $10^9$ cho mỗi trong số hai hàm băm thì điều này ít nhiều tương đương với việc có một hàm băm với $m \approx 10^{18}$.
Khi so sánh các chuỗi $10^6$ với nhau, xác suất xảy ra ít nhất một xung đột hiện giảm xuống còn $\approx 10^{-6}$.
## Bài tập thực hành
* [Chuỗi con tốt - Codeforces](https://codeforces.com/contest/271/problem/D)
* [Một cây kim trong đống cỏ khô - SPOJ](http://www.spoj.com/problems/NHAY/)
* [Băm chuỗi - Kattis](https://open.kattis.com/problems/hashing)
* [Cấu hình kép - Codeforces](http://codeforces.com/problemset/problem/154/C)
* [Mật khẩu - Codeforces](http://codeforces.com/problemset/problem/126/B)
* [SUB_PROB - SPOJ](http://www.spoj.com/problems/SUB_PROB/)
* [INSQ15_A](https://www.codechef.com/problems/INSQ15_A)
* [SPOJ - Làm sạch Ada và lò xo](http://www.spoj.com/problems/ADACLEAN/)
* [GYM - Trình soạn thảo văn bản](http://codeforces.com/gym/101466/problem/E)
* [12012 - Phát hiện người ngoài Trái đất](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=3163)
* [Codeforces - Trò chơi trên CD](http://codeforces.com/contest/727/problem/E)
* [UVA 11855 - Từ thông dụng](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2955)
* [Codeforces - Ông già Noel và Palindrome](http://codeforces.com/contest/752/problem/D)
* [Codeforces - Nén chuỗi](http://codeforces.com/contest/825/problem/F)
* [Codeforces - Đặc điểm Palindromic](http://codeforces.com/contest/835/problem/D)
* [SPOJ - Kiểm tra](http://www.spoj.com/problems/CF25E/)
* [Codeforces - Độ Palindrome](http://codeforces.com/contest/7/problem/D)
* [Codeforces - Xóa các lần lặp lại](http://codeforces.com/contest/19/problem/C)
* [HackerRank - Hộp quà tặng](https://www.hackerrank.com/contests/womens-codesprint-5/challenges/gift-boxes)

