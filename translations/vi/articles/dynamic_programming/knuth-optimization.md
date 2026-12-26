---
tags:
  - Original
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/dynamic_programming/knuth-optimization.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Tối ưu hóa Knuth

Tối ưu hóa Knuth, còn gọi là Knuth-Yao Speedup, là một trường hợp đặc biệt của quy hoạch động trên khoảng, có thể giảm hệ số thời gian tuyến tính, từ $O(n^3)$ của quy hoạch động miền thông thường xuống $O(n^2)$.

## Điều kiện

Tối ưu hóa này áp dụng cho các chuyển trạng thái có dạng

$$dp(i, j) = \min_{i \leq k < j} [ dp(i, k) + dp(k+1, j) + C(i, j) ].$$

Tương tự như [quy hoạch động chia để trị](./divide-and-conquer-dp.md), đặt $opt(i, j)$ là giá trị lớn nhất của $k$ làm tối thiểu hóa biểu thức trong chuyển trạng thái ($opt$ được gọi là "điểm chia tối ưu" trong bài viết này). Tối ưu hóa yêu cầu điều sau:

$$opt(i, j-1) \leq opt(i, j) \leq opt(i+1, j).$$

Ta có thể chứng minh nó đúng khi hàm chi phí $C$ thỏa mãn các điều kiện sau với $a \leq b \leq c \leq d$:

1. $C(b, c) \leq C(a, d)$;

2. $C(a, c) + C(b, d) \leq C(a, d) + C(b, c)$ (bất đẳng thức hình tứ giác [QI]).

Kết quả này sẽ được chứng minh ở phần dưới.

## Thuật toán

Ta xử lý các trạng thái DP theo cách mà $dp(i, j-1)$ và $dp(i+1, j)$ được tính trước $dp(i, j)$, đồng thời cũng tính $opt(i, j-1)$ và $opt(i+1, j)$. Khi đó, để tính $opt(i, j)$, thay vì thử mọi $k$ từ $i$ đến $j-1$, ta chỉ cần thử từ $opt(i, j-1)$ đến $opt(i+1, j)$. Để xử lý các cặp $(i,j)$ theo thứ tự này, chỉ cần dùng hai vòng lặp lồng nhau với $i$ chạy từ cực đại xuống cực tiểu và $j$ chạy từ $i+1$ đến cực đại.

### Cài đặt tổng quát

Mặc dù cách triển khai có thể khác nhau, đây là một ví dụ khá tổng quát. Cấu trúc mã gần như giống hệt với quy hoạch động trên dãy con.

```cpp
int solve() {
    int N;
    ... // đọc N và dữ liệu đầu vào
    int dp[N][N], opt[N][N];

    auto C = [&](int i, int j) {
        ... // Triển khai hàm chi phí C.
    };

    for (int i = 0; i < N; i++) {
        opt[i][i] = i;
        ... // Khởi tạo dp[i][i] theo bài toán
    }

    for (int i = N-2; i >= 0; i--) {
        for (int j = i+1; j < N; j++) {
            int mn = INT_MAX;
            int cost = C(i, j);
            for (int k = opt[i][j-1]; k <= min(j-1, opt[i+1][j]); k++) {
                if (mn >= dp[i][k] + dp[k+1][j] + cost) {
                    opt[i][j] = k; 
                    mn = dp[i][k] + dp[k+1][j] + cost; 
                }
            }
            dp[i][j] = mn; 
        }
    }

    return dp[0][N-1];
}
```

### Độ phức tạp

Một ước lượng độ phức tạp của thuật toán có thể viết thành tổng sau:

$$
\sum\limits_{i=1}^N \sum\limits_{j=i+1}^N [opt(i+1,j)-opt(i,j-1)] =
\sum\limits_{i=1}^N \sum\limits_{j=i}^{N-1} [opt(i+1,j+1)-opt(i,j)].
$$

Như bạn thấy, hầu hết các số hạng trong biểu thức này triệt tiêu lẫn nhau, chỉ còn các hạng tử dương ở $j=N-1$ và âm ở $i=1$. Vì vậy, cả tổng có thể ước lượng là

$$
\sum\limits_{k=1}^N[opt(k,N)-opt(1,k)] = O(n^2),
$$

thay vì $O(n^3)$ như khi ta dùng quy hoạch động trên dãy thông thường.

### Trong thực tế

Ứng dụng phổ biến nhất của tối ưu hóa Knuth là trong quy hoạch động trên khoảng, với phép chuyển đã cho. Khó khăn duy nhất là chứng minh hàm chi phí thỏa mãn các điều kiện đã nêu. Trường hợp đơn giản nhất là khi hàm chi phí $C(i, j)$ chỉ là tổng các phần tử của mảng con $S[i, i+1, ..., j]$ cho trước (tùy theo bài toán). Tuy nhiên, đôi khi chúng có thể phức tạp hơn.

Lưu ý rằng ngoài các điều kiện trên mối chuyển DP và hàm chi phí, chìa khóa của tối ưu hóa này là bất đẳng thức về điểm chia tối ưu. Trong nhiều bài toán, chẳng hạn như bài toán cây tìm kiếm nhị phân tối ưu (đây là bài toán gốc mà tối ưu hóa này được phát triển), các phép chuyển và hàm chi phí sẽ ít rõ ràng hơn, nhưng ta vẫn có thể chứng minh $opt(i, j-1) \leq opt(i, j) \leq opt(i+1, j)$, từ đó sử dụng tối ưu hóa này.

## Chứng minh tính đúng đắn

Để chứng minh tính đúng đắn của thuật toán theo các điều kiện của $C(i,j)$, ta chỉ cần chứng minh rằng

$$
opt(i, j-1) \leq opt(i, j) \leq opt(i+1, j)
$$

khi các điều kiện đã cho đúng.

!!! lemma "Bổ đề"
    $dp(i, j)$ cũng thỏa mãn bất đẳng thức hình tứ giác, nếu các điều kiện bài toán được thỏa mãn.

??? hint "Chứng minh"
    Chứng minh cho bổ đề này dựa trên quy nạp mạnh. Nó được sao chép từ bài báo <a href="https://dl.acm.org/doi/pdf/10.1145/800141.804691">Efficient Dynamic Programming Using Quadrangle Inequalities</a>, do F. Frances Yao viết, người đã giới thiệu Knuth-Yao Speedup (khẳng định này là Lemma 2.1 trong bài báo). Ý tưởng là quy nạp theo độ dài $l = d - a$. Trường hợp $l = 1$ là hiển nhiên. Với $l > 1$, xét 2 trường hợp:

    1. $b = c$
    Bất đẳng thức rút gọn thành $dp(a, b) + dp(b, d) \leq dp(a, d)$ (giả sử $dp(i, i) = 0$ với mọi $i$, điều này đúng đối với mọi bài toán dùng tối ưu hóa này). Gọi $opt(a,d) = z$.

        - Nếu $z < b$, hãy lưu ý rằng
        
            $$
            dp(a, b) \leq dp_{z}(a, b) = dp(a, z) + dp(z+1, b) + C(a, b). 
            $$
        
        Vậy,
        
            $$
            dp(a, b) + dp(b, d) \leq dp(a, z) + dp(z+1, b) + dp(b, d) + C(a, b)
            $$
        
        Từ giả thiết quy nạp, $dp(z+1, b) + dp(b, d) \leq dp(z+1, d)$. Ngoài ra, có $C(a, b) \leq C(a, d)$. Kết hợp hai điều này với bất đẳng thức trên, ta thu được kết quả cần chứng minh.

        - Nếu $z \geq b$, trường hợp này đối xứng với trường hợp trước.

    2. $b < c$
    Gọi $opt(b, c) = z$ và $opt(a, d) = y$.
    
        - Nếu $z \leq y$, ta có
        
            $$
            dp(a, c) + dp(b, d) \leq dp_{z}(a, c) + dp_{y}(b, d)
            $$
        
            trong đó
        
            $$
            dp_{z}(a, c) + dp_{y}(b, d) = C(a, c) + C(b, d) + dp(a, z) + dp(z+1, c) + dp(b, y) + dp(y+1, d).
            $$
        
            Dùng QI trên $C$ và trên trạng thái $dp$ cho các chỉ số $z+1 \leq y+1 \leq c \leq d$ (từ giả thiết quy nạp) sẽ thu được kết quả cần chứng minh.
        
        - Nếu $z > y$, chứng minh của trường hợp này đối xứng với trường hợp trước.

    Điều này chứng minh xong bổ đề.

Cuối cùng, xét thiết lập sau. Ta có 2 chỉ số $i \leq p \leq q < j$. Đặt $dp_{k} = C(i, j) + dp(i, k) + dp(k+1, j)$.

Giả sử ta chứng minh được

$$
dp_{p}(i, j-1) \geq dp_{q}(i, j-1) \implies dp_{p}(i, j) \geq dp_{q}(i, j).
$$

Đặt $q = opt(i, j-1)$, theo định nghĩa $dp_{p}(i, j-1) \geq dp_{q}(i, j-1)$. Do đó, áp dụng bất đẳng thức cho mọi $i \leq p \leq q$, ta suy ra $opt(i, j)$ ít nhất cũng lớn bằng $opt(i, j-1)$, chứng minh nửa đầu của bất đẳng thức.

Tương tự, bằng cách dùng QI cho một số chỉ số $p+1 \leq q+1 \leq j-1 \leq j$, ta có thể chứng minh nửa còn lại $opt(i, j) \leq opt(i+1, j)$.

Điều này hoàn tất chứng minh.

## Bài tập thực hành
- [UVA - Cutting Sticks](https://onlinejudge.org/external/100/10003.pdf)
- [UVA - Prefix Codes](https://onlinejudge.org/external/120/12057.pdf)
- [SPOJ - Breaking String](https://www.spoj.com/problems/BRKSTRNG/)
- [UVA - Optimal Binary Search Tree](https://onlinejudge.org/external/103/10304.pdf)

## Tài liệu tham khảo
- [Bài viết trên GeeksforGeeks](https://www.geeksforgeeks.org/knuths-optimization-in-dynamic-programming/)
- [Tài liệu về tối ưu hóa DP](https://home.cse.ust.hk/~golin/COMP57)
