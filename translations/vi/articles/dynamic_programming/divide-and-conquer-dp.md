---
tags:
  - Original
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/dynamic_programming/divide-and-conquer-dp.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Quy hoạch động chia để trị

Chia để trị là một kỹ thuật tối ưu hóa quy hoạch động.

### Điều kiện áp dụng

Một số bài toán quy hoạch động có công thức truy hồi dạng:

$$
dp(i, j) = \min_{0 \leq k \leq j} \\{ dp(i - 1, k - 1) + C(k, j) \\}
$$

trong đó $C(k,j)$ là hàm chi phí và $dp(i,j)=0$ khi $j<0$.

Giả sử $0 \leq i<m$ và $0 \leq j<n$, đồng thời tính $C$ tốn $O(1)$. Khi đó, tính trực tiếp công thức truy hồi trên tốn $O(mn^2)$. Có $m \times n$ trạng thái và mỗi trạng thái có $n$ phép chuyển.

Gọi $opt(i,j)$ là giá trị $k$ làm biểu thức trên đạt cực tiểu. Nếu hàm chi phí thỏa bất đẳng thức tứ giác, ta có thể chứng minh rằng $opt(i,j) \leq opt(i,j+1)$ với mọi $i,j$. Đây gọi là **điều kiện đơn điệu**. Khi đó, ta có thể áp dụng quy hoạch động chia để trị: “điểm chia” tối ưu với $i$ cố định sẽ tăng khi $j$ tăng.

Nhờ vậy, ta có thể tính mọi trạng thái hiệu quả hơn. Giả sử ta tính $opt(i,j)$ với $i,j$ cố định. Khi đó, với mọi $j'<j$, ta biết $opt(i,j') \leq opt(i,j)$. Điều này có nghĩa là khi tính $opt(i,j')$, ta không cần xét nhiều điểm chia như trước.

Để giảm thời gian chạy, ta áp dụng ý tưởng chia để trị. Trước tiên, tính $opt(i,n/2)$. Tiếp theo, tính $opt(i,n/4)$, biết rằng giá trị này không lớn hơn $opt(i,n/2)$; rồi tính $opt(i,3n/4)$, biết rằng nó không nhỏ hơn $opt(i,n/2)$. Theo dõi đệ quy cận dưới và cận trên của $opt$, ta đạt thời gian chạy $O(mn\log n)$. Xem mã bên dưới để biết chi tiết cài đặt.

Để chứng minh độ phức tạp, trước hết lưu ý rằng đệ quy có $O(\log n)$ tầng. Ta chứng minh mỗi tầng thực hiện $O(n)$ bước. Gọi tổng độ dài các khoảng của $\text{opt}$ (được ký hiệu `optl` và `optr` trong mã) ở tầng thứ $k$ là $S_k$. Khi chia một khoảng độ dài $x$ ở tầng $k$, tổng độ dài các khoảng kết quả không vượt quá $x+1$. Hơn nữa, ở tầng $k$ có nhiều nhất $2^k$ phép chia, nên $S_{k+1} \leq S_k + 2^k$. Áp dụng quy nạp với $S_0=n$, ta có ở mỗi tầng $k$:

$$
S_k < n + 2^k \in O(n).
$$

Do đó, mỗi lần áp dụng chia để trị tốn $O(n\log n)$, còn toàn bộ phép tính quy hoạch động tốn $O(mn\log n)$.

## Cài đặt tổng quát

Mặc dù cách cài đặt cụ thể tùy bài toán, dưới đây là một mẫu khá tổng quát. Hàm `compute` tính một hàng $i$ của các trạng thái `dp_cur`, dựa trên hàng trước đó $i-1$ trong `dp_before`. Hàm cần được gọi với `compute(0, n-1, 0, n-1)`. Hàm `solve` tính $m$ hàng và trả về kết quả.

```{.cpp file=divide_and_conquer_dp}
int m, n;
vector<long long> dp_before, dp_cur;

long long C(int i, int j);

// compute dp_cur[l], ... dp_cur[r] (inclusive)
void compute(int l, int r, int optl, int optr) {
    if (l > r)
        return;

    int mid = (l + r) >> 1;
    pair<long long, int> best = {LLONG_MAX, -1};

    for (int k = optl; k <= min(mid, optr); k++) {
        best = min(best, {(k ? dp_before[k - 1] : 0) + C(k, mid), k});
    }

    dp_cur[mid] = best.first;
    int opt = best.second;

    compute(l, mid - 1, optl, opt);
    compute(mid + 1, r, opt, optr);
}

long long solve() {
    dp_before.assign(n,0);
    dp_cur.assign(n,0);

    for (int i = 0; i < n; i++)
        dp_before[i] = C(0, i);

    for (int i = 1; i < m; i++) {
        compute(0, n - 1, 0, n - 1);
        dp_before = dp_cur;
    }

    return dp_before[n - 1];
}
```

### Những điểm cần lưu ý

Khó khăn lớn nhất trong các bài quy hoạch động chia để trị là chứng minh tính đơn điệu của $opt$. Một trường hợp đặc biệt bảo đảm tính chất này là khi hàm chi phí thỏa bất đẳng thức tứ giác, tức là $C(a,c)+C(b,d)\leq C(a,d)+C(b,c)$ với mọi $a\leq b\leq c\leq d$.

Nhiều bài quy hoạch động chia để trị cũng có thể giải bằng thủ thuật Convex Hull hoặc ngược lại. Vì vậy, nên tìm hiểu và nắm vững cả hai kỹ thuật!

## Bài tập

- [AtCoder - Yakiniku Restaurants](https://atcoder.jp/contests/arc067/tasks/arc067_d)
- [CodeForces - Ciel and Gondolas](https://codeforces.com/contest/321/problem/E) (Cẩn thận với nhập/xuất!)
- [CodeForces - Levels And Regions](https://codeforces.com/problemset/problem/673/E)
- [CodeForces - Partition Game](https://codeforces.com/contest/1527/problem/E)
- [CodeForces - The Bakery](https://codeforces.com/problemset/problem/834/D)
- [CodeForces - Yet Another Minimization Problem](https://codeforces.com/contest/868/problem/F)
- [Codechef - CHEFAOR](https://www.codechef.com/problems/CHEFAOR)
- [CodeForces - GUARDS](https://codeforces.com/gym/103536/problem/A) (Đây chính là bài toán được trình bày trong bài viết.)
- [Hackerrank - Guardians of the Lunatics](https://www.hackerrank.com/contests/ioi-2014-practice-contest-2/challenges/guardians-lunatics-ioi14)
- [Hackerrank - Mining](https://www.hackerrank.com/contests/world-codesprint-5/challenges/mining)
- [Kattis - Money (ACM ICPC World Finals 2017)](https://open.kattis.com/problems/money)
- [SPOJ - ADAMOLD](https://www.spoj.com/problems/ADAMOLD/)
- [SPOJ - LARMY](https://www.spoj.com/problems/LARMY/)
- [SPOJ - NKLEAVES](https://www.spoj.com/problems/NKLEAVES/)
- [Timus - Bicolored Horses](https://acm.timus.ru/problem.aspx?space=1&num=1167)
- [USACO - Circular Barn](https://usaco.org/index.php?page=viewproblem2&cpid=626)
- [UVA - Arranging Heaps](https://onlinejudge.org/external/125/12524.pdf)
- [UVA - Naming Babies](https://onlinejudge.org/external/125/12594.pdf)

## Tài liệu tham khảo

- [Câu trả lời trên Quora của Michael Levin](https://www.quora.com/What-is-divide-and-conquer-optimization-in-dynamic-programming)
- [Video hướng dẫn của “Sothe” the Algorithm Wolf](https://www.youtube.com/watch?v=wLXEWuDWnzI)
