---
tags:
  - Original
---

# Bài toán cái túi { #knapsack-problem }
Kiến thức cần có: [Nhập môn quy hoạch động](https://cp-algorithms.com/dynamic_programming/intro-to-dp.html)

## Mở đầu { #introduction }
Xét ví dụ sau:

### [[USACO07 Dec] Charm Bracelet](https://www.acmicpc.net/problem/6144) { #usaco07-dec-charm-bracelet }
Có $n$ đồ vật khác nhau và một cái túi có sức chứa $W$. Mỗi đồ vật có 2 thuộc tính: trọng lượng ($w_{i}$) và giá trị ($v_{i}$).
Ta phải chọn một tập con các đồ vật để bỏ vào túi sao cho tổng trọng lượng không vượt quá sức chứa $W$ và tổng giá trị là lớn nhất.

Trong ví dụ trên, mỗi đồ vật chỉ có hai trạng thái có thể (lấy hoặc không lấy),
ứng với 0 và 1 trong hệ nhị phân. Vì vậy loại bài này được gọi là "bài toán cái túi 0-1".

## Cái túi 0-1 { #0-1-knapsack }

### Giải thích { #explanation }

Trong ví dụ trên, đầu vào của bài toán gồm: trọng lượng của đồ vật $i^{th}$ là $w_{i}$, giá trị của đồ vật $i^{th}$ là $v_{i}$, và sức chứa của túi là $W$.

Gọi $f_{i, j}$ là trạng thái quy hoạch động lưu tổng giá trị lớn nhất mà túi có thể mang với sức chứa $j$, khi chỉ xét $i$ đồ vật đầu tiên.

Giả sử mọi trạng thái của $i-1$ đồ vật đầu tiên đã được xử lý, ta có những lựa chọn nào cho đồ vật $i^{th}$?

- Nếu không bỏ nó vào túi, sức chứa còn lại giữ nguyên và tổng giá trị không đổi. Vậy giá trị lớn nhất trong trường hợp này là $f_{i-1, j}$
- Nếu bỏ nó vào túi, sức chứa còn lại giảm đi $w_{i}$ và tổng giá trị tăng thêm $v_{i}$,
nên giá trị lớn nhất trong trường hợp này là $f_{i-1, j-w_i} + v_i$

Từ đó ta suy ra công thức chuyển trạng thái của quy hoạch động:

$$f_{i, j} = \max(f_{i-1, j}, f_{i-1, j-w_i} + v_i)$$

Hơn nữa, vì $f_{i}$ chỉ phụ thuộc vào $f_{i-1}$ nên ta có thể bỏ chiều thứ nhất. Ta thu được quy tắc chuyển

$$f_j \gets \max(f_j, f_{j-w_i}+v_i)$$

và quy tắc này phải được thực hiện theo thứ tự **giảm dần** của $j$ (để $f_{j-w_i}$ ngầm ứng với $f_{i-1,j-w_i}$ chứ không phải $f_{i,j-w_i}$).

**Cần hiểu rõ quy tắc chuyển này, vì phần lớn phép chuyển trong các bài toán cái túi được suy ra theo cách tương tự.**

### Cài đặt { #implementation }

Thuật toán trên có thể được cài đặt trong $O(nW)$ như sau:

```cpp
for (int i = 1; i <= n; i++)
  for (int j = W; j >= w[i]; j--)
    f[j] = max(f[j], f[j - w[i]] + v[i]);
```

Xin nhắc lại, hãy chú ý thứ tự thực hiện. Phải tuân thủ chặt chẽ thứ tự này để đảm bảo bất biến sau: ngay trước khi cặp $(i, j)$ được xử lý, $f_k$ ứng với $f_{i,k}$ khi $k > j$, nhưng ứng với $f_{i-1,k}$ khi $k < j$. Điều này đảm bảo $f_{j-w_i}$ được lấy từ bước $(i-1)$ chứ không phải từ bước $i$.

## Cái túi không giới hạn { #complete-knapsack }

Mô hình cái túi không giới hạn (complete knapsack) tương tự cái túi 0-1; điểm khác duy nhất là một đồ vật có thể được chọn vô hạn lần thay vì chỉ một lần.

Ta có thể dựa theo ý tưởng của cái túi 0-1 để định nghĩa trạng thái: $f_{i, j}$ là giá trị lớn nhất mà túi đạt được khi dùng $i$ đồ vật đầu tiên với sức chứa tối đa $j$.

Cần lưu ý rằng tuy định nghĩa trạng thái giống cái túi 0-1, quy tắc chuyển của nó lại khác với cái túi 0-1.

### Giải thích { #explanation_1 }

Cách làm trực tiếp là, với $i$ đồ vật đầu tiên, duyệt xem mỗi đồ vật được lấy bao nhiêu lần. Cách này cho công thức chuyển sau:

$$f_{i, j} = \max\limits_{k=0}^{\left\lfloor \frac{j}{w_i} \right\rfloor}(f_{i-1, j-k\cdot w_i} + k\cdot v_i)$$

Thuật toán trên có thể được cài đặt trong $O(nW^2)$ như sau:

```cpp
for (int i = 1; i <= n; i++)
  for (int j = 0; j <= W; j++)
    for (int k = 0; k * w[i] <= j; k++)
      f[i][j] = max(f[i][j], f[i-1][j - k * w[i]] + k * v[i]);
```

Đồng thời, công thức trên rút gọn được thành một công thức "phẳng":

$$f_{i, j} = \max(f_{i-1, j},f_{i, j-w_i} + v_i)$$

Cách này đúng vì $f_{i, j-w_i}$ đã được cập nhật từ $f_{i, j-2\cdot w_i}$, và cứ tiếp tục như vậy.

Tương tự cái túi 0-1, ta có thể bỏ chiều thứ nhất để tối ưu bộ nhớ. Khi đó ta được quy tắc chuyển giống như của cái túi 0-1.

$$f_j \gets \max(f_j, f_{j-w_i}+v_i)$$

Quy tắc giống hệt, nhưng giờ phải được thực hiện theo thứ tự **tăng dần** của $j$, và đây là khác biệt duy nhất giữa hai bài toán ở dạng này.
Khi duyệt tăng dần, $f_{j-w_i}$ đã được cập nhật cho đồ vật $i$, nên nó ứng với $f_{i,j-w_i}$ và đồ vật có thể được lấy thêm lần nữa; còn khi duyệt giảm dần, nó vẫn ứng với $f_{i-1,j-w_i}$ và mỗi đồ vật chỉ được lấy nhiều nhất một lần.

### Cài đặt { #implementation_1 }

Thuật toán trên có thể được cài đặt trong $O(nW)$ như sau:

```cpp
for (int i = 1; i <= n; i++)
  for (int j = w[i]; j <= W; j++)
    f[j] = max(f[j], f[j - w[i]] + v[i]);
```

Dù có cùng quy tắc chuyển, đoạn mã trên lại sai đối với cái túi 0-1.

Quan sát kỹ đoạn mã, ta thấy với đồ vật $i$ đang xử lý và trạng thái hiện tại $f_{i,j}$,
khi $j\geqslant w_{i}$, $f_{i,j}$ sẽ chịu ảnh hưởng của $f_{i,j-w_{i}}$.
Điều này tương đương với việc được bỏ đồ vật $i$ vào túi nhiều lần, tức là đúng với bài toán cái túi không giới hạn chứ không phải bài toán cái túi 0-1.

## Cái túi giới hạn số lượng { #multiple-knapsack }

Cái túi giới hạn số lượng (multiple knapsack) cũng là một biến thể của cái túi 0-1. Khác biệt chính là mỗi đồ vật có $k_i$ bản thay vì chỉ $1$.

### Giải thích { #explanation_2 }

Một ý tưởng rất đơn giản: "mỗi đồ vật được chọn $k_i$ lần" tương đương với "$k_i$ bản của cùng một đồ vật được chọn lần lượt từng cái". Nhờ đó ta chuyển bài toán về mô hình cái túi 0-1, mô tả bởi công thức chuyển:

$$f_{i, j} = \max_{k=0}^{k_i}(f_{i-1,j-k\cdot w_i} + k\cdot v_i)$$

Độ phức tạp thời gian của cách làm này là $O(W\sum\limits_{i=1}^{n}k_i)$

### Tối ưu bằng tách nhóm nhị phân { #binary-grouping-optimization }

Ta vẫn xét việc chuyển mô hình cái túi giới hạn số lượng thành cái túi 0-1 để tối ưu. Phần $O(Wn)$ trong độ phức tạp không thể tối ưu thêm bằng cách làm trên, nên ta tập trung vào thành phần $O(\sum k_i)$.

Gọi $A_{i, j}$ là đồ vật $j^{th}$ được tách ra từ đồ vật $i^{th}$. Trong cách làm trực tiếp nói trên, $A_{i, j}$ biểu diễn cùng một đồ vật với mọi $j \leq k_i$. Nguyên nhân chính khiến hiệu suất thấp là ta đang làm rất nhiều việc lặp lại. Ví dụ, xét việc chọn $\{A_{i, 1},A_{i, 2}\}$ và việc chọn $\{A_{i, 2}, A_{i, 3}\}$. Hai trường hợp này hoàn toàn tương đương. Vì vậy, tối ưu cách tách sẽ giảm mạnh độ phức tạp thời gian.

Việc chia nhóm trở nên hiệu quả hơn khi dùng cách tách nhóm nhị phân.

Cụ thể, $A_{i, j}$ chứa $2^j$ đồ vật đơn lẻ ($j\in[0,\lfloor \log_2(k_i+1)\rfloor-1]$). Nếu $k_i + 1$ không phải là lũy thừa nguyên của $2$, ta dùng thêm một gói kích thước $k_i-(2^{\lfloor \log_2(k_i+1)\rfloor}-1)$ để bù phần còn thiếu.

Với cách tách trên, ta có thể tạo ra mọi số lượng $\leq k_i$ bằng cách chọn một vài $A_{i, j}$. Sau khi tách mỗi đồ vật theo cách đã mô tả, chỉ cần dùng phương pháp cái túi 0-1 để giải bài toán ở dạng mới.

Tối ưu này cho ta độ phức tạp thời gian $O(W\sum\limits_{i=1}^{n}\log k_i)$.

### Cài đặt { #implementation_2 }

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

### Tối ưu bằng hàng đợi đơn điệu { #monotone-queue-optimization }

Trong cách tối ưu này, ta chuyển bài toán cái túi thành bài toán [hàng đợi lấy max](https://cp-algorithms.com/data_structures/stack_queue_modification.html).

Để tiện trình bày, đặt $g_{x, y} = f_{i, x \cdot w_i + y} ,\space g'_{x, y} = f_{i-1, x \cdot w_i + y}$. Khi đó quy tắc chuyển có thể viết thành:

$$g_{x, y} = \max_{k=0}^{k_i}(g'_{x-k, y} + v_i \cdot k)$$

Tiếp theo, đặt $G_{x, y} = g'_{x, y} - v_i \cdot x$. Khi đó quy tắc chuyển có thể biểu diễn thành:

$$g_{x, y} \gets \max_{k=0}^{k_i}(G_{x-k, y}) + v_i \cdot x$$

Công thức này trở thành dạng tối ưu bằng hàng đợi đơn điệu kinh điển. $G_{x, y}$ tính được trong $O(1)$, nên với $y$ cố định, ta tính được $g_{x, y}$ trong thời gian $O(\lfloor \frac{W}{w_i} \rfloor)$.
Do đó, độ phức tạp để tìm tất cả $g_{x, y}$ là $O(\lfloor \frac{W}{w_i} \rfloor) \times O(w_i) = O(W)$.
Bằng cách này, tổng độ phức tạp của thuật toán giảm xuống còn $O(nW)$.

## Cái túi hỗn hợp { #mixed-knapsack }

Bài toán cái túi hỗn hợp là sự kết hợp của ba bài toán đã mô tả ở trên. Tức là có đồ vật chỉ được lấy một lần, có đồ vật được lấy vô hạn lần, và có đồ vật được lấy nhiều nhất $k$ lần.

Bài toán trông có vẻ đáng ngại, nhưng chỉ cần hiểu ý tưởng cốt lõi của các bài toán cái túi ở trên và kết hợp chúng lại là làm được. Mã giả của lời giải như sau:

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

## Bài tập luyện tập { #practise-problems }

- [Atcoder: Knapsack-1](https://atcoder.jp/contests/dp/tasks/dp_d)
- [Atcoder: Knapsack-2](https://atcoder.jp/contests/dp/tasks/dp_e)
- [LeetCode - 494. Target Sum](https://leetcode.com/problems/target-sum)
- [LeetCode - 416. Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum)
- [LeetCode - 474. Ones and Zeroes](https://leetcode.com/problems/ones-and-zeroes)
- [CSES: Book Shop II](https://cses.fi/problemset/task/1159)
- [DMOJ: Knapsack-3](https://dmoj.ca/problem/knapsack)
- [DMOJ: Knapsack-4](https://dmoj.ca/problem/knapsack4)
