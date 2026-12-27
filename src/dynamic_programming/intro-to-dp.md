---
tags:
  - Original
---

# Nhập môn quy hoạch động { #introduction-to-dynamic-programming }

Bản chất của quy hoạch động là tránh tính toán lặp lại. Nhiều bài toán quy hoạch động giải được một cách tự nhiên bằng đệ quy. Khi đó, dễ nhất là viết lời giải đệ quy, rồi lưu các trạng thái lặp lại vào một bảng tra cứu. Cách làm này gọi là quy hoạch động từ trên xuống (top-down) có ghi nhớ. Thuật ngữ là "memoization" (như ghi vào sổ ghi nhớ, memo pad), không phải "memorization" (học thuộc lòng).

Một trong những ví dụ cơ bản và kinh điển nhất của cách làm này là dãy Fibonacci. Công thức đệ quy của nó là $f(n) = f(n-1) + f(n-2)$ với $n \ge 2$, còn $f(0)=0$ và $f(1)=1$. Trong C++, ta viết như sau:

```cpp
int f(int n) {
    if (n == 0) return 0;
    if (n == 1) return 1;
    return f(n - 1) + f(n - 2);
}
```

Thời gian chạy của hàm đệ quy này là hàm mũ, xấp xỉ $O(2^n)$, vì một lời gọi ( $f(n)$ ) sinh ra 2 lời gọi có kích thước tương đương ($f(n-1)$ và $f(n-2)$ ).

## Tăng tốc Fibonacci bằng quy hoạch động (ghi nhớ) { #speeding-up-fibonacci-with-dynamic-programming-memoization }

Hàm đệ quy hiện tại giải Fibonacci trong thời gian mũ. Nghĩa là ta chỉ xử lý được các đầu vào nhỏ, lớn hơn một chút là bài toán đã quá khó. Chẳng hạn, $f(29)$ kéo theo *hơn 1 triệu* lời gọi hàm!

Để tăng tốc, ta nhận thấy số bài toán con chỉ là $O(n)$. Tức là, để tính $f(n)$ ta chỉ cần biết $f(n-1),f(n-2), \dots ,f(0)$. Vì vậy, thay vì tính lại các bài toán con này, ta giải mỗi bài một lần rồi lưu kết quả vào bảng tra cứu. Các lời gọi sau sẽ tra bảng và trả về kết quả ngay, nhờ đó loại bỏ được khối lượng tính toán theo hàm mũ!

Mỗi lời gọi đệ quy sẽ tra bảng xem giá trị đã được tính chưa. Việc này tốn $O(1)$ thời gian. Nếu đã tính rồi thì trả về kết quả, nếu chưa thì tính hàm như bình thường. Tổng thời gian chạy là $O(n)$. Đây là cải tiến rất lớn so với thuật toán thời gian mũ trước đó!

```cpp
const int MAXN = 100;
bool found[MAXN];
int memo[MAXN];

int f(int n) {
    if (found[n]) return memo[n];
    if (n == 0) return 0;
    if (n == 1) return 1;

    found[n] = true;
    return memo[n] = f(n - 1) + f(n - 2);
}
```

Với hàm đệ quy có ghi nhớ mới, $f(29)$, vốn cần *hơn 1 triệu lời gọi*, giờ *chỉ cần 57* lời gọi, ít hơn gần *20.000 lần*! Trớ trêu là giờ đây ta lại bị giới hạn bởi kiểu dữ liệu. $f(46)$ là số Fibonacci cuối cùng còn chứa vừa trong số nguyên 32 bit có dấu.

Thông thường, ta cố lưu trạng thái trong mảng nếu được, vì thời gian tra cứu là $O(1)$ với chi phí phụ rất nhỏ. Tuy nhiên, tổng quát hơn, ta có thể lưu trạng thái theo bất kỳ cách nào. Chẳng hạn cây tìm kiếm nhị phân (`map` trong C++) hoặc bảng băm (`unordered_map` trong C++).

Ví dụ:

```cpp
unordered_map<int, int> memo;
int f(int n) {
    if (memo.count(n)) return memo[n];
    if (n == 0) return 0;
    if (n == 1) return 1;

    return memo[n] = f(n - 1) + f(n - 2);
}
```

Hoặc tương tự:

```cpp
map<int, int> memo;
int f(int n) {
    if (memo.count(n)) return memo[n];
    if (n == 0) return 0;
    if (n == 1) return 1;

    return memo[n] = f(n - 1) + f(n - 2);
}
```

Với một hàm đệ quy có ghi nhớ tổng quát, cả hai cách này gần như luôn chậm hơn phiên bản dùng mảng.
Các cách lưu trạng thái này chủ yếu hữu ích khi vector hoặc xâu là một phần của không gian trạng thái.

Cách đơn giản nhất để phân tích thời gian chạy của một hàm đệ quy có ghi nhớ là:

$$\text{công việc cho mỗi bài toán con} * \text{số bài toán con}$$

Về lý thuyết, dùng cây tìm kiếm nhị phân (map trong C++) để lưu trạng thái sẽ cho $O(n \log n)$, vì mỗi lần tra cứu và chèn tốn $O(\log n)$, và với $O(n)$ bài toán con khác nhau, ta có thời gian $O(n \log n)$.

Cách tiếp cận này gọi là từ trên xuống (top-down): ta gọi hàm với một giá trị cần hỏi, việc tính toán đi từ trên (giá trị được hỏi) xuống đáy (các trường hợp cơ sở của đệ quy), và đi tắt nhờ ghi nhớ trên đường đi.

## Quy hoạch động từ dưới lên (bottom-up) { #bottom-up-dynamic-programming }

Đến giờ bạn mới chỉ thấy quy hoạch động từ trên xuống có ghi nhớ. Tuy nhiên, ta cũng có thể giải bài toán bằng quy hoạch động từ dưới lên.
Từ dưới lên ngược hẳn với từ trên xuống: bạn bắt đầu ở đáy (các trường hợp cơ sở của đệ quy), rồi mở rộng dần ra ngày càng nhiều giá trị.

Để tính số Fibonacci từ dưới lên, ta khởi tạo các trường hợp cơ sở trong một mảng. Sau đó, chỉ cần áp dụng định nghĩa đệ quy trên mảng:

```cpp
const int MAXN = 100;
int fib[MAXN];

int f(int n) {
    fib[0] = 0;
    fib[1] = 1;
    for (int i = 2; i <= n; i++) fib[i] = fib[i - 1] + fib[i - 2];

    return fib[n];
}
```

Dĩ nhiên, viết như trên thì hơi ngớ ngẩn vì hai lý do:
Thứ nhất, ta phải làm lại công việc nếu gọi hàm nhiều hơn một lần.
Thứ hai, ta chỉ cần hai giá trị trước đó để tính phần tử hiện tại. Vì vậy, có thể giảm bộ nhớ từ $O(n)$ xuống $O(1)$.

Một lời giải quy hoạch động từ dưới lên cho Fibonacci dùng $O(1)$ bộ nhớ có thể như sau:

```cpp
const int MAX_SAVE = 3;
int fib[MAX_SAVE];

int f(int n) {
    fib[0] = 0;
    fib[1] = 1;
    for (int i = 2; i <= n; i++)
        fib[i % MAX_SAVE] = fib[(i - 1) % MAX_SAVE] + fib[(i - 2) % MAX_SAVE];

    return fib[n % MAX_SAVE];
}
```

Lưu ý rằng ta đã đổi hằng số từ `MAXN` thành `MAX_SAVE`. Đó là vì tổng số phần tử cần truy cập chỉ là 3. Con số này không còn tăng theo kích thước đầu vào, và theo định nghĩa, đó là bộ nhớ $O(1)$. Ngoài ra, ta dùng một mẹo quen thuộc (phép chia lấy dư) để chỉ giữ lại những giá trị cần dùng.

Vậy là xong. Đó là những điều cơ bản của quy hoạch động: đừng làm lại việc bạn đã làm rồi.

Một cách để giỏi quy hoạch động hơn là nghiên cứu các ví dụ kinh điển.

## Các bài toán quy hoạch động kinh điển { #classic-dynamic-programming-problems }
| Tên                                            | Mô tả/Ví dụ |
| ---------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [Xếp ba lô 0-1](../dynamic_programming/knapsack.md) | Cho $N$ đồ vật có trọng lượng $w_i$, giá trị $v_i$ và trọng lượng tối đa $W$. Tổng $\sum_{i=1}^{k} v_i$ lớn nhất là bao nhiêu khi chọn tập con gồm $k$ đồ vật ($1 \le k \le N$) sao cho $\sum_{i=1}^{k} w_i \le W$? |
| Tổng tập con | Cho $N$ số nguyên và $T$, xác định xem có tập con nào của tập đã cho có tổng các phần tử bằng $T$ hay không. |
| [Dãy con tăng dài nhất (LIS)](../dynamic_programming/longest_increasing_subsequence.md) | Cho một mảng gồm $N$ số nguyên. Hãy tìm LIS của mảng, tức là một dãy con mà mỗi phần tử đều lớn hơn phần tử đứng trước. |
| Đếm đường đi trên mảng 2D | Cho $N$ và $M$, đếm tất cả các đường đi khác nhau từ $(1,1)$ đến $(N, M)$, trong đó mỗi bước đi từ $(i,j)$ đến $(i+1,j)$ hoặc $(i,j+1)$. |
| Dãy con chung dài nhất | Cho hai xâu $s$ và $t$. Tìm độ dài của xâu dài nhất là dãy con của cả $s$ lẫn $t$. |
| Đường đi dài nhất trên đồ thị có hướng không chu trình (DAG) | Tìm đường đi dài nhất trên đồ thị có hướng không chu trình (DAG). |
| Dãy con đối xứng dài nhất | Tìm dãy con đối xứng dài nhất (LPS) của một xâu cho trước. |
| Cắt thanh | Cho một thanh dài $n$ đơn vị và mảng số nguyên cuts, trong đó cuts[i] là một vị trí cần cắt. Chi phí một lần cắt bằng độ dài đoạn thanh bị cắt. Tổng chi phí cắt nhỏ nhất là bao nhiêu. |
| Khoảng cách chỉnh sửa | Khoảng cách chỉnh sửa giữa hai xâu là số thao tác ít nhất cần để biến xâu này thành xâu kia. Các thao tác gồm ["Thêm", "Xóa", "Thay"] |

## Chủ đề liên quan { #related-topics }
* [Bitmask Dynamic Programming](../dynamic_programming/profile-dynamics.md)
* Quy hoạch động chữ số
* Quy hoạch động trên cây

Dĩ nhiên, mẹo quan trọng nhất là luyện tập.

## Bài tập luyện tập { #practice-problems }
* [LeetCode - 1137. N-th Tribonacci Number](https://leetcode.com/problems/n-th-tribonacci-number/description/)
* [LeetCode - 118. Pascal's Triangle](https://leetcode.com/problems/pascals-triangle/description/)
* [LeetCode - 1025. Divisor Game](https://leetcode.com/problems/divisor-game/description/)
* [Codeforces - Vacations](https://codeforces.com/problemset/problem/699/C)
* [Codeforces - Hard problem](https://codeforces.com/problemset/problem/706/C)
* [Codeforces - Zuma](https://codeforces.com/problemset/problem/607/b)
* [LeetCode - 221. Maximal Square](https://leetcode.com/problems/maximal-square/description/)
* [LeetCode - 1039. Minimum Score Triangulation of Polygon](https://leetcode.com/problems/minimum-score-triangulation-of-polygon/description/)

## Các kỳ thi DP { #dp-contests }
* [Atcoder - Educational DP Contest](https://atcoder.jp/contests/dp/tasks)
* [CSES - Dynamic Programming](https://cses.fi/problemset/list/)

