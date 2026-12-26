---
tags:
  - Original
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/data_structures/sparse-table.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Sparse table

Sparse table là cấu trúc dữ liệu hỗ trợ trả lời các truy vấn trên đoạn. Cấu trúc này xử lý được phần lớn truy vấn đoạn trong $O(\log n)$, nhưng phát huy hiệu quả nhất với truy vấn tìm giá trị nhỏ nhất (hoặc tương đương là lớn nhất) trên đoạn. Với các truy vấn đó, nó có thể trả lời trong $O(1)$.

Nhược điểm duy nhất của cấu trúc dữ liệu này là chỉ dùng được với mảng _bất biến_: mảng không được thay đổi giữa hai truy vấn. Nếu một phần tử thay đổi, phải xây dựng lại toàn bộ cấu trúc dữ liệu.

## Trực giác

Mọi số nguyên không âm đều có thể biểu diễn duy nhất thành tổng các lũy thừa của $2$ giảm dần. Đây chỉ là một dạng biểu diễn nhị phân của số. Chẳng hạn, $13 = (1101)_2 = 8 + 4 + 1$. Với số $x$, số lượng số hạng không quá $\lceil \log_2 x \rceil$.

Tương tự, mọi đoạn đều có thể biểu diễn duy nhất thành hợp của các đoạn có độ dài là những lũy thừa của $2$ giảm dần. Chẳng hạn, $[2, 14] = [2, 9] \cup [10, 13] \cup [14, 14]$, trong đó đoạn ban đầu có độ dài $13$, còn các đoạn thành phần có độ dài lần lượt là $8$, $4$ và $1$. Ở đây, hợp cũng gồm không quá $\lceil \log_2(\text{độ dài đoạn}) \rceil$ đoạn.

Ý tưởng chính của sparse table là tính trước đáp án cho mọi truy vấn đoạn có độ dài là lũy thừa của $2$. Sau đó, có thể trả lời một truy vấn đoạn bất kỳ bằng cách chia đoạn đó thành các đoạn có độ dài là lũy thừa của $2$, tra các đáp án đã tính và kết hợp chúng để thu được kết quả.

## Tính trước

Ta dùng một mảng hai chiều để lưu đáp án cho các truy vấn đã tính trước. $\text{st}[i][j]$ lưu đáp án cho đoạn $[j, j + 2^i - 1]$ có độ dài $2^i$.

Kích thước mảng hai chiều là $(K + 1) \times \text{MAXN}$, trong đó $\text{MAXN}$ là độ dài lớn nhất có thể của mảng. Cần chọn $\text{K} \ge \lfloor \log_2 \text{MAXN} \rfloor$, vì $2^{\lfloor \log_2 \text{MAXN} \rfloor}$ là độ dài lũy thừa của $2$ lớn nhất cần hỗ trợ. Với các mảng có kích thước hợp lý ($\le 10^7$ phần tử), $K = 25$ là một lựa chọn phù hợp.

Chiều $\text{MAXN}$ được đặt thứ hai để các lần truy cập bộ nhớ liên tiếp thân thiện hơn với bộ nhớ đệm.

```{.cpp file=sparsetable_definition}
int st[K + 1][MAXN];
```

Đoạn $[j, j + 2^i - 1]$ độ dài $2^i$ có thể chia thành hai đoạn $[j, j + 2^{i - 1} - 1]$ và $[j + 2^{i - 1}, j + 2^i - 1]$, mỗi đoạn dài $2^{i - 1}$. Vì vậy, ta có thể tạo bảng hiệu quả bằng quy hoạch động:

```{.cpp file=sparsetable_generation}
std::copy(array.begin(), array.end(), st[0]);

for (int i = 1; i <= K; i++)
    for (int j = 0; j + (1 << i) <= N; j++)
        st[i][j] = f(st[i - 1][j], st[i - 1][j + (1 << (i - 1))]);
```

Hàm $f$ phụ thuộc vào loại truy vấn. Với truy vấn tính tổng trên đoạn, hàm này tính tổng; với truy vấn tìm giá trị nhỏ nhất, hàm tính giá trị nhỏ nhất.

Độ phức tạp thời gian của bước tính trước là $O(\text{N} \log \text{N})$.

## Truy vấn tổng trên đoạn

Với loại truy vấn này, ta cần tính tổng mọi giá trị trong một đoạn. Do đó, định nghĩa tự nhiên của hàm $f$ là $f(x, y) = x + y$. Ta có thể xây dựng cấu trúc dữ liệu như sau:

```{.cpp file=sparsetable_sum_generation}
long long st[K + 1][MAXN];

std::copy(array.begin(), array.end(), st[0]);

for (int i = 1; i <= K; i++)
    for (int j = 0; j + (1 << i) <= N; j++)
        st[i][j] = st[i - 1][j] + st[i - 1][j + (1 << (i - 1))];
```

Để tính tổng trên đoạn $[L, R]$, ta duyệt các lũy thừa của $2$ từ lớn xuống nhỏ. Khi gặp lũy thừa $2^i$ nhỏ hơn hoặc bằng độ dài đoạn ($= R - L + 1$), ta xử lý phần đầu $[L, L + 2^i - 1]$, rồi tiếp tục với đoạn còn lại $[L + 2^i, R]$.

```{.cpp file=sparsetable_sum_query}
long long sum = 0;
for (int i = K; i >= 0; i--) {
    if ((1 << i) <= R - L + 1) {
        sum += st[i][L];
        L += 1 << i;
    }
}
```

Độ phức tạp của truy vấn tổng trên đoạn là $O(K) = O(\log \text{MAXN})$.

## Truy vấn tìm giá trị nhỏ nhất trên đoạn (RMQ)

Đây là loại truy vấn mà sparse table phát huy hiệu quả nhất. Khi tìm giá trị nhỏ nhất trên một đoạn, việc xử lý một giá trị trong đoạn một hay hai lần không ảnh hưởng đến kết quả. Vì vậy, thay vì chia đoạn thành nhiều đoạn con, ta có thể chia thành hai đoạn chồng lấn, mỗi đoạn có độ dài là lũy thừa của $2$.

Chẳng hạn, có thể chia đoạn $[1, 6]$ thành hai đoạn $[1, 4]$ và $[3, 6]$. Giá trị nhỏ nhất trên $[1, 6]$ chính là giá trị nhỏ nhất trong hai giá trị nhỏ nhất trên $[1, 4]$ và $[3, 6]$. Do đó, có thể tính giá trị nhỏ nhất trên $[L, R]$ bằng công thức:

$$\min(\text{st}[i][L], \text{st}[i][R - 2^i + 1]) \quad \text{ where } i = \log_2(R - L + 1)$$

Ta cần tính nhanh $\log_2(R - L + 1)$. Có thể làm điều đó bằng cách tính trước mọi giá trị logarit:

```{.cpp file=sparse_table_log_table}
int lg[MAXN+1];
lg[1] = 0;
for (int i = 2; i <= MAXN; i++)
    lg[i] = lg[i/2] + 1;
```

Ngoài ra, có thể tính logarit trực tiếp với bộ nhớ và thời gian hằng số:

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

[Phép đo này](https://quick-bench.com/q/Zghbdj_TEkmw4XG2nqOpD3tsJ8U) cho thấy dùng mảng `lg` chậm hơn do lỗi bộ nhớ đệm.

Tiếp theo, ta cần tính trước sparse table. Lần này, định nghĩa $f$ là $f(x, y) = \min(x, y)$.

```{.cpp file=sparse_table_minimum_generation}
int st[K + 1][MAXN];

std::copy(array.begin(), array.end(), st[0]);

for (int i = 1; i <= K; i++)
    for (int j = 0; j + (1 << i) <= N; j++)
        st[i][j] = min(st[i - 1][j], st[i - 1][j + (1 << (i - 1))]);
```

Giá trị nhỏ nhất trên đoạn $[L, R]$ được tính như sau:

```{.cpp file=sparse_table_minimum_query}
int i = lg[R - L + 1];
int minimum = min(st[i][L], st[i][R - (1 << i) + 1]);
```

Độ phức tạp của truy vấn tìm giá trị nhỏ nhất trên đoạn là $O(1)$.

## Các cấu trúc dữ liệu tương tự hỗ trợ nhiều loại truy vấn hơn

Một nhược điểm chính của cách truy vấn $O(1)$ ở phần trước là chỉ hỗ trợ các truy vấn với [hàm lũy đẳng](https://en.wikipedia.org/wiki/Idempotence). Chẳng hạn, cách này rất phù hợp với truy vấn tìm giá trị nhỏ nhất trên đoạn, nhưng không thể dùng để trả lời truy vấn tổng trên đoạn.

Có những cấu trúc dữ liệu tương tự xử lý được mọi hàm có tính kết hợp và trả lời truy vấn đoạn trong $O(1)$. Một cấu trúc như vậy được gọi là [Disjoint Sparse Table](https://discuss.codechef.com/questions/117696/tutorial-disjoint-sparse-table). Cấu trúc khác là [Sqrt Tree](sqrt-tree.md).

## Bài tập thực hành

* [SPOJ - RMQSQ](http://www.spoj.com/problems/RMQSQ/)
* [SPOJ - THRBL](http://www.spoj.com/problems/THRBL/)
* [CodeChef - MSTICK](https://www.codechef.com/problems/MSTICK)
* [CodeChef - SEAD](https://www.codechef.com/problems/SEAD)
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
