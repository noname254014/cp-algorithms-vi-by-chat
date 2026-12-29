---
tags:
  - Translated
e_maxx_link: counting_connected_graphs
---

# Đếm đồ thị có gán nhãn { #counting-labeled-graphs }

## Đồ thị có gán nhãn { #labeled-graphs }

Gọi số đỉnh của đồ thị là $n$.
Ta cần tính số $G_n$ các đồ thị có gán nhãn với $n$ đỉnh (có gán nhãn nghĩa là các đỉnh được đánh số từ $1$ đến $n$).
Các cạnh của đồ thị được coi là vô hướng, và không cho phép khuyên hay cạnh song song.

Ta xét tập mọi cạnh có thể có của đồ thị.
Với mỗi cạnh $(i, j)$, ta có thể giả sử $i < j$ (vì đồ thị vô hướng và không có khuyên).
Do đó tập mọi cạnh có lực lượng $\binom{n}{2}$, tức là $\frac{n(n-1)}{2}$.

Vì mỗi đồ thị có gán nhãn được xác định duy nhất bởi tập cạnh của nó, số đồ thị có gán nhãn với $n$ đỉnh bằng:

$$G_n = 2^{\frac{n(n-1)}{2}}$$

## Đồ thị liên thông có gán nhãn { #connected-labeled-graphs }

Ở đây ta thêm ràng buộc rằng đồ thị phải liên thông.

Ký hiệu số đồ thị liên thông $n$ đỉnh cần tìm là $C_n$.

Trước tiên ta bàn xem có bao nhiêu đồ thị **không liên thông**.
Khi đó số đồ thị liên thông bằng $G_n$ trừ đi số đồ thị không liên thông.
Hơn nữa, ta sẽ đếm số **đồ thị không liên thông có gốc**. Đồ thị có gốc là đồ thị trong đó ta nhấn mạnh một đỉnh bằng cách gắn cho nó nhãn gốc.
Hiển nhiên ta có $n$ cách chọn gốc cho một đồ thị có $n$ đỉnh gán nhãn, do đó cuối cùng ta cần chia số đồ thị không liên thông có gốc cho $n$ để được số đồ thị không liên thông.

Đỉnh gốc sẽ nằm trong một thành phần liên thông có kích thước $1, \dots n-1$.
Có $k \binom{n}{k} C_k G_{n-k}$ đồ thị mà đỉnh gốc nằm trong một thành phần liên thông có $k$ đỉnh (có $\binom{n}{k}$ cách chọn $k$ đỉnh cho thành phần này, các đỉnh đó được nối theo một trong $C_k$ cách, đỉnh gốc có thể là đỉnh bất kỳ trong $k$ đỉnh, còn $n-k$ đỉnh còn lại có thể nối với nhau tùy ý, liên thông hay không đều được, cho ta thừa số $G_{n-k}$).
Do đó số đồ thị không liên thông với $n$ đỉnh là:

$$\frac{1}{n} \sum_{k=1}^{n-1} k \binom{n}{k} C_k G_{n-k}$$

Và cuối cùng, số đồ thị liên thông là:

$$C_n = G_n - \frac{1}{n} \sum_{k=1}^{n-1} k \binom{n}{k} C_k G_{n-k}$$

## Đồ thị có gán nhãn với $k$ thành phần liên thông { #labeled-graphs-with-k-connected-components data-toc-label="Đồ thị có gán nhãn với k thành phần liên thông" }

Dựa trên công thức ở mục trước, ta sẽ học cách đếm số đồ thị có gán nhãn với $n$ đỉnh và $k$ thành phần liên thông.

Số này có thể tính bằng quy hoạch động.
Ta sẽ tính $D[i][j]$ - số đồ thị có gán nhãn với $i$ đỉnh và $j$ thành phần - với mọi $i \le n$ và $j \le k$.

Ta bàn cách tính phần tử kế tiếp $D[n][k]$ khi đã biết các giá trị trước đó.
Ta dùng một cách tiếp cận phổ biến: xét đỉnh cuối cùng (chỉ số $n$).
Đỉnh này thuộc về một thành phần nào đó.
Nếu kích thước của thành phần này là $s$ thì có $\binom{n-1}{s-1}$ cách chọn tập đỉnh như vậy, và $C_s$ cách nối chúng. Sau khi bỏ thành phần này khỏi đồ thị, ta còn lại $n-s$ đỉnh với $k-1$ thành phần liên thông.
Do đó ta được hệ thức truy hồi sau:

$$D[n][k] = \sum_{s=1}^{n} \binom{n-1}{s-1} C_s D[n-s][k-1]$$
