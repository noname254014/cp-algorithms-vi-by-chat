---
tags:
  - Original
---

# Bảng thưa { #sparse-table }

Bảng thưa (Sparse Table) là một cấu trúc dữ liệu cho phép trả lời các truy vấn trên đoạn.
Nó có thể trả lời hầu hết các truy vấn trên đoạn trong $O(\log n)$, nhưng sức mạnh thực sự của nó là trả lời các truy vấn cực tiểu trên đoạn (hoặc tương đương truy vấn cực đại trên đoạn).
Với những truy vấn đó nó có thể tính đáp án trong thời gian $O(1)$.

Nhược điểm duy nhất của cấu trúc dữ liệu này là nó chỉ dùng được trên các mảng _bất biến_.
Điều này có nghĩa mảng không thể bị thay đổi giữa hai truy vấn.
Nếu bất kỳ phần tử nào trong mảng thay đổi, toàn bộ cấu trúc dữ liệu phải được tính lại.

## Trực giác { #intuition }

Bất kỳ số không âm nào cũng có thể biểu diễn duy nhất thành tổng các lũy thừa của hai giảm dần.
Đây chỉ là một biến thể của biểu diễn nhị phân của một số.
Ví dụ $13 = (1101)_2 = 8 + 4 + 1$.
Với một số $x$ có thể có nhiều nhất $\lceil \log_2 x \rceil$ số hạng.

Cùng lý do, bất kỳ khoảng nào cũng có thể biểu diễn duy nhất thành hợp của các khoảng có độ dài là các lũy thừa của hai giảm dần.
Ví dụ $[2, 14] = [2, 9] \cup [10, 13] \cup [14, 14]$, trong đó khoảng đầy đủ có độ dài 13, và các khoảng riêng lẻ có độ dài lần lượt 8, 4 và 1.
Và ở đây hợp cũng gồm nhiều nhất $\lceil \log_2(\text{độ dài khoảng}) \rceil$ khoảng.

Ý tưởng chính đằng sau Bảng thưa là tiền tính sẵn mọi đáp án cho các truy vấn trên đoạn có độ dài là lũy thừa của hai.
Sau đó một truy vấn trên đoạn khác có thể được trả lời bằng cách tách đoạn thành các đoạn có độ dài lũy thừa của hai, tra các đáp án đã tiền tính, và kết hợp chúng để nhận đáp án đầy đủ.

## Tiền tính { #precomputation }

Ta sẽ dùng một mảng 2 chiều để lưu đáp án của các truy vấn đã tiền tính.
$\text{st}[i][j]$ sẽ lưu đáp án cho đoạn $[j, j + 2^i - 1]$ có độ dài $2^i$.
Kích thước của mảng 2 chiều sẽ là $(K + 1) \times \text{MAXN}$, trong đó $\text{MAXN}$ là độ dài mảng lớn nhất có thể.
$\text{K}$ phải thỏa $\text{K} \ge \lfloor \log_2 \text{MAXN} \rfloor$, vì $2^{\lfloor \log_2 \text{MAXN} \rfloor}$ là lũy thừa của hai lớn nhất mà ta phải hỗ trợ.
Với các mảng có độ dài hợp lý ($\le 10^7$ phần tử), $K = 25$ là một giá trị tốt.

Chiều $\text{MAXN}$ đứng thứ hai để cho phép các truy cập bộ nhớ liên tiếp (thân thiện với cache).

```{.cpp file=sparsetable_definition}
int st[K + 1][MAXN];
```

Vì đoạn $[j, j + 2^i - 1]$ độ dài $2^i$ tách gọn thành các đoạn $[j, j + 2^{i - 1} - 1]$ và $[j + 2^{i - 1}, j + 2^i - 1]$, cả hai đều độ dài $2^{i - 1}$, ta có thể sinh bảng hiệu quả bằng quy hoạch động:

```{.cpp file=sparsetable_generation}
std::copy(array.begin(), array.end(), st[0]);

for (int i = 1; i <= K; i++)
    for (int j = 0; j + (1 << i) <= N; j++)
        st[i][j] = f(st[i - 1][j], st[i - 1][j + (1 << (i - 1))]);
```

Hàm $f$ sẽ phụ thuộc vào loại truy vấn.
Với truy vấn tổng trên đoạn nó sẽ tính tổng, với truy vấn cực tiểu trên đoạn nó sẽ tính cực tiểu.

Độ phức tạp thời gian của tiền tính là $O(\text{N} \log \text{N})$.

## Truy vấn tổng trên đoạn { #range-sum-queries }

Với loại truy vấn này, ta muốn tìm tổng của mọi giá trị trong một đoạn.
Do đó định nghĩa tự nhiên của hàm $f$ là $f(x, y) = x + y$.
Ta có thể xây dựng cấu trúc dữ liệu bằng:

```{.cpp file=sparsetable_sum_generation}
long long st[K + 1][MAXN];

std::copy(array.begin(), array.end(), st[0]);

for (int i = 1; i <= K; i++)
    for (int j = 0; j + (1 << i) <= N; j++)
        st[i][j] = st[i - 1][j] + st[i - 1][j + (1 << (i - 1))];
```

Để trả lời truy vấn tổng cho đoạn $[L, R]$, ta duyệt mọi lũy thừa của hai, bắt đầu từ cái lớn nhất.
Ngay khi một lũy thừa của hai $2^i$ nhỏ hơn hoặc bằng độ dài của đoạn ($= R - L + 1$), ta xử lý phần đầu của đoạn $[L, L + 2^i - 1]$, và tiếp tục với đoạn còn lại $[L + 2^i, R]$.

```{.cpp file=sparsetable_sum_query}
long long sum = 0;
for (int i = K; i >= 0; i--) {
    if ((1 << i) <= R - L + 1) {
        sum += st[i][L];
        L += 1 << i;
    }
}
```

Độ phức tạp thời gian cho một Truy vấn tổng trên đoạn là $O(K) = O(\log \text{MAXN})$.

## Truy vấn cực tiểu trên đoạn (RMQ) { #range-minimum-queries-rmq }

Đây là những truy vấn mà Bảng thưa tỏa sáng.
Khi tính cực tiểu của một đoạn, không quan trọng ta xử lý một giá trị trong đoạn một lần hay hai lần.
Do đó thay vì tách một đoạn thành nhiều đoạn, ta cũng có thể tách đoạn thành chỉ hai đoạn chồng nhau có độ dài lũy thừa của hai.
Ví dụ ta có thể tách đoạn $[1, 6]$ thành các đoạn $[1, 4]$ và $[3, 6]$.
Cực tiểu trên đoạn của $[1, 6]$ rõ ràng bằng cực tiểu của cực tiểu trên đoạn của $[1, 4]$ và cực tiểu trên đoạn của $[3, 6]$.
Vậy ta có thể tính cực tiểu của đoạn $[L, R]$ bằng:

$$\min(\text{st}[i][L], \text{st}[i][R - 2^i + 1]) \quad \text{trong đó } i = \log_2(R - L + 1)$$

Điều này đòi hỏi ta có thể tính $\log_2(R - L + 1)$ nhanh.
Bạn có thể làm được điều đó bằng cách tiền tính mọi logarit:

```{.cpp file=sparse_table_log_table}
int lg[MAXN+1];
lg[1] = 0;
for (int i = 2; i <= MAXN; i++)
    lg[i] = lg[i/2] + 1;
```
Ngoài ra, log có thể được tính ngay tại chỗ với không gian và thời gian hằng số:
```c++
// C++20
#include <bit>
int log2_floor(unsigned long i) {
    return std::bit_width(i) - 1;
}

// pre C++20
int log2_floor(unsigned long long i) {
    return i ? __builtin_clzll(1) - __builtin_clzll(i) : -1;
}
```
[Benchmark này](https://quick-bench.com/q/Zghbdj_TEkmw4XG2nqOpD3tsJ8U) cho thấy dùng mảng `lg` chậm hơn vì cache miss.

Sau đó ta cần tiền tính cấu trúc Bảng thưa. Lần này ta định nghĩa $f$ với $f(x, y) = \min(x, y)$.

```{.cpp file=sparse_table_minimum_generation}
int st[K + 1][MAXN];

std::copy(array.begin(), array.end(), st[0]);

for (int i = 1; i <= K; i++)
    for (int j = 0; j + (1 << i) <= N; j++)
        st[i][j] = min(st[i - 1][j], st[i - 1][j + (1 << (i - 1))]);
```

Và cực tiểu của một đoạn $[L, R]$ có thể tính bằng:

```{.cpp file=sparse_table_minimum_query}
int i = lg[R - L + 1];
int minimum = min(st[i][L], st[i][R - (1 << i) + 1]);
```

Độ phức tạp thời gian cho một Truy vấn cực tiểu trên đoạn là $O(1)$.

## Các cấu trúc dữ liệu tương tự hỗ trợ nhiều loại truy vấn hơn { #similar-data-structures-supporting-more-types-of-queries }

Một trong những điểm yếu chính của cách tiếp cận $O(1)$ đã thảo luận ở mục trước là cách này chỉ hỗ trợ các truy vấn của [hàm lũy đẳng](https://en.wikipedia.org/wiki/Idempotence).
Tức là nó hoạt động tốt với truy vấn cực tiểu trên đoạn, nhưng không thể trả lời truy vấn tổng trên đoạn bằng cách này.

Có các cấu trúc dữ liệu tương tự có thể xử lý bất kỳ loại hàm kết hợp nào và trả lời truy vấn trên đoạn trong $O(1)$.
Một trong số đó được gọi là [Disjoint Sparse Table](https://discuss.codechef.com/questions/117696/tutorial-disjoint-sparse-table).
Một cái khác sẽ là [Sqrt Tree](sqrt-tree.md).

## Bài tập luyện tập { #practice-problems }

* [SPOJ - RMQSQ](http://www.spoj.com/problems/RMQSQ/)
* [SPOJ - THRBL](http://www.spoj.com/problems/THRBL/)
* [Codechef - MSTICK](https://www.codechef.com/problems/MSTICK)
* [Codechef - SEAD](https://www.codechef.com/problems/SEAD)
* [Codeforces - CGCDSSQ](http://codeforces.com/contest/475/problem/D)
* [Codeforces - R2D2 and Droid Army](http://codeforces.com/problemset/problem/514/D)
* [Codeforces - Maximum of Maximums of Minimums](http://codeforces.com/problemset/problem/872/B)
* [SPOJ - Miraculous](http://www.spoj.com/problems/TNVFC1M/)
* [DevSkill - Multiplication Interval (archived)](http://web.archive.org/web/20200922003506/https://devskill.com/CodingProblems/ViewProblem/19)
* [Codeforces - Animals and Puzzles](http://codeforces.com/contest/713/problem/D)
* [Codeforces - Trains and Statistics](http://codeforces.com/contest/675/problem/E)
* [SPOJ - Postering](http://www.spoj.com/problems/POSTERIN/)
* [SPOJ - Negative Score](http://www.spoj.com/problems/RPLN/)
* [SPOJ - A Famous City](http://www.spoj.com/problems/CITY2/)
* [SPOJ - Diferencija](http://www.spoj.com/problems/DIFERENC/)
* [Codeforces - Turn off the TV](http://codeforces.com/contest/863/problem/E)
* [Codeforces - Map](http://codeforces.com/contest/15/problem/D)
* [Codeforces - Awards for Contestants](http://codeforces.com/contest/873/problem/E)
* [Codeforces - Longest Regular Bracket Sequence](http://codeforces.com/contest/5/problem/C)
* [CSES - Static Range Minimum Queries](https://cses.fi/problemset/task/1647)
* [Codeforces - Array Stabilization (GCD version)](http://codeforces.com/problemset/problem/1547/F)
