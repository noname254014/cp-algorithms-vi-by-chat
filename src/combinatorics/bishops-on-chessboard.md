---
tags:
  - Translated
e_maxx_link: bishops_arrangement
---

# Đặt quân tượng trên bàn cờ { #placing-bishops-on-a-chessboard }

Tìm số cách đặt $K$ quân tượng lên bàn cờ $N \times N$ sao cho không có hai quân tượng nào ăn nhau.

## Thuật toán { #algorithm }

Bài toán này giải được bằng quy hoạch động.

Ta đánh số các đường chéo của bàn cờ như sau: đường chéo đen có chỉ số lẻ, đường chéo trắng có chỉ số chẵn, và các đường chéo được đánh số theo thứ tự không giảm của số ô trên chúng. Dưới đây là ví dụ cho bàn cờ $5 \times 5$.

$$\begin{matrix}
\bf{1} & 2 & \bf{5} & 6 & \bf{9} \\\
2 & \bf{5} & 6 & \bf{9} & 8 \\\
\bf{5} & 6 & \bf{9} & 8 & \bf{7} \\\
6 & \bf{9} & 8 & \bf{7} & 4 \\\
\bf{9} & 8 & \bf{7} & 4 & \bf{3} \\\
\end{matrix}$$

Gọi `D[i][j]` là số cách đặt `j` quân tượng trên các đường chéo có chỉ số không quá `i` và cùng màu với đường chéo `i`.
Khi đó `i = 1...2N-1` và `j = 0...K`.

Ta có thể tính `D[i][j]` chỉ bằng các giá trị của `D[i-2]` (ta trừ 2 vì chỉ xét các đường chéo cùng màu với $i$).
Có hai cách để thu được `D[i][j]`.
Hoặc ta đặt tất cả `j` quân tượng trên các đường chéo trước đó: có `D[i-2][j]` cách làm việc này.
Hoặc ta đặt một quân tượng trên đường chéo `i` và `j-1` quân tượng trên các đường chéo trước đó.
Số cách làm việc này bằng số ô trên đường chéo `i` trừ đi `j-1`, vì mỗi quân trong `j-1` quân tượng đặt trên các đường chéo trước sẽ khống chế một ô trên đường chéo hiện tại.
Số ô trên đường chéo `i` có thể tính như sau:

```cpp
int squares (int i) {
    if (i & 1)
        return i / 4 * 2 + 1;
    else
        return (i - 1) / 4 * 2 + 2;
}
```

<!-- vi:them -->
> **Ghi chú của người dịch:** Ở trên, "số cách" khi đặt quân trên đường chéo `i` là số cách ứng với mỗi cách đặt `j-1` quân trước đó. Tổng số cách của trường hợp này là tích của nó với `D[i-2][j-1]`, đúng như trong mã cài đặt bên dưới.
<!-- /vi:them -->

Trường hợp cơ sở rất đơn giản: `D[i][0] = 1`, `D[1][1] = 1`.

Khi đã tính được mọi giá trị `D[i][j]`, đáp số được tính như sau:
xét mọi số lượng quân tượng có thể đặt trên các đường chéo đen `i=0...K`, tương ứng là `K-i` quân tượng trên các đường chéo trắng.
Các quân tượng đặt trên đường chéo đen và đường chéo trắng không bao giờ ăn nhau, nên có thể đặt chúng độc lập với nhau.
Chỉ số của đường chéo đen cuối cùng là `2N-1`, của đường chéo trắng cuối cùng là `2N-2`.
Với mỗi `i`, ta cộng `D[2N-1][i] * D[2N-2][K-i]` vào đáp số.

## Cài đặt { #implementation }

<!-- vi:them -->
> **Ghi chú của người dịch:** Khi $K = 0$, mỗi hàng của `D` chỉ có một phần tử nên dòng `D[1][1] = 1;` ghi ra ngoài mảng. Cần xử lý riêng trường hợp này (đáp số là 1).
<!-- /vi:them -->

```cpp
int bishop_placements(int N, int K)
{
    if (K > 2 * N - 1)
        return 0;

    vector<vector<int>> D(N * 2, vector<int>(K + 1));
    for (int i = 0; i < N * 2; ++i)
        D[i][0] = 1;
    D[1][1] = 1;
    for (int i = 2; i < N * 2; ++i)
        for (int j = 1; j <= K; ++j)
            D[i][j] = D[i-2][j] + D[i-2][j-1] * (squares(i) - j + 1);

    int ans = 0;
    for (int i = 0; i <= K; ++i)
        ans += D[N*2-1][i] * D[N*2-2][K-i];
    return ans;
}
```
