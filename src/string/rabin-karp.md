---
tags:
  - Translated
e_maxx_link: rabin_karp
---

# Thuật toán Rabin-Karp so khớp xâu { #rabin-karp-algorithm-for-string-matching }

Thuật toán này dựa trên khái niệm băm, nên nếu bạn chưa quen với băm xâu, hãy xem bài [băm xâu](string-hashing.md).
 
Thuật toán này do Rabin và Karp đưa ra năm 1987.

Bài toán: Cho hai xâu, một mẫu $s$ và một văn bản $t$, xác định xem mẫu có xuất hiện trong văn bản không, và nếu có thì liệt kê mọi lần xuất hiện của nó trong thời gian $O(|s| + |t|)$.

Thuật toán: Tính giá trị băm của mẫu $s$.
Tính giá trị băm của mọi tiền tố của văn bản $t$.
Khi đó, ta có thể so sánh một xâu con độ dài $|s|$ với $s$ trong thời gian hằng số nhờ các giá trị băm đã tính.
Vậy ta so sánh từng xâu con độ dài $|s|$ với mẫu. Việc này tốn tổng cộng $O(|t|)$ thời gian.
Do đó độ phức tạp cuối cùng của thuật toán là $O(|t| + |s|)$: cần $O(|s|)$ để tính giá trị băm của mẫu và $O(|t|)$ để so sánh từng xâu con độ dài $|s|$ với mẫu.

## Cài đặt { #implementation }
```{.cpp file=rabin_karp}
vector<int> rabin_karp(string const& s, string const& t) {
    const int p = 31; 
    const int m = 1e9 + 9;
    int S = s.size(), T = t.size();

    vector<long long> p_pow(max(S, T)); 
    p_pow[0] = 1; 
    for (int i = 1; i < (int)p_pow.size(); i++) 
        p_pow[i] = (p_pow[i-1] * p) % m;

    vector<long long> h(T + 1, 0); 
    for (int i = 0; i < T; i++)
        h[i+1] = (h[i] + (t[i] - 'a' + 1) * p_pow[i]) % m; 
    long long h_s = 0; 
    for (int i = 0; i < S; i++) 
        h_s = (h_s + (s[i] - 'a' + 1) * p_pow[i]) % m; 

    vector<int> occurrences;
    for (int i = 0; i + S - 1 < T; i++) {
        long long cur_h = (h[i+S] + m - h[i]) % m;
        if (cur_h == h_s * p_pow[i] % m)
            occurrences.push_back(i);
    }
    return occurrences;
}
```

## Bài tập luyện tập { #practice-problems }

* [SPOJ - Pattern Find](http://www.spoj.com/problems/NAJPF/)
* [Codeforces - Good Substrings](http://codeforces.com/problemset/problem/271/D)
* [Codeforces - Palindromic characteristics](https://codeforces.com/problemset/problem/835/D)
* [Leetcode - Longest Duplicate Substring](https://leetcode.com/problems/longest-duplicate-substring/)

