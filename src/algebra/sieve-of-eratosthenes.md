---
tags:
  - Translated
e_maxx_link: eratosthenes_sieve
---

# Sàng Eratosthenes (Sieve of Eratosthenes) {: #sieve-of-eratosthenes}

**Sàng Eratosthenes** tìm tất cả số nguyên tố trong đoạn $[1,n]$ với độ phức tạp thời gian $O(n\log\log n)$.

![Minh họa quá trình sàng Eratosthenes](sieve_eratosthenes.png)

## Ý tưởng và cài đặt (Implementation) {: #implementation}

Ban đầu, xem mọi số từ 2 đến $n$ là ứng viên nguyên tố. Duyệt các số theo thứ tự tăng dần. Khi gặp một số $i$ chưa bị đánh dấu, ta biết $i$ là số nguyên tố và đánh dấu mọi bội lớn hơn của nó là hợp số. Có thể bắt đầu từ $i^2$, vì các bội nhỏ hơn đã được đánh dấu bởi những ước nguyên tố nhỏ hơn $i$.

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

Thuật toán sử dụng $O(n)$ bộ nhớ. Điều kiện `(long long)i * i <= n` giúp tránh tràn số khi tính bình phương trong kiểu `int`.

## Phân tích độ phức tạp (Asymptotic analysis) {: #asymptotic-analysis}

Với mỗi số nguyên tố $p\le n$, vòng lặp bên trong thực hiện xấp xỉ $n/p$ thao tác. Tổng số thao tác có dạng:

$$\sum_{\substack{p\le n,\\p\text{ nguyên tố}}}\frac np
=n\sum_{\substack{p\le n,\\p\text{ nguyên tố}}}\frac1p.$$

Dựa trên phân bố số nguyên tố và xấp xỉ số nguyên tố thứ $k$ bởi $k\ln k$, tổng nghịch đảo các số nguyên tố không vượt quá $n$ có bậc tăng trưởng $\ln\ln n$. Vì vậy, tổng thời gian chạy là $O(n\log\log n)$.

## Các tối ưu hóa (Optimizations) {: #different-optimizations-of-the-sieve-of-eratosthenes}

### Chỉ sàng đến căn bậc hai (Sieving till root) {: #sieving-till-root}

Để đánh dấu hợp số trong đoạn đến $n$, chỉ cần duyệt các số nguyên tố không vượt quá $\sqrt n$:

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

### Chỉ xét số lẻ (Sieving by the odd numbers only) {: #sieving-by-the-odd-numbers-only}

Ngoại trừ số 2, mọi số chẵn đều là hợp số. Vì thế, ta có thể xử lý riêng số 2 rồi chỉ lưu và đánh dấu các số lẻ, giảm gần một nửa dung lượng bộ nhớ và số thao tác.

### Bộ nhớ và tốc độ (Memory consumption and speed of operations) {: #memory-consumption-and-speed-of-operations}

Trong C++, `vector<bool>` là cấu trúc chuyên biệt để lưu bit, thường chỉ dùng khoảng $n/8$ byte. Nó tiết kiệm bộ nhớ nhưng thao tác từng bit có thể có chi phí phụ. `vector<char>` dùng nhiều bộ nhớ hơn nhưng đôi khi truy cập nhanh hơn. Tốc độ thực tế phụ thuộc kiến trúc CPU, trình biên dịch và kích thước dữ liệu; nên benchmark trên môi trường mục tiêu.

### Sàng phân đoạn (Segmented Sieve) {: #segmented-sieve}

Khi $n$ quá lớn để lưu toàn bộ mảng đánh dấu, ta chia đoạn cần sàng thành các khối có kích thước $S$. Trước hết, tính các số nguyên tố đến $\sqrt n$. Sau đó, xử lý từng khối một, dùng các số nguyên tố đã tính để đánh dấu hợp số trong khối hiện tại.

Cách làm này giảm bộ nhớ xuống $O(\sqrt n+S)$ và cải thiện tính cục bộ của bộ nhớ đệm CPU. Kích thước khối cần được chọn phù hợp; giá trị thực tế thường nằm trong khoảng $10^4$ đến $10^5$, nhưng cần đo đạc theo môi trường.

Mẫu mã dưới đây đếm số nguyên tố không vượt quá $n$ bằng sàng phân đoạn:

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

### Tìm số nguyên tố trong một đoạn (Find primes in range) {: #find-primes-in-range}

Đôi khi cần tìm số nguyên tố trong đoạn $[L,R]$ có độ dài vừa phải, trong khi $R$ rất lớn. Ta có thể áp dụng sàng phân đoạn: tính trước các số nguyên tố đến $\sqrt R$, rồi dùng chúng để đánh dấu hợp số trong đoạn cần xét.

```cpp
vector<char> segmentedSieve(long long L, long long R) {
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
        for (long long j = max(i * i, (L + i - 1) / i * i); j <= R; j += i)
            isPrime[j - L] = false;
    if (L == 1)
        isPrime[0] = false;
    return isPrime;
}
```

Độ phức tạp thời gian xấp xỉ $O((R-L+1)\log\log R+\sqrt R\log\log\sqrt R)$.

## Sàng tuyến tính (Linear time modification) {: #linear-time-modification}

Có thể sửa đổi phương pháp để đạt độ phức tạp thời gian tuyến tính. Cách tiếp cận này được trình bày trong bài [Sàng tuyến tính](prime-sieve-linear.md), cùng với các ưu và nhược điểm riêng.

## Bài tập luyện tập {: #practice-problems}

- [LeetCode - Count Primes](https://leetcode.com/problems/count-primes/)
- [SPOJ - Printing Some Primes](http://www.spoj.com/problems/TDPRIMES/)
- [SPOJ - Prime Generator](http://www.spoj.com/problems/PRIME1/)
- [Codeforces - Almost Prime](https://codeforces.com/contest/26/problem/A)
