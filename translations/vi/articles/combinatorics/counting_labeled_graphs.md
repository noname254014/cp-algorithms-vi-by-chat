---
tags:
  - Original
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/combinatorics/counting_labeled_graphs.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Đếm đồ thị có nhãn

## Đồ thị có nhãn

Gọi số đỉnh của đồ thị là $n$.
Ta phải tính số $G_n$ các đồ thị có nhãn với $n$ đỉnh (có nhãn nghĩa là các đỉnh được đánh dấu bằng các số từ $1$ đến $n$).
Các cạnh của đồ thị được coi là vô hướng, và cấm vòng lặp cũng như đa cạnh.

Ta xét tập tất cả các cạnh có thể có của đồ thị.
Với mỗi cạnh $(i, j)$ ta có thể giả sử $i < j$ (vì đồ thị vô hướng, và không có vòng lặp).
Do đó tập tất cả các cạnh có lực lượng $\binom{n}{2}$, tức $\frac{n(n-1)}{2}$.

Vì mọi đồ thị có nhãn được xác định duy nhất bởi các cạnh của nó, số đồ thị có nhãn với $n$ đỉnh bằng:

$$G_n = 2^{\frac{n(n-1)}{2}}$$

## Đồ thị có nhãn liên thông

Ở đây, ta thêm ràng buộc rằng đồ thị phải liên thông.

Gọi số đồ thị liên thông cần tìm với $n$ đỉnh là $C_n$.

Trước tiên ta bàn có bao nhiêu đồ thị **không liên thông**.
Sau đó số đồ thị liên thông sẽ bằng $G_n$ trừ số đồ thị không liên thông.
Hơn nữa, ta sẽ đếm số đồ thị **không liên thông có gốc**. Đồ thị có gốc là đồ thị mà ta nhấn mạnh một đỉnh bằng cách đánh dấu nó là gốc.
Rõ ràng ta có $n$ khả năng để chọn gốc cho đồ thị có $n$ đỉnh có nhãn, do đó cuối cùng ta sẽ phải chia số đồ thị không liên thông có gốc cho $n$ để có số đồ thị không liên thông.

Đỉnh gốc sẽ xuất hiện trong một thành phần liên thông có kích thước $1, \dots n-1$.
Có $k \binom{n}{k} C_k G_{n-k}$ đồ thị sao cho đỉnh gốc nằm trong một thành phần liên thông gồm $k$ đỉnh (có $\binom{n}{k}$ cách chọn $k$ đỉnh cho thành phần, chúng được nối theo một trong $C_k$ cách, đỉnh gốc có thể là bất kỳ trong $k$ đỉnh, và $n-k$ đỉnh còn lại có thể được nối/không nối theo cách bất kỳ, cho một thừa số $G_{n-k}$).
Do đó số đồ thị không liên thông với $n$ đỉnh là:

$$\frac{1}{n} \sum_{k=1}^{n-1} k \binom{n}{k} C_k G_{n-k}$$

Và cuối cùng số đồ thị liên thông là:

$$C_n = G_n - \frac{1}{n} \sum_{k=1}^{n-1} k \binom{n}{k} C_k G_{n-k}$$

## Đồ thị có nhãn với $k$ thành phần liên thông {data-toc-label="Đồ thị có nhãn với k thành phần liên thông"}

Dựa trên công thức từ phần trước, ta sẽ học cách đếm số đồ thị có nhãn với $n$ đỉnh và $k$ thành phần liên thông.

Số này có thể tính bằng quy hoạch động.
Ta sẽ tính $D[i][j]$ — số đồ thị có nhãn với $i$ đỉnh và $j$ thành phần — cho mỗi $i \le n$ và $j \le k$.

Hãy bàn cách tính phần tử tiếp theo $D[n][k]$ khi đã biết các giá trị trước.
Ta dùng cách tiếp cận thông dụng: lấy đỉnh cuối cùng (chỉ số $n$).
Đỉnh này thuộc một thành phần nào đó.
Nếu kích thước của thành phần này là $s$, thì có $\binom{n-1}{s-1}$ cách chọn tập đỉnh như vậy, và $C_s$ cách nối chúng. Sau khi loại bỏ thành phần này khỏi đồ thị, ta còn $n-s$ đỉnh với $k-1$ thành phần liên thông.
Do đó ta nhận được công thức truy hồi sau:

$$D[n][k] = \sum_{s=1}^{n} \binom{n-1}{s-1} C_s D[n-s][k-1]$$
