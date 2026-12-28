---
tags:
  - Original
---

# Quy hoạch động chia để trị { #divide-and-conquer-dp }

Chia để trị là một kỹ thuật tối ưu trong quy hoạch động.

### Điều kiện áp dụng { #preconditions }
Một số bài toán quy hoạch động có công thức truy hồi dạng:

$$
dp(i, j) = \min_{0 \leq k \leq j} \\{ dp(i - 1, k - 1) + C(k, j) \\}
$$

trong đó $C(k, j)$ là hàm chi phí, và $dp(i, j) = 0$ khi $j \lt 0$.

Giả sử $0 \leq i \lt m$ và $0 \leq j \lt n$, và mỗi lần tính $C$ tốn $O(1)$ thời gian. Khi đó tính trực tiếp công thức truy hồi trên mất $O(m n^2)$. Có $m \times n$ trạng thái, và mỗi trạng thái có $n$ phép chuyển.

Gọi $opt(i, j)$ là giá trị $k$ làm biểu thức trên đạt nhỏ nhất. Giả sử hàm chi phí thỏa bất đẳng thức tứ giác, ta chứng minh được $opt(i, j) \leq opt(i, j + 1)$ với mọi $i, j$. Đây gọi là _điều kiện đơn điệu_. Khi đó ta áp dụng được quy hoạch động chia để trị. Với $i$ cố định, "điểm chia" tối ưu không giảm khi $j$ tăng.

Nhờ đó ta giải mọi trạng thái hiệu quả hơn. Giả sử ta đã tính $opt(i, j)$ với $i$ và $j$ cố định nào đó. Khi đó với mọi $j' < j$, ta biết $opt(i, j') \leq opt(i, j)$. Tức là khi tính $opt(i, j')$, ta không phải xét nhiều điểm chia đến thế!

Để giảm thời gian chạy, ta áp dụng ý tưởng của chia để trị. Trước tiên, tính $opt(i, n / 2)$. Sau đó, tính $opt(i, n / 4)$ khi đã biết nó nhỏ hơn hoặc bằng $opt(i, n / 2)$, và tính $opt(i, 3 n / 4)$ khi đã biết nó lớn hơn hoặc bằng $opt(i, n / 2)$. Bằng cách đệ quy, đồng thời theo dõi cận dưới và cận trên của $opt$, ta đạt thời gian chạy $O(m n \log n)$. Chi tiết cài đặt xem đoạn mã bên dưới.

Để chứng minh độ phức tạp của phần chia để trị, trước hết lưu ý rằng đệ quy có $O(\log{n})$ tầng. Ta khẳng định mỗi tầng thực hiện $O(n)$ bước. Gọi tổng độ dài các đoạn $\text{opt}$ (ký hiệu là $optl$ và $optr$ trong mã) ở tầng thứ $k$ là $S_k$, và để ý rằng mỗi khi một đoạn ở tầng $k$ có độ dài $x$ bị chia, (các) đoạn thu được có tổng độ dài không quá $x + 1$. Hơn nữa, ở tầng $k$ có nhiều nhất $2^k$ lần chia, nên $S_{k + 1} \leq S_k + 2^k$. Áp dụng cận này theo quy nạp với $S_0 = n$, ta được với mỗi tầng $k$,

$$
S_k < n + 2^k \in O(n).
$$

Vậy mỗi lần chia để trị có độ phức tạp $O(n\log{n})$, và toàn bộ phần tính DP có độ phức tạp $O(mn\log{n})$.

## Cài đặt tổng quát { #generic-implementation }

Tuy cài đặt thay đổi tùy bài toán, dưới đây là một khung mẫu khá tổng quát.
Hàm `compute` tính một hàng $i$ các trạng thái `dp_cur`, khi đã có hàng $i-1$ trước đó là `dp_before`.
Nó phải được gọi bằng `compute(0, n-1, 0, n-1)`. Hàm `solve` tính `m` hàng rồi trả về kết quả.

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

### Những điều cần lưu ý { #things-to-look-out-for }

Khó khăn lớn nhất với các bài quy hoạch động chia để trị là chứng minh tính đơn điệu của $opt$. Một trường hợp đặc biệt mà tính chất này đúng là khi hàm chi phí thỏa bất đẳng thức tứ giác, tức $C(a, c) + C(b, d) \leq C(a, d) + C(b, c)$ với mọi $a \leq b \leq c \leq d$. Nhiều bài quy hoạch động chia để trị cũng giải được bằng kỹ thuật bao lồi (Convex Hull trick) và ngược lại. Nên biết và hiểu cả hai!

## Bài tập luyện tập { #practice-problems }
- [AtCoder - Yakiniku Restaurants](https://atcoder.jp/contests/arc067/tasks/arc067_d)
- [CodeForces - Ciel and Gondolas](https://codeforces.com/contest/321/problem/E) (Cẩn thận với I/O!)
- [CodeForces - Levels And Regions](https://codeforces.com/problemset/problem/673/E)
- [CodeForces - Partition Game](https://codeforces.com/contest/1527/problem/E)
- [CodeForces - The Bakery](https://codeforces.com/problemset/problem/834/D)
- [CodeForces - Yet Another Minimization Problem](https://codeforces.com/contest/868/problem/F)
- [Codechef - CHEFAOR](https://www.codechef.com/problems/CHEFAOR)
- [CodeForces - GUARDS](https://codeforces.com/gym/103536/problem/A) (Đây đúng là bài toán trong bài viết này.)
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



## Tài liệu tham khảo { #references }
- [Quora Answer by Michael Levin](https://www.quora.com/What-is-divide-and-conquer-optimization-in-dynamic-programming)
- [Video Tutorial by "Sothe" the Algorithm Wolf](https://www.youtube.com/watch?v=wLXEWuDWnzI)
