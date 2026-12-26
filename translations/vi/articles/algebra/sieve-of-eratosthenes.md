---
tags:
  - Translated
e_maxx_link: eratosthenes_sieve
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/sieve-of-eratosthenes.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Sàng Eratosthenes

Sàng Eratosthenes là thuật toán tìm mọi số nguyên tố trong đoạn $[1;n]$ với $O(n \log \log n)$ phép toán.

Thuật toán rất đơn giản:
ban đầu, ta ghi ra mọi số từ $2$ đến $n$.
Ta đánh dấu mọi bội thực sự của $2$ (vì $2$ là số nguyên tố nhỏ nhất) là hợp số.
Bội thực sự của một số $x$ là số lớn hơn $x$ và chia hết cho $x$.
Sau đó, ta tìm số tiếp theo chưa bị đánh dấu là hợp số; trong trường hợp này là $3$.
Điều đó có nghĩa $3$ là số nguyên tố, nên ta đánh dấu mọi bội thực sự của $3$ là hợp số.
Số chưa bị đánh dấu tiếp theo là $5$, số nguyên tố kế tiếp; ta đánh dấu mọi bội thực sự của nó.
Ta tiếp tục quy trình này cho đến khi xử lý hết các số trong dãy.

Hình dưới đây minh họa thuật toán khi tìm các số nguyên tố trong đoạn $[1; 16]$.
Có thể thấy một số thường bị đánh dấu là hợp số nhiều lần.

<div style="text-align: center;">
  <img src="sieve_eratosthenes.png" alt="Sàng Eratosthenes">
</div>

Ý tưởng của thuật toán là:
một số là số nguyên tố nếu không có số nguyên tố nhỏ hơn nào chia hết nó.
Vì ta duyệt các số nguyên tố theo thứ tự, mọi số chia hết cho ít nhất một số nguyên tố trước đó đã được đánh dấu.
Do đó, nếu gặp một số chưa được đánh dấu thì số đó không chia hết cho bất kỳ số nguyên tố nhỏ hơn nào, nên nó phải là số nguyên tố.

## Cài đặt

```cpp
int n;
vector<bool> is_prime(n+1, true);
is_prime[0] = is_prime[1] = false;
for (int i = 2; i <= n; i++) {
    if (is_prime[i] && (long long)i * i <= n) {
        for (int j = i * i; j <= n; j += i)
            is_prime[j] = false;
    }
}
```

Đầu tiên, mã đánh dấu mọi số, trừ $0$ và $1$, là số nguyên tố tiềm năng; sau đó bắt đầu quá trình sàng các hợp số.
Mã duyệt mọi số từ $2$ đến $n$.
Nếu số hiện tại $i$ là số nguyên tố, ta đánh dấu mọi bội của $i$ là hợp số, bắt đầu từ $i^2$.
Đây đã là một cải tiến so với cách cài đặt ngây thơ, vì mọi số nhỏ hơn là bội của $i$ đều có một thừa số nguyên tố nhỏ hơn $i$ và đã được sàng trước đó.
Do $i^2$ có thể dễ dàng gây tràn kiểu `int`, ta kiểm tra điều kiện bổ sung bằng kiểu `long long` trước khi chạy vòng lặp lồng thứ hai.

Với cách cài đặt này, thuật toán dùng bộ nhớ $O(n)$ (hiển nhiên) và thực hiện $O(n \log \log n)$ phép toán (xem phần tiếp theo).

## Phân tích tiệm cận

Dễ chứng minh thời gian chạy là $O(n \log n)$ mà không cần biết phân bố các số nguyên tố: bỏ qua điều kiện `is_prime`, vòng lặp trong chạy nhiều nhất $n/i$ lần với $i = 2, 3, 4, \dots$.
Vì vậy, tổng số phép toán trong vòng lặp trong có dạng tổng điều hòa $n(1/2 + 1/3 + 1/4 + \cdots)$, bị chặn bởi $O(n \log n)$.

Ta sẽ chứng minh thời gian chạy của thuật toán là $O(n \log \log n)$.
Với mỗi số nguyên tố $p \le n$, vòng lặp trong thực hiện $\frac{n}{p}$ phép toán.
Do đó, ta cần đánh giá biểu thức:

$$\sum_{\substack{p \le n, \\\ p \text{ prime}}} \frac n p = n \cdot \sum_{\substack{p \le n, \\\ p \text{ prime}}} \frac 1 p.$$

Nhắc lại hai sự kiện đã biết:

- Số lượng số nguyên tố không vượt quá $n$ xấp xỉ $\frac n {\ln n}$.
- Số nguyên tố thứ $k$ xấp xỉ $k \ln k$ (điều này suy ra từ nhận xét trước).

Do đó, ta có thể viết tổng như sau:

$$\sum_{\substack{p \le n, \\\ p \text{ prime}}} \frac 1 p \approx \frac 1 2 + \sum_{k = 2}^{\frac n {\ln n}} \frac 1 {k \ln k}.$$

Ta tách số nguyên tố đầu tiên là $2$ ra khỏi tổng, vì khi $k = 1$, giá trị xấp xỉ $k \ln k$ bằng $0$ và dẫn đến phép chia cho $0$.

Tiếp theo, ta ước lượng tổng này bằng tích phân của cùng hàm theo $k$ từ $2$ đến $\frac n {\ln n}$.
Phép xấp xỉ này hợp lý vì tổng có liên hệ với tích phân như một phép xấp xỉ bằng phương pháp hình chữ nhật:

$$\sum_{k = 2}^{\frac n {\ln n}} \frac 1 {k \ln k} \approx \int_2^{\frac n {\ln n}} \frac 1 {k \ln k} dk.$$

Nguyên hàm của hàm dưới dấu tích phân là $\ln \ln k$.
Dùng phép đổi biến và bỏ các số hạng bậc thấp hơn, ta được:

$$\int_2^{\frac n {\ln n}} \frac 1 {k \ln k} dk = \ln \ln \frac n {\ln n} - \ln \ln 2 = \ln(\ln n - \ln \ln n) - \ln \ln 2 \approx \ln \ln n.$$

Quay lại tổng ban đầu, ta thu được giá trị xấp xỉ:

$$\sum_{\substack{p \le n, \\\ p\ is\ prime}} \frac n p \approx n \ln \ln n + o(n).$$

Có thể tìm một chứng minh chặt chẽ hơn (cho kết quả chính xác hơn trong sai số một hệ số hằng) trong sách *An Introduction to the Theory of Numbers* của Hardy và Wright (trang 349).

## Các tối ưu khác nhau của sàng Eratosthenes

Nhược điểm lớn nhất của thuật toán là nó duyệt qua bộ nhớ nhiều lần nhưng mỗi lần chỉ thao tác với một phần tử.
Điều này không thân thiện với bộ nhớ đệm.
Vì vậy, hằng số ẩn trong $O(n \log \log n)$ tương đối lớn.

Ngoài ra, bộ nhớ sử dụng cũng trở thành nút thắt khi $n$ lớn.

Các phương pháp dưới đây giúp giảm đáng kể số phép toán cũng như lượng bộ nhớ cần dùng.

### Sàng đến căn bậc hai

Hiển nhiên, để tìm tất cả số nguyên tố đến $n$, chỉ cần sàng bằng các số nguyên tố không vượt quá căn bậc hai của $n$.

```cpp
int n;
vector<bool> is_prime(n+1, true);
is_prime[0] = is_prime[1] = false;
for (int i = 2; i * i <= n; i++) {
    if (is_prime[i]) {
        for (int j = i * i; j <= n; j += i)
            is_prime[j] = false;
    }
}
```

Tối ưu này không làm thay đổi độ phức tạp (thật vậy, lặp lại chứng minh ở trên sẽ cho đánh giá $n \ln \ln \sqrt n + o(n)$, tiệm cận tương đương theo các tính chất của logarit), dù số phép toán giảm đáng kể.

### Chỉ sàng các số lẻ

Vì mọi số chẵn (ngoại trừ $2$) đều là hợp số, ta có thể ngừng xét các số chẵn và chỉ xử lý các số lẻ.

Thứ nhất, cách này giảm một nửa bộ nhớ cần dùng.
Thứ hai, số phép toán giảm xấp xỉ một nửa.

### Mức dùng bộ nhớ và tốc độ thao tác

Lưu ý rằng hai cách cài đặt sàng Eratosthenes trên dùng $n$ bit bộ nhớ nhờ cấu trúc dữ liệu `vector<bool>`.
`vector<bool>` không phải container thông thường lưu một dãy `bool` (vì trên hầu hết kiến trúc máy tính, `bool` chiếm một byte).
Đây là một chuyên biệt hóa của `vector<T>` để tối ưu bộ nhớ, chỉ dùng $\frac{N}{8}$ byte.

Kiến trúc bộ xử lý hiện đại thao tác với byte hiệu quả hơn nhiều so với bit, vì thường không thể truy cập trực tiếp từng bit.
Do đó, `vector<bool>` lưu các bit trong một vùng nhớ liên tục lớn, truy cập bộ nhớ theo các khối vài byte, rồi trích xuất hoặc đặt bit bằng các phép toán bit như tạo mặt nạ và dịch bit.

Vì vậy, đọc hoặc ghi bit bằng `vector<bool>` có một mức chi phí phụ; trong nhiều trường hợp, dùng `vector<char>` (mỗi phần tử dùng 1 byte, tức gấp 8 lần bộ nhớ) lại nhanh hơn.

Tuy nhiên, với các cài đặt sàng Eratosthenes đơn giản, dùng `vector<bool>` nhanh hơn.
Tốc độ bị giới hạn bởi khả năng nạp dữ liệu vào bộ nhớ đệm, nên dùng ít bộ nhớ hơn mang lại lợi thế lớn.
Một phép đo hiệu năng ([liên kết](https://gist.github.com/jakobkogler/e6359ea9ced24fe304f1a8af3c9bee0e)) cho thấy `vector<bool>` nhanh hơn `vector<char>` từ 1,4 đến 1,7 lần.

Các nhận xét tương tự cũng áp dụng cho `bitset`.
Đây cũng là cách lưu bit hiệu quả, tương tự `vector<bool>`, nên chỉ dùng $\frac{N}{8}$ byte nhưng truy cập phần tử chậm hơn đôi chút.
Trong phép đo hiệu năng nói trên, `bitset` hơi chậm hơn `vector<bool>`.
Một nhược điểm khác của `bitset` là cần biết kích thước tại thời điểm biên dịch.

### Sàng phân đoạn { #segmented-sieve }

Từ tối ưu “sàng đến căn bậc hai”, có thể thấy không cần lưu toàn bộ mảng `is_prime[1...n]` trong bộ nhớ cùng lúc.
Để sàng, chỉ cần lưu các số nguyên tố đến căn bậc hai của $n$ (tức `prime[1... sqrt(n)]`), chia toàn bộ đoạn thành các khối rồi sàng riêng từng khối.

Gọi $s$ là hằng số xác định kích thước khối.
Khi đó có tổng cộng $\lceil {\frac n s} \rceil$ khối, và khối $k$ ($k = 0 ... \lfloor {\frac n s} \rfloor$) chứa các số trong đoạn $[ks; ks + s - 1]$.
Ta có thể lần lượt xử lý từng khối: với mỗi khối $k$, duyệt mọi số nguyên tố từ $1$ đến $\sqrt n$ và dùng chúng để sàng.
Cần điều chỉnh đôi chút khi xử lý các số đầu tiên: các số nguyên tố trong đoạn $[1; \sqrt n]$ không được tự đánh dấu là hợp số; đồng thời, phải đánh dấu $0$ và $1$ là không nguyên tố.
Khi xử lý khối cuối, cần lưu ý số cuối cùng cần xét $n$ có thể không nằm ở cuối khối.

Như đã bàn ở trên, cách cài đặt sàng Eratosthenes thông thường bị giới hạn bởi tốc độ nạp dữ liệu vào bộ nhớ đệm CPU.
Chia đoạn các số có khả năng là nguyên tố $[1; n]$ thành các khối nhỏ giúp ta không cần giữ nhiều khối trong bộ nhớ cùng lúc, đồng thời các thao tác thân thiện với bộ nhớ đệm hơn.
Khi không còn bị giới hạn bởi tốc độ bộ nhớ đệm, ta có thể thay `vector<bool>` bằng `vector<char>` để tăng hiệu năng, vì bộ xử lý có thể thao tác trực tiếp với byte mà không cần dùng phép toán bit để trích xuất từng bit.
Phép đo hiệu năng ([liên kết](https://gist.github.com/jakobkogler/e6359ea9ced24fe304f1a8af3c9bee0e)) cho thấy trong trường hợp này, `vector<char>` nhanh hơn `vector<bool>` khoảng 3 lần.
Lưu ý rằng các con số có thể khác nhau tùy kiến trúc, trình biên dịch và mức tối ưu hóa.

Dưới đây là cách đếm số lượng số nguyên tố không vượt quá $n$ bằng sàng theo khối:

```cpp
int count_primes(int n) {
    const int S = 10000;

    vector<int> primes;
    int nsqrt = sqrt(n);
    vector<char> is_prime(nsqrt + 2, true);
    for (int i = 2; i <= nsqrt; i++) {
        if (is_prime[i]) {
            primes.push_back(i);
            for (int j = i * i; j <= nsqrt; j += i)
                is_prime[j] = false;
        }
    }

    int result = 0;
    vector<char> block(S);
    for (int k = 0; k * S <= n; k++) {
        fill(block.begin(), block.end(), true);
        int start = k * S;
        for (int p : primes) {
            int start_idx = (start + p - 1) / p;
            int j = max(start_idx, p) * p - start;
            for (; j < S; j += p)
                block[j] = false;
        }
        if (k == 0)
            block[0] = block[1] = false;
        for (int i = 0; i < S && start + i <= n; i++) {
            if (block[i])
                result++;
        }
    }
    return result;
}
```

Thời gian chạy của sàng theo khối tương đương sàng Eratosthenes thông thường (trừ khi kích thước khối quá nhỏ), nhưng bộ nhớ cần dùng giảm còn $O(\sqrt{n} + S)$ và khả năng tận dụng bộ nhớ đệm tốt hơn.
Mặt khác, mỗi cặp khối và số nguyên tố trong $[1; \sqrt{n}]$ cần một phép chia, điều này bất lợi hơn nhiều nếu kích thước khối nhỏ.
Vì vậy, cần cân bằng khi chọn hằng số $S$.
Kết quả tốt nhất đạt được với kích thước khối trong khoảng $10^4$ đến $10^5$.

## Tìm số nguyên tố trong một đoạn

Đôi khi ta cần tìm mọi số nguyên tố trong một đoạn $[L,R]$ ngắn (ví dụ $R - L + 1 \approx 1e7$), trong khi $R$ có thể rất lớn (ví dụ $1e12$).

Có thể giải bài toán này bằng ý tưởng sàng phân đoạn.
Trước tiên, tạo sẵn mọi số nguyên tố đến $\sqrt R$, rồi dùng chúng để đánh dấu các hợp số trong đoạn $[L, R]$:

```cpp
vector<char> segmented_sieve(long long L, long long R) {
    // generate all primes up to sqrt(R)
    long long lim = sqrt(R);
    vector<char> mark(lim + 1, false);
    vector<long long> primes;
    for (long long i = 2; i <= lim; ++i) {
        if (!mark[i]) {
            primes.emplace_back(i);
            for (long long j = i * i; j <= lim; j += i)
                mark[j] = true;
        }
    }

    vector<char> isPrime(R - L + 1, true);
    for (long long i : primes)
        for (long long j = max(i, (L + i - 1) / i) * i; j <= R; j += i)
            isPrime[j - L] = false;
    for (long long x = L; x <= min(R, 1LL); x++)
        isPrime[x - L] = false;
    return isPrime;
}
```

Độ phức tạp thời gian của cách tiếp cận này là $O((R - L + 1) \log \log (R) + \sqrt R \log \log \sqrt R)$.

Ta cũng có thể không tạo sẵn tất cả số nguyên tố:

```cpp
vector<char> segmented_sieve_no_pre_gen(long long L, long long R) {
    vector<char> isPrime(R - L + 1, true);
    long long lim = sqrt(R);
    for (long long i = 2; i <= lim; ++i)
        for (long long j = max(i, (L + i - 1) / i) * i; j <= R; j += i)
            isPrime[j - L] = false;
    for (long long x = L; x <= min(R, 1LL); x++)
        isPrime[x - L] = false;
    return isPrime;
}
```

Hiển nhiên độ phức tạp của cách này cao hơn, là $O((R - L + 1) \log (R) + \sqrt R)$.
Tuy vậy, trong thực tế thuật toán vẫn chạy rất nhanh.

## Biến thể có độ phức tạp tuyến tính

Có thể sửa thuật toán để đạt độ phức tạp tuyến tính.
Cách tiếp cận này được mô tả trong bài [Sàng tuyến tính](prime-sieve-linear.md), nhưng thuật toán đó cũng có những nhược điểm riêng.

## Bài tập thực hành

* [Leetcode - Four Divisors](https://leetcode.com/problems/four-divisors/)
* [Leetcode - Count Primes](https://leetcode.com/problems/count-primes/)
* [Leetcode - Closest Prime Numbers in Range](https://leetcode.com/problems/closest-prime-numbers-in-range/)
* [SPOJ - Printing Some Primes](http://www.spoj.com/problems/TDPRIMES/)
* [SPOJ - A Conjecture of Paul Erdos](http://www.spoj.com/problems/HS08PAUL/)
* [SPOJ - Primal Fear](http://www.spoj.com/problems/VECTAR8/)
* [SPOJ - Primes Triangle (I)](http://www.spoj.com/problems/PTRI/)
* [Codeforces - Almost Prime](http://codeforces.com/contest/26/problem/A)
* [Codeforces - Sherlock And His Girlfriend](http://codeforces.com/contest/776/problem/B)
* [SPOJ - Namit in Trouble](http://www.spoj.com/problems/NGIRL/)
* [SPOJ - Bazinga!](http://www.spoj.com/problems/DCEPC505/)
* [Project Euler - Prime pair connection](https://www.hackerrank.com/contests/projecteuler/challenges/euler134)
* [SPOJ - N-Factorful](http://www.spoj.com/problems/NFACTOR/)
* [SPOJ - Binary Sequence of Prime Numbers](http://www.spoj.com/problems/BSPRIME/)
* [UVA 11353 - A Different Kind of Sorting](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2338)
* [SPOJ - Prime Generator](http://www.spoj.com/problems/PRIME1/)
* [SPOJ - Printing some primes (hard)](http://www.spoj.com/problems/PRIMES2/)
* [Codeforces - Nodbach Problem](https://codeforces.com/problemset/problem/17/A)
* [Codeforces - Colliders](https://codeforces.com/problemset/problem/154/B)
