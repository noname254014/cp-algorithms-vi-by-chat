---
tags:
  - Original
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/dynamic_programming/knapsack.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Bài toán ba lô

Kiến thức tiên quyết: [Giới thiệu về quy hoạch động](intro-to-dp.md).

## Giới thiệu

Xét ví dụ sau:

### [[USACO07 Dec] Charm Bracelet](https://www.acmicpc.net/problem/6144)

Có $n$ vật phẩm phân biệt và một chiếc ba lô có sức chứa $W$. Mỗi vật phẩm có hai thuộc tính: trọng lượng ($w_i$) và giá trị ($v_i$). Hãy chọn một tập con các vật phẩm sao cho tổng trọng lượng không vượt quá sức chứa $W$ và tổng giá trị là lớn nhất.

Trong ví dụ trên, mỗi vật phẩm chỉ có hai trạng thái có thể có (được chọn hoặc không được chọn), tương ứng với nhị phân $0$ và $1$. Vì vậy, dạng bài này được gọi là **bài toán ba lô 0-1**.

## Bài toán ba lô 0-1

### Giải thích

Đầu vào của bài toán gồm trọng lượng $w_i$ của vật phẩm thứ $i$, giá trị $v_i$ của vật phẩm thứ $i$ và sức chứa tổng cộng $W$ của ba lô.

Gọi $f_{i,j}$ là trạng thái quy hoạch động biểu thị tổng giá trị lớn nhất ba lô có thể chứa với sức chứa $j$, khi chỉ xét $i$ vật phẩm đầu tiên.

Giả sử đã xử lý mọi trạng thái của $i-1$ vật phẩm đầu tiên. Ta có những lựa chọn nào cho vật phẩm thứ $i$?

- Nếu không cho vật phẩm vào ba lô, sức chứa còn lại và tổng giá trị đều không đổi. Vì vậy, giá trị lớn nhất trong trường hợp này là $f_{i-1,j}$.
- Nếu cho vật phẩm vào ba lô, sức chứa còn lại giảm đi $w_i$ và tổng giá trị tăng thêm $v_i$. Do đó, giá trị lớn nhất trong trường hợp này là $f_{i-1,j-w_i}+v_i$.

Từ đó, ta suy ra công thức chuyển trạng thái:

$$f_{i, j} = \max(f_{i-1, j}, f_{i-1, j-w_i} + v_i)$$

Vì $f_i$ chỉ phụ thuộc vào $f_{i-1}$, ta có thể bỏ chiều thứ nhất. Quy tắc chuyển trạng thái thu được là:

$$f_j \gets \max(f_j, f_{j-w_i}+v_i)$$

Quy tắc này phải được thực hiện theo thứ tự **giảm dần** của $j$ (để $f_{j-w_i}$ ngầm tương ứng với $f_{i-1,j-w_i}$ chứ không phải $f_{i,j-w_i}$).

**Điều quan trọng là phải hiểu quy tắc chuyển trạng thái này, vì phần lớn các phép chuyển trong bài toán ba lô cũng được suy ra theo cách tương tự.**

### Cài đặt

Thuật toán trên có thể được cài đặt với độ phức tạp $O(nW)$ như sau:

```cpp
for (int i = 1; i <= n; i++)
  for (int j = W; j >= w[i]; j--)
    f[j] = max(f[j], f[j - w[i]] + v[i]);
```

Một lần nữa, hãy chú ý thứ tự thực hiện. Phải tuân thủ nghiêm ngặt thứ tự này để bảo đảm bất biến sau: ngay trước khi xử lý cặp $(i,j)$, $f_k$ tương ứng với $f_{i,k}$ khi $k>j$, nhưng tương ứng với $f_{i-1,k}$ khi $k<j$. Nhờ vậy, $f_{j-w_i}$ lấy giá trị từ bước thứ $(i-1)$, chứ không phải bước thứ $i$.

## Bài toán ba lô không giới hạn

Mô hình ba lô không giới hạn tương tự bài toán ba lô 0-1; khác biệt duy nhất là mỗi vật phẩm có thể được chọn không giới hạn số lần thay vì chỉ một lần.

Ta có thể định nghĩa trạng thái dựa trên ý tưởng của bài toán ba lô 0-1: $f_{i,j}$ là giá trị lớn nhất ba lô có thể đạt được khi dùng $i$ vật phẩm đầu tiên với sức chứa tối đa $j$.

Lưu ý rằng dù định nghĩa trạng thái tương tự bài toán ba lô 0-1, quy tắc chuyển trạng thái lại khác.

### Giải thích

Cách tiếp cận trực tiếp là, với mỗi vật phẩm trong $i$ vật phẩm đầu tiên, liệt kê số lần chọn vật phẩm đó. Ta thu được công thức chuyển trạng thái:

$$f_{i, j} = \max\limits_{k=0}^{\left\lfloor \frac{j}{w_i} \right\rfloor}(f_{i-1, j-k\cdot w_i} + k\cdot v_i)$$

Thuật toán này có thể được cài đặt với độ phức tạp $O(nW^2)$:

```cpp
for (int i = 1; i <= n; i++)
  for (int j = 0; j <= W; j++)
    for (int k = 0; k * w[i] <= j; k++)
      f[i][j] = max(f[i][j], f[i-1][j - k * w[i]] + k * v[i]);
```

Đồng thời, công thức trên có thể rút gọn thành:

$$f_{i, j} = \max(f_{i-1, j},f_{i, j-w_i} + v_i)$$

Lý do là $f_{i,j-w_i}$ đã được cập nhật từ $f_{i,j-2\cdot w_i}$, v.v.

Tương tự bài toán ba lô 0-1, ta có thể bỏ chiều thứ nhất để tối ưu bộ nhớ. Khi đó, quy tắc chuyển trạng thái giống với bài toán ba lô 0-1:

$$f_j \gets \max(f_j, f_{j-w_i}+v_i)$$

Quy tắc này giống hệt, nhưng lần này phải thực hiện theo thứ tự **tăng dần** của $j$ — đây là điểm khác nhau duy nhất giữa hai bài toán ở dạng này. Khi đi xuôi, $f_{j-w_i}$ đã được cập nhật cho vật phẩm $i$, nên tương ứng với $f_{i,j-w_i}$ và vật phẩm có thể được chọn lại. Nếu đi ngược, giá trị này vẫn tương ứng với $f_{i-1,j-w_i}$ nên mỗi vật phẩm chỉ được chọn nhiều nhất một lần.

### Cài đặt

Thuật toán trên có thể được cài đặt trong $O(nW)$ như sau:

```cpp
for (int i = 1; i <= n; i++)
  for (int j = w[i]; j <= W; j++)
    f[j] = max(f[j], f[j - w[i]] + v[i]);
```

Dù có cùng quy tắc chuyển trạng thái, đoạn mã trên không đúng cho bài toán ba lô 0-1.

Quan sát kỹ, với vật phẩm đang xét $i$ và trạng thái hiện tại $f_{i,j}$, khi $j\geqslant w_i$, $f_{i,j}$ sẽ chịu ảnh hưởng của $f_{i,j-w_i}$. Điều này tương đương với việc có thể cho vật phẩm $i$ vào ba lô nhiều lần, phù hợp với bài toán ba lô không giới hạn chứ không phải bài toán ba lô 0-1.

## Bài toán ba lô giới hạn số lượng

Bài toán ba lô giới hạn số lượng cũng là một biến thể của bài toán ba lô 0-1. Khác biệt chính là ta có $k_i$ vật phẩm loại $i$ thay vì chỉ một.

### Giải thích

Một ý tưởng đơn giản là: “chọn mỗi vật phẩm $k_i$ lần” tương đương với “chọn lần lượt $k_i$ vật phẩm giống nhau”. Như vậy, ta chuyển về mô hình ba lô 0-1, được mô tả bằng hàm chuyển trạng thái:

$$f_{i, j} = \max_{k=0}^{k_i}(f_{i-1,j-k\cdot w_i} + k\cdot v_i)$$

Độ phức tạp thời gian của cách này là $O(W\sum\limits_{i=1}^{n}k_i)$.

### Tối ưu bằng phân nhóm nhị phân

Ta tiếp tục chuyển mô hình ba lô giới hạn số lượng về bài toán ba lô 0-1 để tối ưu. Với cách trên, độ phức tạp $O(Wn)$ không thể giảm thêm, nên ta tập trung tối ưu thành phần $O(\sum k_i)$.

Gọi $A_{i,j}$ là vật phẩm thứ $j$ được tách ra từ vật phẩm thứ $i$. Trong cách trực tiếp ở trên, $A_{i,j}$ biểu thị cùng một vật phẩm với mọi $j \leq k_i$. Nguyên nhân chính khiến thuật toán kém hiệu quả là ta thực hiện nhiều công việc lặp lại. Chẳng hạn, chọn $\{A_{i,1}, A_{i,2}\}$ và chọn $\{A_{i,2}, A_{i,3}\}$ là hai trường hợp hoàn toàn tương đương. Vì vậy, tối ưu cách phân tách sẽ giảm đáng kể độ phức tạp thời gian.

Ta phân nhóm hiệu quả hơn bằng cách dùng phân nhóm nhị phân.

Cụ thể, $A_{i,j}$ chứa $2^j$ vật phẩm đơn lẻ ($j\in[0,\lfloor \log_2(k_i+1)\rfloor-1]$). Nếu $k_i+1$ không phải lũy thừa nguyên của $2$, ta dùng thêm một gói có kích thước $k_i-(2^{\lfloor \log_2(k_i+1)\rfloor}-1)$ để bù phần còn thiếu.

Với cách phân tách trên, có thể tạo ra tổng của bất kỳ số lượng vật phẩm nào không vượt quá $k_i$ bằng cách chọn một số gói $A_{i,j}$. Sau khi tách từng vật phẩm theo cách này, chỉ cần dùng thuật toán ba lô 0-1 để giải mô hình mới.

Phép tối ưu này cho độ phức tạp thời gian $O(W\sum\limits_{i=1}^{n}\log k_i)$.

### Cài đặt

```cpp
index = 0;
for (int i = 1; i <= n; i++) {
  int c = 1, p, h, k;
  cin >> p >> h >> k;
  while (k > c) {
    k -= c;
    list[++index].w = c * p;
    list[index].v = c * h;
    c *= 2;
  }
  list[++index].w = p * k;
  list[index].v = h * k;
}
```

### Tối ưu bằng hàng đợi đơn điệu

Trong phép tối ưu này, ta quy bài toán ba lô về bài toán [hàng đợi cực đại](../data_structures/stack_queue_modification.md).

Để thuận tiện cho phần trình bày, đặt $g_{x,y}=f_{i,x\cdot w_i+y}$ và $g'_{x,y}=f_{i-1,x\cdot w_i+y}$. Khi đó, quy tắc chuyển trạng thái được viết thành:

$$g_{x, y} = \max_{k=0}^{k_i}(g'_{x-k, y} + v_i \cdot k)$$

Tiếp theo, đặt $G_{x,y}=g'_{x,y}-v_i\cdot x$. Khi đó, quy tắc chuyển trạng thái có thể viết lại thành:

$$g_{x, y} \gets \max_{k=0}^{k_i}(G_{x-k, y}) + v_i \cdot x$$

Biểu thức này đưa bài toán về dạng kinh điển có thể tối ưu bằng hàng đợi đơn điệu. Có thể tính $G_{x,y}$ trong $O(1)$, nên với một giá trị $y$ cố định, ta tính $g_{x,y}$ trong $O(\lfloor \frac{W}{w_i} \rfloor)$.

Do đó, độ phức tạp để tìm mọi $g_{x,y}$ là $O(\lfloor \frac{W}{w_i} \rfloor) \times O(w_i)=O(W)$. Như vậy, tổng độ phức tạp của thuật toán giảm còn $O(nW)$.

## Bài toán ba lô hỗn hợp

Bài toán ba lô hỗn hợp kết hợp ba dạng bài toán đã nêu. Nghĩa là có vật phẩm chỉ được chọn một lần, có vật phẩm được chọn không giới hạn số lần, và có vật phẩm được chọn nhiều nhất $k$ lần.

Bài toán có vẻ phức tạp, nhưng chỉ cần hiểu các ý tưởng cốt lõi của những dạng bài toán ba lô trước và kết hợp chúng. Mã giả cho lời giải:

```cpp
for (each item) {
  if (0-1 knapsack)
    Apply 0-1 knapsack code;
  else if (complete knapsack)
    Apply the complete knapsack code;
  else if (multiple knapsack)
    Apply multiple knapsack code;
}
```

## Bài tập

- [Atcoder: Knapsack-1](https://atcoder.jp/contests/dp/tasks/dp_d)
- [Atcoder: Knapsack-2](https://atcoder.jp/contests/dp/tasks/dp_e)
- [LeetCode - 494. Target Sum](https://leetcode.com/problems/target-sum)
- [LeetCode - 416. Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum)
- [LeetCode - 474. Ones and Zeroes](https://leetcode.com/problems/ones-and-zeroes)
- [CSES: Book Shop II](https://cses.fi/problemset/task/1159)
- [DMOJ: Knapsack-3](https://dmoj.ca/problem/knapsack)
- [DMOJ: Knapsack-4](https://dmoj.ca/problem/knapsack4)
