---
tags:
  - Translated
e_maxx_link:
  - rib_connectivity
  - vertex_connectivity
---

# Độ liên thông cạnh / Độ liên thông đỉnh { #edge-connectivity-vertex-connectivity }

## Định nghĩa { #definition }

Cho một đồ thị vô hướng $G$ có $n$ đỉnh và $m$ cạnh.
Cả độ liên thông cạnh và độ liên thông đỉnh đều là các đặc trưng mô tả đồ thị.

### Độ liên thông cạnh { #edge-connectivity }

**Độ liên thông cạnh** $\lambda$ của đồ thị $G$ là số cạnh tối thiểu cần xóa đi để đồ thị $G$ bị mất liên thông.

Ví dụ một đồ thị vốn đã mất liên thông có độ liên thông cạnh bằng $0$, một đồ thị liên thông có ít nhất một cầu có độ liên thông cạnh bằng $1$, và một đồ thị liên thông không có cầu có độ liên thông cạnh ít nhất bằng $2$.

Ta nói một tập cạnh $S$ **tách** các đỉnh $s$ và $t$, nếu sau khi xóa tất cả các cạnh trong $S$ khỏi đồ thị $G$, các đỉnh $s$ và $t$ nằm ở các thành phần liên thông khác nhau.

Rõ ràng, độ liên thông cạnh của một đồ thị bằng kích thước nhỏ nhất của tập như vậy tách hai đỉnh $s$ và $t$, lấy trên tất cả các cặp $(s, t)$ có thể.

### Độ liên thông đỉnh { #vertex-connectivity }

**Độ liên thông đỉnh** $\kappa$ của đồ thị $G$ là số đỉnh tối thiểu cần xóa đi để đồ thị $G$ bị mất liên thông.

Ví dụ một đồ thị vốn đã mất liên thông có độ liên thông đỉnh $0$, và một đồ thị liên thông có điểm khớp có độ liên thông đỉnh $1$.
Ta định nghĩa đồ thị đầy đủ có độ liên thông đỉnh $n-1$.
Với tất cả các đồ thị khác, độ liên thông đỉnh không vượt quá $n-2$, vì bạn có thể tìm một cặp đỉnh không được nối bởi cạnh, và xóa tất cả $n-2$ đỉnh còn lại.

Ta nói một tập đỉnh $T$ **tách** các đỉnh $s$ và $t$, nếu sau khi xóa tất cả các đỉnh trong $T$ khỏi đồ thị $G$, các đỉnh nằm ở các thành phần liên thông khác nhau.

Rõ ràng, độ liên thông đỉnh của một đồ thị bằng kích thước nhỏ nhất của tập như vậy tách hai đỉnh $s$ và $t$, lấy trên tất cả các cặp $(s, t)$ có thể.

## Các tính chất { #properties }

### Bất đẳng thức Whitney { #the-whitney-inequalities }

**Bất đẳng thức Whitney** (1932) cho quan hệ giữa độ liên thông cạnh $\lambda$, độ liên thông đỉnh $\kappa$ và bậc nhỏ nhất của mọi đỉnh trong đồ thị $\delta$:

$$\kappa \le \lambda \le \delta$$

Trực giác, nếu ta có một tập cạnh có kích thước $\lambda$ làm đồ thị mất liên thông, ta có thể chọn một trong hai đầu mút của mỗi cạnh, và tạo một tập đỉnh cũng làm đồ thị mất liên thông.
Và tập này có kích thước $\le \lambda$.

Và nếu ta lấy đỉnh có bậc nhỏ nhất $\delta$, và xóa tất cả các cạnh nối với nó, thì ta cũng thu được một đồ thị mất liên thông.
Do đó có bất đẳng thức thứ hai $\lambda \le \delta$.

Điều thú vị cần lưu ý là các bất đẳng thức Whitney không thể được cải thiện:
tức là với bất kỳ bộ ba số nào thỏa mãn bất đẳng thức này đều tồn tại ít nhất một đồ thị tương ứng.
Một đồ thị như vậy có thể được dựng theo cách sau:
Đồ thị sẽ gồm $2(\delta + 1)$ đỉnh, $\delta + 1$ đỉnh đầu tiên tạo thành một clique (mọi cặp đỉnh được nối bởi cạnh), và $\delta + 1$ đỉnh thứ hai tạo thành một clique thứ hai.
Ngoài ra ta nối hai clique bằng $\lambda$ cạnh, sao cho nó sử dụng $\lambda$ đỉnh khác nhau trong clique thứ nhất, và chỉ $\kappa$ đỉnh trong clique thứ hai.
Đồ thị thu được sẽ có ba đặc trưng đó.

### Định lý Ford-Fulkerson { #the-ford-fulkerson-theorem }

**Định lý Ford-Fulkerson** ngụ ý rằng số đường đi không chung cạnh lớn nhất nối hai đỉnh, bằng số cạnh tối thiểu tách hai đỉnh đó.

## Tính các giá trị { #computing-the-values }

### Độ liên thông cạnh dùng dòng chảy cực đại { #edge-connectivity-using-maximum-flow }

Phương pháp này dựa trên định lý Ford-Fulkerson.

Ta duyệt qua tất cả các cặp đỉnh $(s, t)$ và giữa mỗi cặp ta tìm số đường đi không chung lớn nhất giữa chúng.
Giá trị này có thể được tìm bằng thuật toán dòng chảy cực đại:
ta dùng $s$ làm nguồn, $t$ làm bể, và gán cho mỗi cạnh sức chứa bằng $1$.
Khi đó dòng chảy cực đại chính là số đường đi không chung.

Độ phức tạp của thuật toán dùng [Edmonds-Karp](../graph/edmonds_karp.md) là $O(V^2 V E^2) = O(V^3 E^2)$.
Nhưng cần lưu ý rằng con số này bao gồm một hệ số ẩn, vì thực tế gần như không thể tạo ra đồ thị sao cho thuật toán dòng chảy cực đại chạy chậm với mọi nguồn và bể.
Đặc biệt, thuật toán sẽ chạy khá nhanh đối với đồ thị ngẫu nhiên.

### Thuật toán đặc biệt cho độ liên thông cạnh { #special-algorithm-for-edge-connectivity }

Bài toán tìm độ liên thông cạnh tương đương với bài toán tìm **lát cắt nhỏ nhất toàn cục**.

Các thuật toán đặc biệt đã được phát triển cho bài toán này.
Một trong số đó là [thuật toán Stoer-Wagner](stoer_wagner_mincut.md), chạy trong thời gian $O(V^3)$ hoặc $O(V E + V^2 \log V)$.

### Độ liên thông đỉnh { #vertex-connectivity_1 }

Lại một lần nữa, ta duyệt qua tất cả các cặp đỉnh $s$ và $t$, và với mỗi cặp ta tìm số đỉnh tối thiểu tách $s$ và $t$.

Bằng cách này, ta có thể áp dụng cùng cách tiếp cận dòng chảy cực đại như đã mô tả ở các phần trước.

Ta tách mỗi đỉnh $x$ với $x \neq s$ và $x \neq t$ thành hai đỉnh $x_1$ và $x_2$.
Ta nối hai đỉnh này bằng một cạnh có hướng $(x_1, x_2)$ với sức chứa $1$, và thay mọi cạnh $(u, v)$ bằng hai cạnh có hướng $(u_2, v_1)$ và $(v_2, u_1)$, cả hai đều có sức chứa 1.
Theo cách dựng, giá trị của dòng chảy cực đại sẽ bằng số đỉnh tối thiểu cần thiết để tách $s$ và $t$.

Cách tiếp cận này có cùng độ phức tạp với cách tiếp cận dòng chảy để tìm độ liên thông cạnh.
