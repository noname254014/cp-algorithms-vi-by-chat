---
tags:
  - Translated
e_maxx_link: fixed_length_paths
---

# Số đường đi có độ dài cố định / Đường đi ngắn nhất có độ dài cố định { #number-of-paths-of-fixed-length-shortest-paths-of-fixed-length }

Bài viết sau mô tả các lời giải cho hai bài toán này được xây dựng trên cùng một ý tưởng:
quy bài toán về việc dựng một ma trận và tính nghiệm bằng phép nhân ma trận thông thường hoặc bằng phép nhân đã biến đổi.

## Số đường đi có độ dài cố định { #number-of-paths-of-a-fixed-length }

Cho một đồ thị có hướng, không trọng số $G$ có $n$ đỉnh và một số nguyên $k$.
Bài toán như sau:
với mỗi cặp đỉnh $(i, j)$ ta phải tìm số đường đi có độ dài $k$ giữa hai đỉnh này.
Các đường đi không nhất thiết phải là đường đi đơn, tức là các đỉnh và cạnh có thể được đi qua nhiều lần trong một đường đi.

Ta giả sử đồ thị được biểu diễn bằng ma trận kề, tức là ma trận $G[][]$ có kích thước $n \times n$, trong đó mỗi phần tử $G[i][j]$ bằng $1$ nếu đỉnh $i$ được nối với $j$ bởi một cạnh, và $0$ nếu chúng không được nối bởi cạnh.
Thuật toán sau cũng hoạt động trong trường hợp có nhiều cạnh:
nếu một cặp đỉnh $(i, j)$ được nối bởi $m$ cạnh, thì ta có thể ghi điều này vào ma trận kề bằng cách đặt $G[i][j] = m$.
Thuật toán cũng hoạt động nếu đồ thị chứa các vòng lặp (vòng lặp là một cạnh nối một đỉnh với chính nó).

Rõ ràng ma trận kề được dựng chính là đáp án cho bài toán trong trường hợp $k = 1$.
Nó chứa số đường đi có độ dài $1$ giữa mỗi cặp đỉnh.

Ta sẽ dựng nghiệm một cách lặp:
Giả sử ta đã biết đáp án cho một $k$ nào đó.
Ở đây ta mô tả cách ta có thể dựng đáp án cho $k + 1$.
Ký hiệu $C_k$ là ma trận cho trường hợp $k$, và $C_{k+1}$ là ma trận ta muốn dựng.
Với công thức sau, ta có thể tính mọi phần tử của $C_{k+1}$:

$$C_{k+1}[i][j] = \sum_{p = 1}^{n} C_k[i][p] \cdot G[p][j]$$

Dễ thấy công thức này không tính gì khác ngoài tích của các ma trận $C_k$ và $G$:

$$C_{k+1} = C_k \cdot G$$

Vậy nghiệm của bài toán có thể được biểu diễn như sau:

$$C_k = \underbrace{G \cdot G \cdots G}_{k \text{ lần}} = G^k$$

Còn lại cần lưu ý rằng các tích ma trận có thể được nâng lên lũy thừa cao một cách hiệu quả bằng [Lũy thừa nhị phân](../algebra/binary-exp.md).
Điều này cho ra lời giải với độ phức tạp $O(n^3 \log k)$.

## Đường đi ngắn nhất có độ dài cố định { #shortest-paths-of-a-fixed-length }

Cho một đồ thị có hướng có trọng số $G$ có $n$ đỉnh và một số nguyên $k$.
Với mỗi cặp đỉnh $(i, j)$ ta phải tìm độ dài đường đi ngắn nhất giữa $i$ và $j$ gồm đúng $k$ cạnh.

Ta giả sử đồ thị được biểu diễn bằng ma trận kề, tức là qua ma trận $G[][]$ có kích thước $n \times n$ trong đó mỗi phần tử $G[i][j]$ chứa độ dài cạnh từ đỉnh $i$ đến đỉnh $j$.
Nếu không có cạnh giữa hai đỉnh, thì phần tử tương ứng của ma trận sẽ được gán là vô cực $\infty$.

Rõ ràng ở dạng này, ma trận kề chính là đáp án cho bài toán với $k = 1$.
Nó chứa độ dài các đường đi ngắn nhất giữa mỗi cặp đỉnh, hoặc $\infty$ nếu không tồn tại đường đi gồm một cạnh.

Lại một lần nữa, ta có thể dựng nghiệm cho bài toán một cách lặp:
Giả sử ta đã biết đáp án cho một $k$ nào đó.
Ta chỉ ra cách tính đáp án cho $k+1$.
Gọi $L_k$ là ma trận cho $k$ và $L_{k+1}$ là ma trận ta muốn dựng.
Khi đó công thức sau tính mỗi phần tử của $L_{k+1}$:

$$L_{k+1}[i][j] = \min_{p = 1 \ldots n} \left(L_k[i][p] + G[p][j]\right)$$

Khi nhìn kỹ công thức này, ta có thể rút ra sự tương tự với phép nhân ma trận:
trên thực tế ma trận $L_k$ được nhân với ma trận $G$, khác biệt duy nhất là thay vì phép cộng ta lấy giá trị nhỏ nhất, và thay vì phép nhân ta lấy phép cộng làm phép toán bên trong.

$$L_{k+1} = L_k \odot G,$$

trong đó phép toán $\odot$ được định nghĩa như sau:

$$A \odot B = C~~\Longleftrightarrow~~C_{i j} = \min_{p = 1 \ldots n}\left(A_{i p} + B_{p j}\right)$$

Vậy nghiệm của bài toán có thể được biểu diễn bằng phép nhân đã biến đổi:

$$L_k = \underbrace{G \odot \ldots \odot G}_{k~\text{lần}} = G^{\odot k}$$

Còn lại cần lưu ý rằng ta cũng có thể tính phép lũy thừa này một cách hiệu quả bằng [Lũy thừa nhị phân](../algebra/binary-exp.md), vì phép nhân đã biến đổi rõ ràng là kết hợp.
Như vậy lời giải này cũng có độ phức tạp $O(n^3 \log k)$.

## Tổng quát hóa bài toán cho đường đi có độ dài tối đa $k$ { #generalization-of-the-problems-for-paths-with-length-up-to-k data-toc-label="Tổng quát hóa bài toán cho đường đi có độ dài tối đa k" }

Các lời giải trên giải bài toán với một giá trị $k$ cố định.
Tuy nhiên, ta có thể điều chỉnh chúng để giải các bài toán mà đường đi được phép chứa không quá $k$ cạnh.

Điều này có thể thực hiện bằng cách sửa đổi nhẹ đồ thị đầu vào.

Ta nhân đôi mỗi đỉnh:
với mỗi đỉnh $v$ ta tạo thêm một đỉnh $v'$ và thêm cạnh $(v, v')$ và khuyên $(v', v')$.
Số đường đi giữa $i$ và $j$ có tối đa $k$ cạnh bằng đúng số đường đi giữa $i$ và $j'$ có đúng $k + 1$ cạnh, vì tồn tại một song ánh ánh xạ mỗi đường đi $[p_0 = i,~p_1,~\ldots,~p_{m-1},~p_m = j]$ có độ dài $m \le k$ sang đường đi $[p_0 = i,~p_1,~\ldots,~p_{m-1},~p_m = j, j', \ldots, j']$ có độ dài $k + 1$.

Cùng mẹo này có thể được áp dụng để tính các đường đi ngắn nhất có tối đa $k$ cạnh.
Ta lại nhân đôi mỗi đỉnh và thêm hai cạnh đã nêu với trọng số $0$.
