---
tags:
  - Original
---

# Tối ưu Knuth { #knuths-optimization }

Tối ưu Knuth, còn gọi là kỹ thuật tăng tốc Knuth-Yao, là một trường hợp đặc biệt của quy hoạch động trên đoạn, giúp giảm độ phức tạp thời gian của lời giải đi một thừa số tuyến tính, từ $O(n^3)$ của quy hoạch động trên đoạn thông thường xuống $O(n^2)$.

## Điều kiện { #conditions }

Kỹ thuật này áp dụng cho các phép chuyển có dạng

$$dp(i, j) = \min_{i \leq k < j} [ dp(i, k) + dp(k+1, j) + C(i, j) ].$$

Tương tự [quy hoạch động chia để trị](./divide-and-conquer-dp.md), gọi $opt(i, j)$ là giá trị $k$ lớn nhất làm biểu thức trong phép chuyển đạt nhỏ nhất (trong phần còn lại của bài, $opt$ được gọi là "điểm chia tối ưu"). Tối ưu này đòi hỏi điều sau đúng:

$$opt(i, j-1) \leq opt(i, j) \leq opt(i+1, j).$$

Ta chứng minh được điều đó đúng khi hàm chi phí $C$ thỏa các điều kiện sau với $a \leq b \leq c \leq d$:

1. $C(b, c) \leq C(a, d)$;

2. $C(a, c) + C(b, d) \leq C(a, d) + C(b, c)$ (bất đẳng thức tứ giác [QI]).

Kết quả này được chứng minh ở phần sau.

## Thuật toán { #algorithm }

Ta xử lý các trạng thái dp theo thứ tự sao cho $dp(i, j-1)$ và $dp(i+1, j)$ được tính trước $dp(i, j)$, và khi làm vậy ta cũng tính được $opt(i, j-1)$ và $opt(i+1, j)$. Khi đó để tính $opt(i, j)$, thay vì thử các giá trị $k$ từ $i$ đến $j-1$, ta chỉ cần thử từ $opt(i, j-1)$ đến $opt(i+1, j)$. Để xử lý các cặp $(i,j)$ theo thứ tự này, chỉ cần dùng các vòng for lồng nhau, trong đó $i$ đi từ giá trị lớn nhất xuống nhỏ nhất và $j$ đi từ $i+1$ đến giá trị lớn nhất.

### Cài đặt tổng quát { #generic-implementation }

Tuy cách cài đặt có thể khác nhau, dưới đây là một ví dụ khá tổng quát. Cấu trúc mã gần như giống hệt quy hoạch động trên đoạn.

```{.cpp file=knuth_optimization}

int solve() {
    int N;
    ... // read N and input
    int dp[N][N], opt[N][N];

    auto C = [&](int i, int j) {
        ... // Implement cost function C.
    };

    for (int i = 0; i < N; i++) {
        opt[i][i] = i;
        ... // Initialize dp[i][i] according to the problem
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

### Độ phức tạp { #complexity }

Có thể ước lượng độ phức tạp của thuật toán bằng tổng sau:

$$
\sum\limits_{i=1}^N \sum\limits_{j=i+1}^N [opt(i+1,j)-opt(i,j-1)] =
\sum\limits_{i=1}^N \sum\limits_{j=i}^{N-1} [opt(i+1,j+1)-opt(i,j)].
$$

Như bạn thấy, phần lớn các số hạng trong biểu thức này triệt tiêu lẫn nhau, trừ các số hạng dương với $j=N-1$ và các số hạng âm với $i=1$. Do đó, cả tổng có thể được ước lượng là

$$
\sum\limits_{k=1}^N[opt(k,N)-opt(1,k)] = O(n^2),
$$

thay vì $O(n^3)$ như khi dùng quy hoạch động trên đoạn thông thường.

### Áp dụng trong thực tế { #on-practice }

Ứng dụng phổ biến nhất của tối ưu Knuth là trong quy hoạch động trên đoạn với phép chuyển đã cho. Cái khó duy nhất là chứng minh hàm chi phí thỏa các điều kiện đã nêu. Trường hợp đơn giản nhất là khi hàm chi phí $C(i, j)$ chỉ là tổng các phần tử của đoạn con $S[i, i+1, ..., j]$ của một mảng nào đó (tùy bài toán). Tuy nhiên, đôi khi hàm chi phí có thể phức tạp hơn.

Lưu ý rằng, hơn cả các điều kiện đối với phép chuyển và hàm chi phí, chìa khóa của tối ưu này là bất đẳng thức về điểm chia tối ưu. Ở một số bài, chẳng hạn bài toán cây tìm kiếm nhị phân tối ưu (cũng chính là bài toán gốc mà tối ưu này được phát triển để giải), phép chuyển và hàm chi phí sẽ khó thấy hơn, nhưng ta vẫn chứng minh được $opt(i, j-1) \leq opt(i, j) \leq opt(i+1, j)$, và nhờ đó dùng được tối ưu này.


### Chứng minh tính đúng đắn { #proof-of-correctness }

Để chứng minh tính đúng đắn của thuật toán theo các điều kiện trên $C(i,j)$, chỉ cần chứng minh rằng

$$
opt(i, j-1) \leq opt(i, j) \leq opt(i+1, j)
$$

khi các điều kiện đã cho được thỏa mãn.

!!! lemma "Bổ đề"
    $dp(i, j)$ cũng thỏa bất đẳng thức tứ giác, khi các điều kiện của bài toán được thỏa mãn.

??? hint "Chứng minh"
    Chứng minh bổ đề này dùng quy nạp mạnh. Nó được lấy từ bài báo <a href="https://dl.acm.org/doi/pdf/10.1145/800141.804691">Efficient Dynamic Programming Using Quadrangle Inequalities</a> của F. Frances Yao, bài báo đã giới thiệu kỹ thuật tăng tốc Knuth-Yao (khẳng định này chính là Bổ đề 2.1 trong bài báo). Ý tưởng là quy nạp theo độ dài $l = d - a$. Trường hợp $l = 1$ là hiển nhiên. Với $l > 1$, xét 2 trường hợp:

    1. $b = c$  
    Bất đẳng thức trở thành $dp(a, b) + dp(b, d) \leq dp(a, d)$ (ở đây giả sử $dp(i, i) = 0$ với mọi $i$, điều này đúng với mọi bài toán dùng tối ưu này). Đặt $opt(a,d) = z$.

        - Nếu $z < b$,  
        Để ý rằng
        
            $$
            dp(a, b) \leq dp_{z}(a, b) = dp(a, z) + dp(z+1, b) + C(a, b).
            $$
            
            Do đó,  
            
            $$
            dp(a, b) + dp(b, d) \leq dp(a, z) + dp(z+1, b) + dp(b, d) + C(a, b)
            $$

            Theo giả thiết quy nạp, $dp(z+1, b) + dp(b, d) \leq dp(z+1, d)$. Ngoài ra, đề bài cho $C(a, b) \leq C(a, d)$. Kết hợp 2 điều này với bất đẳng thức trên, ta được kết quả cần chứng minh.

        - Nếu $z \geq b$, chứng minh trường hợp này đối xứng với trường hợp trước.

    2. $b < c$  
    Đặt $opt(b, c) = z$ và $opt(a, d) = y$.

    <!-- vi:them -->
    > **Ghi chú của người dịch:** Bản gốc gán ngược hai ký hiệu này. Để lập luận dưới đây đúng, cần đặt $opt(a, d) = z$ và $opt(b, c) = y$ (giống trường hợp $b = c$ ở trên).
    <!-- /vi:them -->
        
        - Nếu $z \leq y$,  
        
            $$
            dp(a, c) + dp(b, d) \leq dp_{z}(a, c) + dp_{y}(b, d)
            $$

            trong đó

            $$
            dp_{z}(a, c) + dp_{y}(b, d) = C(a, c) + C(b, d) + dp(a, z) + dp(z+1, c) + dp(b, y) + dp(y+1, d).
            $$

            Dùng QI cho $C$ và cho trạng thái dp với các chỉ số $z+1 \leq y+1 \leq c \leq d$ (theo giả thiết quy nạp), ta được kết quả cần chứng minh.
        
        - Nếu $z > y$, chứng minh trường hợp này đối xứng với trường hợp trước.

    Bổ đề đã được chứng minh.

Bây giờ xét tình huống sau. Ta có 2 chỉ số $i \leq p \leq q < j$. Đặt $dp_{k} = C(i, j) + dp(i, k) + dp(k+1, j)$.

Giả sử ta chứng minh được rằng

$$
dp_{p}(i, j-1) \geq dp_{q}(i, j-1) \implies dp_{p}(i, j) \geq dp_{q}(i, j).
$$

Đặt $q = opt(i, j-1)$, theo định nghĩa ta có $dp_{p}(i, j-1) \geq dp_{q}(i, j-1)$. Do đó, áp dụng bất đẳng thức trên cho mọi $i \leq p \leq q$, ta suy ra $opt(i, j)$ lớn hơn hoặc bằng $opt(i, j-1)$, tức là chứng minh được nửa đầu của bất đẳng thức.

Bây giờ, dùng QI cho các chỉ số $p+1 \leq q+1 \leq j-1 \leq j$, ta được

$$\begin{align}
&dp(p+1, j-1) + dp(q+1, j) ≤ dp(q+1, j-1) + dp(p+1, j) \\
\implies& (dp(i, p) + dp(p+1, j-1) + C(i, j-1)) + (dp(i, q) + dp(q+1, j) + C(i, j)) \\  
\leq& (dp(i, q) + dp(q+1, j-1) + C(i, j-1)) + (dp(i, p) + dp(p+1, j) + C(i, j)) \\  
\implies& dp_{p}(i, j-1) + dp_{q}(i, j) ≤ dp_{p}(i, j) + dp_{q}(i, j-1) \\
\implies& dp_{p}(i, j-1) - dp_{q}(i, j-1) ≤ dp_{p}(i, j) - dp_{q}(i, j) \\
\end{align}$$

Cuối cùng,

$$\begin{align}
&dp_{p}(i, j-1) \geq dp_{q}(i, j-1) \\
&\implies 0 \leq dp_{p}(i, j-1) - dp_{q}(i, j-1) \leq dp_{p}(i, j) - dp_{q}(i, j) \\
&\implies dp_{p}(i, j) \geq dp_{q}(i, j)
\end{align}$$  

Như vậy ta đã chứng minh phần đầu của bất đẳng thức, tức $opt(i, j-1) \leq opt(i, j)$. Phần thứ hai $opt(i, j) \leq opt(i+1, j)$ chứng minh được bằng cùng ý tưởng, bắt đầu từ bất đẳng thức
$dp(i, p) + dp(i+1, q) ≤ dp(i+1, p) + dp(i, q)$.

Chứng minh hoàn tất.

## Bài tập luyện tập { #practice-problems }
- [UVA - Cutting Sticks](https://onlinejudge.org/external/100/10003.pdf)
- [UVA - Prefix Codes](https://onlinejudge.org/external/120/12057.pdf)
- [SPOJ - Breaking String](https://www.spoj.com/problems/BRKSTRNG/)
- [UVA - Optimal Binary Search Tree](https://onlinejudge.org/external/103/10304.pdf)


## Tài liệu tham khảo { #references }
- [Geeksforgeeks Article](https://www.geeksforgeeks.org/knuths-optimization-in-dynamic-programming/)
- [Doc on DP Speedups](https://home.cse.ust.hk/~golin/COMP572/Notes/DP_speedup.pdf)
- [Efficient Dynamic Programming Using Quadrangle Inequalities](https://dl.acm.org/doi/pdf/10.1145/800141.804691)