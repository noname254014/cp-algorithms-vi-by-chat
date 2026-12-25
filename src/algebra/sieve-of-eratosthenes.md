---
tags:
  - Translated
e_maxx_link: eratosthenes_sieve
---

# Sàng Eratosthenes { #sieve-of-eratosthenes }

Sàng Eratosthenes (Sieve of Eratosthenes) là thuật toán dùng để tìm tất cả các số nguyên tố trong đoạn $[1;n]$ với số phép toán $O(n \log \log n)$.

Thuật toán rất đơn giản:
ban đầu, ta viết ra tất cả các số từ 2 đến $n$.
Ta đánh dấu mọi bội thực sự của 2 (vì 2 là số nguyên tố nhỏ nhất) là hợp số.
Bội thực sự (proper multiple) của một số $x$ là số lớn hơn $x$ và chia hết cho $x$.
Tiếp theo, ta tìm số kế tiếp chưa bị đánh dấu là hợp số; trong trường hợp này là 3.
Điều đó có nghĩa 3 là số nguyên tố, và ta đánh dấu mọi bội thực sự của 3 là hợp số.
Số chưa bị đánh dấu tiếp theo là 5, là số nguyên tố tiếp theo, và ta đánh dấu mọi bội thực sự của nó.
Ta tiếp tục quy trình này cho đến khi đã xử lý hết mọi số trong dãy.

Hình dưới đây minh họa trực quan thuật toán khi tính tất cả các số nguyên tố trong đoạn $[1; 16]$. Có thể thấy ta khá thường xuyên đánh dấu một số là hợp số nhiều lần.

<div style="text-align: center;">
  <img src="sieve_eratosthenes.png" alt="Sàng Eratosthenes">
</div>

Ý tưởng đằng sau thuật toán là:
Một số là số nguyên tố nếu không có số nguyên tố nào nhỏ hơn nó chia hết nó.
Vì ta duyệt các số nguyên tố theo thứ tự tăng dần, mọi số chia hết cho ít nhất một số nguyên tố nhỏ hơn đều đã bị đánh dấu là hợp số từ trước.
Do đó, nếu ta xét đến một ô mà nó chưa bị đánh dấu, thì nó không chia hết cho bất kỳ số nguyên tố nào nhỏ hơn, nên bắt buộc phải là số nguyên tố.

## Cài đặt { #implementation }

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

Đoạn mã này đầu tiên đánh dấu mọi số trừ 0 và 1 là các số có thể là số nguyên tố, rồi bắt đầu quá trình sàng bỏ hợp số.
Để làm vậy, nó duyệt qua mọi số từ $2$ đến $n$.
Nếu số hiện tại $i$ là số nguyên tố, nó đánh dấu mọi số là bội của $i$ thành hợp số, bắt đầu từ $i^2$.
Đây đã là một tối ưu so với cách cài đặt trực tiếp, và hợp lệ vì mọi số nhỏ hơn là bội của $i$ đều chắc chắn có một ước nguyên tố nhỏ hơn $i$, nên đều đã bị sàng bỏ trước đó.
Vì $i^2$ có thể dễ dàng tràn số với kiểu `int`, ta kiểm tra bổ sung bằng kiểu `long long` trước khi vào vòng lặp lồng thứ hai.

Với cách cài đặt này, thuật toán tiêu tốn $O(n)$ bộ nhớ (hiển nhiên) và thực hiện $O(n \log \log n)$ phép toán (xem mục tiếp theo).

## Phân tích tiệm cận { #asymptotic-analysis }

Ta dễ dàng chứng minh thời gian chạy $O(n \log n)$ mà không cần biết gì về sự phân bố của số nguyên tố - bỏ qua bước kiểm tra `is_prime`, vòng lặp trong chạy (tối đa) $n/i$ lần với $i = 2, 3, 4, \dots$, dẫn đến tổng số phép toán trong vòng lặp trong là một tổng điều hòa dạng $n(1/2 + 1/3 + 1/4 + \cdots)$, bị chặn trên bởi $O(n \log n)$.

Bây giờ hãy chứng minh thời gian chạy của thuật toán là $O(n \log \log n)$.
Thuật toán sẽ thực hiện $\frac{n}{p}$ phép toán ở vòng lặp trong cho mỗi số nguyên tố $p \le n$.
Do đó, ta cần đánh giá biểu thức sau:

$$\sum_{\substack{p \le n, \\\ p \text{ nguyên tố}}} \frac n p = n \cdot \sum_{\substack{p \le n, \\\ p \text{ nguyên tố}}} \frac 1 p.$$

Nhắc lại hai kết quả đã biết:

  - Số lượng số nguyên tố nhỏ hơn hoặc bằng $n$ xấp xỉ $\frac n {\ln n}$.
  - Số nguyên tố thứ $k$ xấp xỉ bằng $k \ln k$ (điều này suy ra từ kết quả trên).

Vì vậy, ta có thể viết tổng trên dưới dạng sau:

$$\sum_{\substack{p \le n, \\\ p \text{ nguyên tố}}} \frac 1 p \approx \frac 1 2 + \sum_{k = 2}^{\frac n {\ln n}} \frac 1 {k \ln k}.$$

Ở đây ta tách riêng số nguyên tố đầu tiên là 2 ra khỏi tổng, vì khi $k = 1$, giá trị xấp xỉ $k \ln k$ bằng $0$ và sẽ gây chia cho không.

Bây giờ, hãy ước lượng tổng này bằng tích phân của cùng hàm số theo $k$ từ $2$ đến $\frac n {\ln n}$ (ta có thể xấp xỉ như vậy vì trên thực tế, tổng này chính là xấp xỉ của tích phân theo phương pháp hình chữ nhật):

$$\sum_{k = 2}^{\frac n {\ln n}} \frac 1 {k \ln k} \approx \int_2^{\frac n {\ln n}} \frac 1 {k \ln k} dk.$$

Nguyên hàm của hàm dưới dấu tích phân là $\ln \ln k$. Thay cận và lược bỏ các số hạng bậc thấp hơn, ta thu được kết quả:

$$\int_2^{\frac n {\ln n}} \frac 1 {k \ln k} dk = \ln \ln \frac n {\ln n} - \ln \ln 2 = \ln(\ln n - \ln \ln n) - \ln \ln 2 \approx \ln \ln n.$$

Quay trở lại tổng ban đầu, ta được ước lượng gần đúng của nó:

$$\sum_{\substack{p \le n, \\\ p\ is\ prime}} \frac n p \approx n \ln \ln n + o(n).$$

Bạn có thể tìm thấy một chứng minh chặt chẽ hơn (cho đánh giá chính xác hơn đến sai khác hằng số nhân) trong cuốn sách của Hardy & Wright "An Introduction to the Theory of Numbers" (trang 349).

## Các tối ưu khác nhau của sàng Eratosthenes { #different-optimizations-of-the-sieve-of-eratosthenes }

Điểm yếu lớn nhất của thuật toán là nó "duyệt qua" bộ nhớ nhiều lần và chỉ thao tác trên từng phần tử đơn lẻ.
Điều này không thân thiện với bộ nhớ đệm (cache) cho lắm.
Cũng vì thế mà hằng số ẩn trong $O(n \log \log n)$ tương đối lớn.

Bên cạnh đó, bộ nhớ tiêu thụ cũng là nút thắt cổ chai khi $n$ lớn.

Các phương pháp trình bày dưới đây giúp ta giảm số lượng phép toán thực hiện cũng như rút gọn đáng kể bộ nhớ tiêu thụ.

### Sàng đến căn bậc hai { #sieving-till-root }

Hiển nhiên, để tìm mọi số nguyên tố đến $n$, ta chỉ cần sàng bằng các số nguyên tố không vượt quá căn bậc hai của $n$.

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

Tối ưu này không làm thay đổi độ phức tạp (thật vậy, lặp lại chứng minh ở trên ta thu được ước lượng $n \ln \ln \sqrt n + o(n)$, vốn có cùng bậc tiệm cận theo tính chất của logarit), mặc dù số phép toán sẽ giảm đi đáng kể.

### Chỉ sàng các số lẻ { #sieving-by-the-odd-numbers-only }

Vì mọi số chẵn (trừ $2$) đều là hợp số, ta có thể hoàn toàn ngừng kiểm tra các số chẵn. Thay vào đó, ta chỉ cần làm việc với các số lẻ.

Thứ nhất, điều này cho phép giảm một nửa bộ nhớ cần thiết. Thứ hai, nó giảm xấp xỉ một nửa số phép toán mà thuật toán thực hiện.

### Tiêu thụ bộ nhớ và tốc độ thao tác { #memory-consumption-and-speed-of-operations }

Cần lưu ý rằng hai cách cài đặt sàng Eratosthenes ở trên chỉ dùng $n$ bit bộ nhớ nhờ cấu trúc dữ liệu `vector<bool>`.
`vector<bool>` không phải là một container thông thường lưu dãy các phần tử `bool` (trên đa số kiến trúc máy tính, một `bool` chiếm 1 byte bộ nhớ).
Nó là một bản chuyên biệt hóa tối ưu bộ nhớ của `vector<T>`, chỉ tiêu thụ $\frac{N}{8}$ byte bộ nhớ.

Các kiến trúc vi xử lý hiện đại làm việc với byte hiệu quả hơn nhiều so với bit, vì chúng thường không thể truy cập trực tiếp từng bit.
Do đó bên dưới, `vector<bool>` lưu các bit trong một vùng nhớ liên tiếp lớn, truy cập bộ nhớ theo từng khối vài byte, rồi trích xuất/đặt bit bằng các phép toán bit như mặt nạ bit và dịch bit.

Vì thế, việc đọc hoặc ghi bit bằng `vector<bool>` có một chi phí phụ nhất định, và khá thường xuyên việc dùng `vector<char>` (mỗi phần tử chiếm 1 byte, tức bộ nhớ gấp 8 lần) lại nhanh hơn.

Tuy nhiên, với các cài đặt đơn giản của sàng Eratosthenes, dùng `vector<bool>` lại nhanh hơn.
Ta bị giới hạn bởi tốc độ nạp dữ liệu vào bộ nhớ đệm (cache), do đó dùng ít bộ nhớ hơn mang lại lợi thế lớn.
Một phép đo hiệu năng ([liên kết](https://gist.github.com/jakobkogler/e6359ea9ced24fe304f1a8af3c9bee0e)) cho thấy dùng `vector<bool>` nhanh hơn từ 1.4x đến 1.7x so với dùng `vector<char>`.

Nhận xét tương tự cũng áp dụng cho `bitset`.
Nó cũng là cách lưu trữ bit hiệu quả giống `vector<bool>`, chỉ tốn $\frac{N}{8}$ byte bộ nhớ, nhưng truy cập phần tử chậm hơn một chút.
Trong phép đo hiệu năng ở trên, `bitset` chậm hơn `vector<bool>` một chút.
Một nhược điểm khác của `bitset` là bạn phải biết kích thước tại thời điểm biên dịch.

### Sàng phân đoạn { #segmented-sieve }

Từ tối ưu "sàng đến căn bậc hai", ta suy ra không cần phải giữ toàn bộ mảng `is_prime[1...n]` trong bộ nhớ cùng lúc.
Để sàng, ta chỉ cần giữ các số nguyên tố đến căn bậc hai của $n$, tức là `prime[1... sqrt(n)]`, chia toàn bộ đoạn thành nhiều khối (block), rồi sàng từng khối riêng biệt.

Gọi $s$ là hằng số xác định kích thước mỗi khối; khi đó ta có tất cả $\lceil {\frac n s} \rceil$ khối, và khối thứ $k$ ($k = 0 ... \lfloor {\frac n s} \rfloor$) chứa các số trong đoạn $[ks; ks + s - 1]$.
Ta có thể xử lý lần lượt từng khối: với mỗi khối $k$, duyệt qua tất cả các số nguyên tố (từ $1$ đến $\sqrt n$) và tiến hành sàng bằng chúng.
Lưu ý rằng ta phải điều chỉnh chiến lược một chút khi xử lý các số đầu tiên: thứ nhất, mọi số nguyên tố trong đoạn $[1; \sqrt n]$ không được tự xóa chính mình; thứ hai, các số $0$ và $1$ phải được đánh dấu là không phải số nguyên tố.
Khi xử lý khối cuối cùng, đừng quên rằng số cuối cùng cần xét $n$ không nhất thiết nằm ở cuối khối.

<!-- vi:them -->
> **Ghi chú của người dịch:** Khi $k$ chạy từ $0$ đến $\lfloor n / s \rfloor$, tổng số khối là $\lfloor n / s \rfloor + 1$ (trong mã bên dưới, vòng lặp chạy với `k * S <= n`). Khi $n$ chia hết cho $s$ ($n \ge s$), giá trị này lớn hơn $\lceil n / s \rceil$ đúng 1 khối (chứa phần tử $n$).
<!-- /vi:them -->

Như đã bàn trước đó, cài đặt thông thường của sàng Eratosthenes bị giới hạn bởi tốc độ nạp dữ liệu vào bộ nhớ đệm CPU.
Bằng cách chia đoạn các số cần kiểm tra $[1; n]$ thành các khối nhỏ hơn, ta không bao giờ phải giữ nhiều khối trong bộ nhớ cùng lúc, và mọi thao tác trở nên thân thiện hơn nhiều với bộ nhớ đệm.
Vì lúc này ta không còn bị giới hạn bởi tốc độ cache nữa, ta có thể thay `vector<bool>` bằng `vector<char>`, và thu thêm hiệu năng nhờ bộ xử lý đọc ghi trực tiếp theo byte mà không cần dùng các phép toán bit để tách từng bit riêng lẻ.
Phép đo hiệu năng ([liên kết](https://gist.github.com/jakobkogler/e6359ea9ced24fe304f1a8af3c9bee0e)) cho thấy trong tình huống này dùng `vector<char>` nhanh hơn khoảng 3x so với dùng `vector<bool>`.
Một lưu ý thận trọng: các con số đó có thể khác nhau tùy thuộc vào kiến trúc, trình biên dịch và mức tối ưu hóa.

Dưới đây là cài đặt đếm số lượng số nguyên tố nhỏ hơn hoặc bằng $n$ bằng sàng theo khối.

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

Thời gian chạy của sàng theo khối bằng với sàng Eratosthenes thông thường (trừ khi kích thước khối rất nhỏ), nhưng bộ nhớ cần thiết giảm xuống còn $O(\sqrt{n} + S)$ và tận dụng bộ nhớ đệm tốt hơn.
Mặt khác, ta sẽ phải thực hiện một phép chia cho mỗi cặp gồm một khối và một số nguyên tố trong $[1; \sqrt{n}]$, và điều này sẽ tệ hơn nhiều nếu kích thước khối nhỏ.
Do đó, cần giữ sự cân bằng khi chọn hằng số $S$.
Ta đạt được kết quả tốt nhất khi kích thước khối nằm trong khoảng từ $10^4$ đến $10^5$.

## Tìm số nguyên tố trên một đoạn { #find-primes-in-range }

Đôi khi ta cần tìm tất cả các số nguyên tố trong một đoạn $[L,R]$ có độ dài nhỏ (ví dụ $R - L + 1 \approx 1e7$), trong khi $R$ có thể rất lớn (ví dụ $1e12$).

Để giải bài toán này, ta có thể dùng ý tưởng của sàng phân đoạn.
Ta sinh trước tất cả các số nguyên tố đến $\sqrt R$, rồi dùng các số nguyên tố đó để đánh dấu mọi hợp số trong đoạn $[L, R]$.

```cpp
vector<char> segmented_sieve(long long L, long long R) {
    // sinh mọi số nguyên tố đến sqrt(R)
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

Ta cũng có thể không sinh trước các số nguyên tố:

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

Hiển nhiên, độ phức tạp tệ hơn, cụ thể là $O((R - L + 1) \log (R) + \sqrt R)$. Tuy nhiên, trên thực tế nó vẫn chạy rất nhanh.

## Biến thể thời gian tuyến tính { #linear-time-modification }

Ta có thể chỉnh sửa thuật toán sao cho nó chỉ có độ phức tạp thời gian tuyến tính.
Cách tiếp cận này được mô tả trong bài [Sàng tuyến tính](prime-sieve-linear.md).
Tuy nhiên, thuật toán đó cũng có những nhược điểm riêng.

## Bài tập luyện tập { #practice-problems }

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
