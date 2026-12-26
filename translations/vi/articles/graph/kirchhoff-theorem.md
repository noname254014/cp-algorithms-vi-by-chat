---
tags:
  - Translated
e_maxx_link: kirchhoff_theorem
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/kirchhoff-theorem.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Định lý Kirchhoff. Tìm số lượng cây khung

Bài toán: Cho một đồ thị vô hướng liên thông (có thể có nhiều cạnh) được biểu diễn bằng ma trận kề. Tìm số lượng các cây khung khác nhau của đồ thị này.

Công thức sau đây được chứng minh bởi Kirchhoff vào năm 1847.

## Định lý cây qua ma trận của Kirchhoff

Gọi $A$ là ma trận kề của đồ thị: $A_{u,v}$ là số cạnh giữa $u$ và $v$.
Gọi $D$ là ma trận bậc của đồ thị: một ma trận đường chéo với $D_{u,u}$ là bậc của đỉnh $u$ (bao gồm các cạnh song song và các vòng lặp - các cạnh nối đỉnh $u$ với chính nó).

Ma trận Laplace của đồ thị được định nghĩa là $L = D - A$.
Theo định lý của Kirchhoff, tất cả các định thức con của ma trận này bằng nhau, và chúng bằng số cây khung của đồ thị.
Định thức con $(i,j)$ của một ma trận là tích của $(-1)^{i + j}$ với định thức của ma trận mà bạn thu được sau khi xóa hàng thứ $i$ và cột thứ $j$.
Vậy bạn có thể, ví dụ, xóa hàng cuối và cột cuối của ma trận $L$, và giá trị tuyệt đối của định thức của ma trận kết quả sẽ cho bạn số cây khung.

Định thức của ma trận có thể được tìm trong $O(N^3)$ bằng cách dùng [phương pháp Gauss](../linear_algebra/determinant-gauss.md).

Chứng minh định lý này khá khó và không được trình bày ở đây; để biết phác thảo chứng minh và các biến thể của định lý cho đồ thị không có cạnh song song và cho đồ thị có hướng, tham khảo [Wikipedia](https://en.wikipedia.org/wiki/Kirchhoff%27s_theorem).

## Liên hệ với các định luật mạch của Kirchhoff

Định lý cây qua ma trận của Kirchhoff và các định luật của Kirchhoff cho mạch điện có liên hệ rất đẹp. Có thể chỉ ra (bằng cách dùng định luật Ohm và định luật thứ nhất của Kirchhoff) rằng điện trở $R_{ij}$ giữa hai điểm của mạch $i$ và $j$ là

$$R_{ij} = \frac{ \left| L^{(i,j)} \right| }{ | L^j | }.$$

Ở đây ma trận $L$ được thu từ ma trận các điện trở nghịch đảo $A$ ($A_{i,j}$ là nghịch đảo của điện trở của dây dẫn giữa các điểm $i$ và $j$) bằng thủ tục mô tả trong định lý cây qua ma trận của Kirchhoff.
$T^j$ là ma trận với hàng và cột $j$ đã bị xóa, $T^{(i,j)}$ là ma trận với hai hàng và hai cột $i$ và $j$ đã bị xóa.

Định lý của Kirchhoff mang lại ý nghĩa hình học cho công thức này.

## Bài tập
 - [CODECHEF: Roads in Stars](https://www.codechef.com/problems/STARROAD)
 - [SPOJ: Maze](http://www.spoj.com/problems/KPMAZE/)
 - [CODECHEF: Complement Spanning Trees](https://www.codechef.com/problems/CSTREE)
