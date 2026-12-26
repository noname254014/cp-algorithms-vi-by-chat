---
tags:
  - Original
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/dynamic_programming/intro-to-dp.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Giới thiệu về quy hoạch động

Ý tưởng cốt lõi của quy hoạch động là tránh tính toán lặp lại. Nhiều bài toán quy hoạch động vốn có thể giải tự nhiên bằng đệ quy. Khi đó, cách đơn giản nhất là viết lời giải đệ quy trước, sau đó lưu các trạng thái đã tính vào bảng tra cứu. Cách làm này gọi là quy hoạch động từ trên xuống (*top-down*) với **memo hóa** (*memoization*). Hãy đọc là “memoization” (liên tưởng đến *memo pad* — sổ ghi nhớ), không phải *memorization*.

Một ví dụ cơ bản, kinh điển là dãy Fibonacci. Công thức đệ quy là $f(n)=f(n-1)+f(n-2)$ với $n \ge 2$, $f(0)=0$ và $f(1)=1$. Trong C++, ta viết như sau:

```cpp
int f(int n) {
    if (n == 0) return 0;
    if (n == 1) return 1;
    return f(n - 1) + f(n - 2);
}
```

Thời gian chạy của hàm đệ quy này là hàm mũ — xấp xỉ $O(2^n)$ — vì một lời gọi hàm ($f(n)$) dẫn đến hai lời gọi hàm có kích thước gần tương đương ($f(n-1)$ và $f(n-2)$).

## Tăng tốc Fibonacci bằng quy hoạch động (memo hóa)

Hàm đệ quy hiện tại giải bài toán Fibonacci trong thời gian hàm mũ. Điều đó có nghĩa là ta chỉ xử lý được đầu vào nhỏ trước khi bài toán trở nên quá tốn kém. Chẳng hạn, $f(29)$ dẫn đến *hơn một triệu* lời gọi hàm!

Để tăng tốc, ta nhận thấy số bài toán con chỉ là $O(n)$. Cụ thể, để tính $f(n)$, ta chỉ cần biết $f(n-1), f(n-2), \dots, f(0)$. Vì vậy, thay vì tính lại các bài toán con, ta giải mỗi bài một lần rồi lưu kết quả vào bảng tra cứu. Những lần gọi sau dùng bảng này và trả về kết quả ngay, nhờ đó loại bỏ lượng tính toán hàm mũ!

Mỗi lời gọi đệ quy sẽ kiểm tra bảng tra cứu để biết giá trị đã được tính chưa. Thao tác này tốn $O(1)$. Nếu đã tính rồi, trả về kết quả; nếu chưa, tính hàm như bình thường. Tổng thời gian chạy là $O(n)$, cải thiện rất lớn so với thuật toán hàm mũ trước đó!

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

Với hàm đệ quy đã memo hóa, $f(29)$ — vốn cần *hơn một triệu lời gọi* — giờ chỉ cần *57 lời gọi*, ít hơn gần *20.000 lần*! Trớ trêu thay, lúc này giới hạn nằm ở kiểu dữ liệu: $f(46)$ là số Fibonacci cuối cùng có thể biểu diễn bằng số nguyên có dấu 32 bit.

Thông thường, nếu có thể, ta lưu các trạng thái trong mảng vì thời gian tra cứu là $O(1)$ với chi phí phụ nhỏ nhất. Tuy nhiên, nói chung ta có thể lưu trạng thái theo bất kỳ cách nào. Ví dụ khác gồm cây tìm kiếm nhị phân (`map` trong C++) hoặc bảng băm (`unordered_map` trong C++).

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

Trong hầu hết trường hợp tổng quát, cả hai cách này đều chậm hơn phiên bản dùng mảng. Các cách lưu trạng thái thay thế này chủ yếu hữu ích khi trạng thái chứa vector hoặc chuỗi.

Cách phân tích thời gian chạy đơn giản của hàm đệ quy có memo hóa là:

$$\text{công việc cho mỗi bài toán con} * \text{số lượng bài toán con}$$

Dùng cây tìm kiếm nhị phân (`map` trong C++) để lưu trạng thái về mặt kỹ thuật sẽ cho độ phức tạp $O(n \log n)$: mỗi lần tra cứu và chèn tốn $O(\log n)$, còn có $O(n)$ bài toán con khác nhau.

Cách tiếp cận này gọi là từ trên xuống vì ta có thể gọi hàm với giá trị cần truy vấn, rồi phép tính đi từ trên (giá trị truy vấn) xuống dưới (các trường hợp cơ sở của đệ quy), đồng thời rút ngắn đường đi nhờ memo hóa.

## Quy hoạch động từ dưới lên

Đến đây, ta mới chỉ xét quy hoạch động từ trên xuống với memo hóa. Ta cũng có thể giải bài toán bằng quy hoạch động từ dưới lên. Đây là cách làm ngược lại với top-down: bắt đầu từ dưới (các trường hợp cơ sở của đệ quy), rồi mở rộng dần đến các giá trị lớn hơn.

Để tính Fibonacci theo cách từ dưới lên, ta khởi tạo các trường hợp cơ sở trong một mảng, rồi áp dụng công thức đệ quy trên mảng:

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

Cách viết này hơi chưa hợp lý vì hai lý do. Thứ nhất, nếu gọi hàm nhiều lần thì ta tính lại những giá trị đã có. Thứ hai, để tính phần tử hiện tại, ta chỉ cần hai giá trị trước đó. Vì vậy, có thể giảm bộ nhớ từ $O(n)$ xuống $O(1)$.

Ví dụ sau giải Fibonacci theo cách từ dưới lên và dùng $O(1)$ bộ nhớ:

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

Lưu ý rằng ta đã đổi hằng số từ `MAXN` thành `MAX_SAVE`, vì tổng số phần tử cần truy cập chỉ là 3. Con số này không còn tăng theo kích thước đầu vào, nên bộ nhớ theo định nghĩa là $O(1)$. Ngoài ra, ta dùng một thủ thuật phổ biến (toán tử modulo) để chỉ duy trì các giá trị cần thiết.

Đó là những điều cơ bản của quy hoạch động: đừng lặp lại công việc đã làm.

Một trong những cách để tiến bộ về quy hoạch động là nghiên cứu các ví dụ kinh điển.

## Các bài toán quy hoạch động kinh điển

| Tên | Mô tả/Ví dụ |
|---|---|
| [Ba lô 0-1](knapsack.md) | Cho $N$ vật phẩm có trọng lượng $w_i$, giá trị $v_i$ và giới hạn trọng lượng $W$. Với mỗi tập con gồm $k$ vật phẩm ($1 \le k \le N$), giá trị lớn nhất $\sum_{i=1}^{k} v_i$ là bao nhiêu nếu phải thỏa $\sum_{i=1}^{k} w_i \le W$? |
| Tổng tập con (Subset Sum) | Cho $N$ số nguyên và $T$, hãy xác định có tồn tại tập con nào có tổng bằng $T$ hay không. |
| [Dãy con tăng dài nhất (LIS)](longest_increasing_subsequence.md) | Cho một mảng gồm $N$ số nguyên. Hãy tìm LIS của mảng, tức dãy con mà mỗi phần tử lớn hơn phần tử đứng trước nó. |
| Đếm đường đi trong mảng 2D | Cho $N$ và $M$, hãy đếm số đường đi phân biệt từ $(1,1)$ đến $(N,M)$, trong đó mỗi bước đi từ $(i,j)$ đến $(i+1,j)$ hoặc $(i,j+1)$. |
| Dãy con chung dài nhất | Cho hai chuỗi $s$ và $t$. Hãy tìm độ dài chuỗi dài nhất là dãy con của cả $s$ và $t$. |
| Đường đi dài nhất trong đồ thị có hướng không chu trình (DAG) | Tìm đường đi dài nhất trong đồ thị có hướng không chu trình (DAG). |
| Dãy con đối xứng dài nhất | Tìm dãy con đối xứng dài nhất (LPS) của một chuỗi cho trước. |
| Cắt thanh (Rod Cutting) | Cho một thanh dài $n$ đơn vị và mảng số nguyên `cuts`, trong đó `cuts[i]` là vị trí cần cắt. Chi phí của một lần cắt bằng độ dài thanh bị cắt. Tổng chi phí nhỏ nhất là bao nhiêu? |
| Khoảng cách chỉnh sửa | Khoảng cách chỉnh sửa giữa hai chuỗi là số thao tác ít nhất cần thực hiện để biến chuỗi này thành chuỗi kia. Các thao tác là ["Thêm", "Xóa", "Thay thế"]. |

## Chủ đề liên quan

* [Quy hoạch động bitmask](profile-dynamics.md)
* Quy hoạch động theo chữ số
* Quy hoạch động trên cây

Tất nhiên, bí quyết quan trọng nhất vẫn là luyện tập.

## Bài tập

* [LeetCode - 1137. N-th Tribonacci Number](https://leetcode.com/problems/n-th-tribonacci-number/description/)
* [LeetCode - 118. Pascal's Triangle](https://leetcode.com/problems/pascals-triangle/description/)
* [LeetCode - 1025. Divisor Game](https://leetcode.com/problems/divisor-game/description/)
* [Codeforces - Vacations](https://codeforces.com/problemset/problem/699/C)
* [Codeforces - Hard problem](https://codeforces.com/problemset/problem/706/C)
* [Codeforces - Zuma](https://codeforces.com/problemset/problem/607/b)
* [LeetCode - 221. Maximal Square](https://leetcode.com/problems/maximal-square/description/)
* [LeetCode - 1039. Minimum Score Triangulation of Polygon](https://leetcode.com/problems/minimum-score-triangulation-of-polygon/description/)

## Các cuộc thi DP

* [Atcoder - Educational DP Contest](https://atcoder.jp/contests/dp/tasks)
* [CSES - Dynamic Programming](https://cses.fi/problemset/list/)
