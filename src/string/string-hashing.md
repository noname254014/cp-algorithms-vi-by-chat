---
tags:
  - Translated
e_maxx_link: string_hashes
---

# Băm xâu { #string-hashing }

Các thuật toán băm giúp giải được rất nhiều bài toán.

Ta muốn giải bài toán so sánh xâu một cách hiệu quả.
Cách vét cạn là so sánh từng chữ cái của hai xâu, có độ phức tạp thời gian $O(\min(n_1, n_2))$ nếu $n_1$ và $n_2$ là độ dài của hai xâu.
Ta muốn làm tốt hơn thế.
Ý tưởng của băm xâu như sau: ánh xạ mỗi xâu thành một số nguyên rồi so sánh các số đó thay cho các xâu.
Làm vậy ta giảm được thời gian so sánh xâu xuống $O(1)$.

Để chuyển đổi, ta cần một **hàm băm** (hash function).
Mục tiêu của nó là chuyển một xâu thành một số nguyên, gọi là **giá trị băm** (hash) của xâu.
Điều kiện sau phải được thỏa mãn: nếu hai xâu $s$ và $t$ bằng nhau ($s = t$) thì giá trị băm của chúng cũng phải bằng nhau ($\text{hash}(s) = \text{hash}(t)$).
Nếu không, ta sẽ không so sánh xâu được.

Lưu ý, chiều ngược lại không nhất thiết phải đúng.
Nếu giá trị băm bằng nhau ($\text{hash}(s) = \text{hash}(t)$) thì hai xâu chưa chắc đã bằng nhau.
Ví dụ, một hàm băm hợp lệ có thể đơn giản là $\text{hash}(s) = 0$ với mọi $s$.
Tất nhiên đây chỉ là một ví dụ ngớ ngẩn, vì hàm này hoàn toàn vô dụng, nhưng nó vẫn là một hàm băm hợp lệ.
Lý do chiều ngược lại không bắt buộc phải đúng là vì số lượng xâu lớn theo cấp số mũ.
Nếu ta chỉ muốn hàm băm này phân biệt được mọi xâu gồm chữ cái thường có độ dài nhỏ hơn 15, thì giá trị băm đã không còn chứa vừa trong số nguyên 64 bit (ví dụ unsigned long long), vì có quá nhiều xâu như vậy.
Và tất nhiên, ta không muốn so sánh các số nguyên dài tùy ý, vì việc đó cũng có độ phức tạp $O(n)$.

Vì vậy ta thường muốn hàm băm ánh xạ xâu vào các số thuộc một khoảng cố định $[0, m)$, khi đó so sánh xâu chỉ là so sánh hai số nguyên có độ dài cố định.
Và đương nhiên, ta muốn khả năng $\text{hash}(s) \neq \text{hash}(t)$ là rất cao khi $s \neq t$.

Đó là điểm quan trọng mà bạn phải ghi nhớ.
Dùng băm sẽ không đúng tất định 100%, vì hai xâu hoàn toàn khác nhau vẫn có thể có cùng giá trị băm (các giá trị băm va chạm).
Tuy nhiên, trong đại đa số bài toán, có thể yên tâm bỏ qua điều này vì xác suất giá trị băm của hai xâu khác nhau va chạm vẫn rất nhỏ.
Và trong bài này ta sẽ bàn một số kỹ thuật để giữ xác suất va chạm ở mức rất thấp.

## Tính giá trị băm của một xâu { #calculation-of-the-hash-of-a-string }

Cách định nghĩa tốt và được dùng rộng rãi cho giá trị băm của một xâu $s$ độ dài $n$ là

$$\begin{align}
\text{hash}(s) &= s[0] + s[1] \cdot p + s[2] \cdot p^2 + ... + s[n-1] \cdot p^{n-1} \mod m \\
&= \sum_{i=0}^{n-1} s[i] \cdot p^i \mod m,
\end{align}$$

trong đó $p$ và $m$ là các số dương được chọn trước.
Nó được gọi là **hàm băm cuộn đa thức** (polynomial rolling hash function).

Hợp lý khi chọn $p$ là một số nguyên tố xấp xỉ bằng số ký tự của bảng chữ cái đầu vào.
Ví dụ, nếu đầu vào chỉ gồm chữ cái thường tiếng Anh thì $p = 31$ là một lựa chọn tốt.
Nếu đầu vào có thể gồm cả chữ hoa lẫn chữ thường thì có thể chọn $p = 53$.
Mã trong bài này dùng $p = 31$.

Hiển nhiên $m$ nên là một số lớn, vì xác suất hai xâu ngẫu nhiên va chạm vào khoảng $\approx \frac{1}{m}$.
Đôi khi người ta chọn $m = 2^{64}$, vì khi đó tràn số của số nguyên 64 bit hoạt động đúng như phép modulo.
Tuy nhiên, có một phương pháp sinh ra các xâu va chạm (có tác dụng bất kể chọn $p$ nào).
Vì vậy trong thực tế không nên chọn $m = 2^{64}$.
Lựa chọn tốt cho $m$ là một số nguyên tố lớn nào đó.
Mã trong bài này dùng $m = 10^9+9$.
Đây là một số lớn, nhưng vẫn đủ nhỏ để ta nhân hai giá trị bằng số nguyên 64 bit.

Dưới đây là ví dụ tính giá trị băm của một xâu $s$ chỉ gồm chữ cái thường.
Ta chuyển mỗi ký tự của $s$ thành một số nguyên.
Ở đây ta dùng phép chuyển $a \rightarrow 1$, $b \rightarrow 2$, $\dots$, $z \rightarrow 26$.
Chuyển $a \rightarrow 0$ không phải ý hay, vì khi đó giá trị băm của các xâu $a$, $aa$, $aaa$, $\dots$ đều bằng $0$.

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

Tính trước các lũy thừa của $p$ có thể giúp tăng hiệu năng.

## Các bài toán ví dụ { #example-tasks }

### Tìm các xâu trùng nhau trong một mảng xâu { #search-for-duplicate-strings-in-an-array-of-strings }

Bài toán: Cho danh sách $n$ xâu $s_i$, mỗi xâu dài không quá $m$ ký tự, hãy tìm mọi xâu trùng nhau và chia chúng thành các nhóm.

Với thuật toán hiển nhiên là sắp xếp các xâu, ta được độ phức tạp thời gian $O(n m \log n)$, trong đó sắp xếp cần $O(n \log n)$ phép so sánh và mỗi phép so sánh tốn $O(m)$ thời gian.
Tuy nhiên, nhờ băm, ta giảm thời gian so sánh xuống $O(1)$, được thuật toán chạy trong $O(n m + n \log n)$ thời gian.

Ta tính giá trị băm của từng xâu, sắp xếp các giá trị băm cùng với chỉ số, rồi gom các chỉ số có giá trị băm giống nhau vào một nhóm.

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

### Tính nhanh giá trị băm của các xâu con của một xâu cho trước { #fast-hash-calculation-of-substrings-of-given-string }

Bài toán: Cho xâu $s$ và hai chỉ số $i$, $j$, hãy tìm giá trị băm của xâu con $s [i \dots j]$.

Theo định nghĩa, ta có:

$$\text{hash}(s[i \dots j]) = \sum_{k = i}^j s[k] \cdot p^{k-i} \mod m$$

Nhân với $p^i$ ta được:

$$\begin{align}
\text{hash}(s[i \dots j]) \cdot p^i &= \sum_{k = i}^j s[k] \cdot p^k \mod m \\
&= \text{hash}(s[0 \dots j]) - \text{hash}(s[0 \dots i-1]) \mod m
\end{align}$$

Vậy khi biết giá trị băm của mọi tiền tố của xâu $s$, ta có thể tính trực tiếp giá trị băm của bất kỳ xâu con nào bằng công thức này.
Vấn đề duy nhất khi tính là ta phải chia được $\text{hash}(s[0 \dots j]) - \text{hash}(s[0 \dots i-1])$ cho $p^i$.
Do đó ta cần tìm [nghịch đảo modulo](../algebra/module-inverse.md) của $p^i$ rồi nhân với nghịch đảo này.
Ta có thể tính trước nghịch đảo của mọi $p^i$, nhờ đó tính được giá trị băm của bất kỳ xâu con nào của $s$ trong $O(1)$.

Tuy nhiên, có một cách dễ hơn.
Trong hầu hết trường hợp, không cần tính chính xác giá trị băm của xâu con, chỉ cần tính giá trị băm đã nhân với một lũy thừa nào đó của $p$ là đủ.
Giả sử ta có hai giá trị băm của hai xâu con, một cái đã nhân với $p^i$ và cái kia đã nhân với $p^j$.
Nếu $i < j$ thì ta nhân giá trị băm thứ nhất với $p^{j-i}$, ngược lại thì ta nhân giá trị băm thứ hai với $p^{i-j}$.
Làm vậy, cả hai giá trị băm đều được nhân với cùng một lũy thừa của $p$ (số mũ là số lớn hơn trong $i$ và $j$), và giờ có thể so sánh chúng dễ dàng mà không cần phép chia nào.

## Ứng dụng của băm { #applications-of-hashing }

Dưới đây là một số ứng dụng điển hình của băm:

* [Thuật toán Rabin-Karp](rabin-karp.md) để so khớp mẫu trong một xâu trong thời gian $O(n)$
* Đếm số xâu con khác nhau của một xâu trong $O(n^2)$ (xem bên dưới)
* Đếm số xâu con đối xứng (palindrome) trong một xâu.

### Xác định số xâu con khác nhau trong một xâu { #determine-the-number-of-different-substrings-in-a-string }

Bài toán: Cho xâu $s$ độ dài $n$, chỉ gồm chữ cái thường tiếng Anh, hãy tìm số xâu con khác nhau của xâu này.

Để giải bài này, ta duyệt mọi độ dài xâu con $l = 1 \dots n$.
Với mỗi độ dài xâu con $l$, ta dựng một mảng giá trị băm của mọi xâu con độ dài $l$, đã nhân với cùng một lũy thừa của $p$.
Số phần tử khác nhau trong mảng bằng số xâu con phân biệt độ dài $l$ của xâu.
Số này được cộng vào đáp án cuối cùng.

Để tiện, ta dùng $h[i]$ làm giá trị băm của tiền tố gồm $i$ ký tự, và định nghĩa $h[0] = 0$.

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

Lưu ý rằng $O(n^2)$ không phải độ phức tạp thời gian tốt nhất cho bài toán này.
Lời giải $O(n \log n)$ được mô tả trong bài về [mảng hậu tố](suffix-array.md), thậm chí có thể tính trong $O(n)$ bằng [cây hậu tố](./suffix-tree-ukkonen.md) hoặc [automat hậu tố](./suffix-automaton.md).

## Tăng xác suất không bị va chạm { #improve-no-collision-probability }

Khá thường xuyên, hàm băm đa thức nói trên là đủ tốt, và sẽ không xảy ra va chạm nào khi chạy test.
Nhớ rằng xác suất xảy ra va chạm chỉ là $\approx \frac{1}{m}$.
Với $m = 10^9 + 9$, xác suất là $\approx 10^{-9}$, khá thấp.
Nhưng lưu ý rằng đó là khi ta chỉ so sánh một lần.
Nếu ta so sánh một xâu $s$ với $10^6$ xâu khác thì sao?
Xác suất xảy ra ít nhất một va chạm bây giờ là $\approx 10^{-3}$.
Còn nếu muốn so sánh $10^6$ xâu khác nhau với nhau (ví dụ để đếm xem có bao nhiêu xâu khác nhau), thì xác suất xảy ra ít nhất một va chạm đã là $\approx 1$.
Gần như chắc chắn bài này sẽ kết thúc với một va chạm và trả về kết quả sai.

Có một mẹo rất đơn giản để có xác suất tốt hơn.
Ta chỉ cần tính hai giá trị băm khác nhau cho mỗi xâu (dùng hai $p$ khác nhau, và/hoặc hai $m$ khác nhau), rồi so sánh các cặp này.
Nếu $m$ khoảng $10^9$ cho mỗi hàm trong hai hàm băm thì việc này gần tương đương với dùng một hàm băm có $m \approx 10^{18}$.
Khi so sánh $10^6$ xâu với nhau, xác suất xảy ra ít nhất một va chạm giờ giảm xuống còn $\approx 10^{-6}$.

## Bài tập luyện tập { #practice-problems }
* [Good Substrings - Codeforces](https://codeforces.com/contest/271/problem/D)
* [A Needle in the Haystack - SPOJ](http://www.spoj.com/problems/NHAY/)
* [String Hashing - Kattis](https://open.kattis.com/problems/hashing)
* [Double Profiles - Codeforces](http://codeforces.com/problemset/problem/154/C)
* [Password - Codeforces](http://codeforces.com/problemset/problem/126/B)
* [SUB_PROB - SPOJ](http://www.spoj.com/problems/SUB_PROB/)
* [INSQ15_A](https://www.codechef.com/problems/INSQ15_A)
* [SPOJ - Ada and Spring Cleaning](http://www.spoj.com/problems/ADACLEAN/)
* [GYM - Text Editor](http://codeforces.com/gym/101466/problem/E)
* [12012 - Detection of Extraterrestrial](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=3163)
* [Codeforces - Games on a CD](http://codeforces.com/contest/727/problem/E)
* [UVA 11855 - Buzzwords](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2955)
* [Codeforces - Santa Claus and a Palindrome](http://codeforces.com/contest/752/problem/D)
* [Codeforces - String Compression](http://codeforces.com/contest/825/problem/F)
* [Codeforces - Palindromic Characteristics](http://codeforces.com/contest/835/problem/D)
* [SPOJ - Test](http://www.spoj.com/problems/CF25E/)
* [Codeforces - Palindrome Degree](http://codeforces.com/contest/7/problem/D)
* [Codeforces - Deletion of Repeats](http://codeforces.com/contest/19/problem/C)
* [HackerRank - Gift Boxes](https://www.hackerrank.com/contests/womens-codesprint-5/challenges/gift-boxes)


