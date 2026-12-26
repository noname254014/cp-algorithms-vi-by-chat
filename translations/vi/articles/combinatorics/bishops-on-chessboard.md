---
tags:
  - Translated
e_maxx_link: bishops_arrangement
---

> **B?n d?ch:** [B?i g?c](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/combinatorics/bishops-on-chessboard.md); gi?y ph?p [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Đặt quân Tượng trên bàn cờ
Tìm số cách đặt quân tượng $K$ trên bàn cờ $N \times N$ sao cho không có hai quân tượng nào tấn công lẫn nhau.
Thuật toán ## 
Vấn đề này có thể được giải quyết bằng cách sử dụng quy hoạch động.
Hãy liệt kê các đường chéo của bàn cờ như sau: các đường chéo màu đen có chỉ số lẻ, các đường chéo màu trắng có chỉ số chẵn và các đường chéo được đánh số theo thứ tự không giảm theo số ô vuông trong đó. Dưới đây là ví dụ về bàn cờ $5 \times 5$.
$$\begin{matrix}
\bf{1} & 2 & \bf{5} & 6 & \bf{9} \\\
2 & \bf{5} & 6 & \bf{9} & 8 \\\
\bf{5} & 6 & \bf{9} & 8 & \bf{7} \\\
6 & \bf{9} & 8 & \bf{7} & 4 \\\
\bf{9} & 8 & \bf{7} & 4 & \bf{3} \\\
\end{matrix}$$

Gọi `D[i][j]` là số cách đặt quân tượng `j` trên các đường chéo có chỉ số lên đến `i` có cùng màu với đường chéo `i`.
Sau đó là `i = 1...2N-1` và `j = 0...K`.
Chúng ta có thể tính `D[i][j]` chỉ bằng cách sử dụng các giá trị của `D[i-2]` (chúng ta trừ 2 vì chúng ta chỉ xem xét các đường chéo có cùng màu với $i$).
Có hai cách để có được `D[i][j]`.
Hoặc chúng ta đặt tất cả các quân tượng `j` trên các đường chéo trước đó: sau đó có các cách `D[i-2][j]` để đạt được điều này.
Hoặc chúng ta đặt một quân tượng trên các quân tượng `i` và `j-1` trên các đường chéo trước đó.
Số cách để thực hiện điều này bằng số ô vuông trên đường chéo `i` trừ `j-1`, bởi vì mỗi quân tượng `j-1` được đặt trên các đường chéo trước đó sẽ chặn một ô vuông trên đường chéo hiện tại.
Số ô vuông trên đường chéo `i` có thể được tính như sau:
```cpp
int squares (int i) {
    if (i & 1)
        return i / 4 * 2 + 1;
    else
        return (i - 1) / 4 * 2 + 2;
}
```

Trường hợp cơ bản rất đơn giản: `D[i][0] = 1`, `D[1][1] = 1`.
Khi chúng tôi đã tính toán tất cả các giá trị của `D[i][j]`, câu trả lời có thể nhận được như sau:
xem xét tất cả số lượng quân tượng có thể có được đặt trên các đường chéo màu đen `i=0...K`, với số lượng quân tượng tương ứng trên các đường chéo màu trắng là `K-i`.
Các quân tượng được đặt trên đường chéo đen và trắng không bao giờ tấn công lẫn nhau nên việc sắp xếp có thể được thực hiện độc lập.
Chỉ số của đường chéo màu đen cuối cùng là `2N-1`, đường chéo màu trắng cuối cùng là `2N-2`.
Đối với mỗi `i`, chúng tôi thêm `D[2N-1][i] * D[2N-2][K-i]` vào câu trả lời.
## Thực hiện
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
