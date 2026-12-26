---
tags:
  - Translated
e_maxx_link: preflow_push
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/push-relabel.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Dòng chảy cực đại — Thuật toán đẩy-nhãn (push-relabel)

Thuật toán đẩy-nhãn (hoặc còn được biết đến là thuật toán tiền dòng chảy-đẩy) là một thuật toán để tính dòng chảy cực đại của một mạng dòng chảy.
Định nghĩa chính xác của bài toán mà ta muốn giải có thể được tìm trong bài viết [Dòng chảy cực đại — Ford-Fulkerson và Edmonds-Karp](edmonds_karp.md).

Trong bài viết này ta sẽ xét việc giải bài toán bằng cách đẩy một tiền dòng chảy qua mạng, sẽ chạy trong thời gian $O(V^4)$, hay chính xác hơn là $O(V^2 E)$.
Thuật toán được Andrew Goldberg và Robert Tarjan thiết kế vào năm 1985.

## Các định nghĩa

Trong quá trình thuật toán ta sẽ phải xử lý một **tiền dòng chảy** - tức là một hàm $f$ tương tự hàm dòng chảy, nhưng không nhất thiết thỏa mãn ràng buộc bảo toàn dòng chảy.
Đối với nó chỉ các ràng buộc

$$0 \le f(e) \le c(e)$$

và

$$\sum_{(v, u) \in E} f((v, u)) \ge \sum_{(u, v) \in E} f((u, v))$$

phải đúng.

Vậy có thể xảy ra một đỉnh nào đó nhận nhiều dòng chảy hơn số nó phân phối.
Ta nói rằng đỉnh này có một lượng dòng chảy thừa nào đó, và định nghĩa lượng của nó bằng hàm **thừa** $x(u) =\sum_{(v, u) \in E} f((v, u)) - \sum_{(u, v) \in E} f((u, v))$.

Cũng giống như hàm dòng chảy, ta có thể định nghĩa các sức chứa dư và đồ thị dư với hàm tiền dòng chảy.

Thuật toán sẽ bắt đầu với một tiền dòng chảy ban đầu (một số đỉnh có thừa), và trong quá trình thực thi tiền dòng chảy sẽ được xử lý và sửa đổi.
Cho trước một số chi tiết, thuật toán sẽ chọn một đỉnh có thừa, và đẩy phần thừa sang các đỉnh kề.
Nó sẽ lặp lại điều này cho đến khi tất cả các đỉnh, ngoại trừ nguồn và bể, đều không còn thừa.
Dễ dàng thấy rằng, một tiền dòng chảy không có thừa là một dòng chảy hợp lệ.
Điều này làm cho thuật toán kết thúc với một dòng chảy thực tế.

Vẫn còn hai vấn đề, ta phải giải quyết.
Thứ nhất, làm sao ta đảm bảo rằng nó thực sự kết thúc?
Và thứ hai, làm sao ta đảm bảo rằng nó thực sự cho ta một dòng chảy cực đại, chứ không chỉ là một dòng chảy ngẫu nhiên nào đó?

Để giải các bài toán này ta cần sự giúp đỡ của một hàm khác, cụ thể là các hàm **nhãn** $h$, thường cũng được gọi là hàm **chiều cao**, gán cho mỗi đỉnh một số nguyên.
Ta gọi một nhãn là hợp lệ, nếu $h(s) = |V|$, $h(t) = 0$, và $h(u) \le h(v) + 1$ nếu có một cạnh $(u, v)$ trong đồ thị dư - tức là cạnh $(u, v)$ có sức chứa dương trong đồ thị dư.
Nói cách khác, nếu có thể tăng dòng chảy từ $u$ sang $v$, thì chiều cao của $v$ nhiều nhất nhỏ hơn chiều cao của $u$ một đơn vị, nhưng nó có thể bằng hoặc thậm chí cao hơn.

Điều quan trọng cần lưu ý là, nếu tồn tại một hàm nhãn hợp lệ, thì không tồn tại đường đi tăng cường từ $s$ đến $t$ trong đồ thị dư.
Vì đường đi như vậy sẽ có độ dài tối đa $|V| - 1$ cạnh, và mỗi cạnh chỉ có thể giảm chiều cao tối đa một đơn vị, điều không thể nếu chiều cao đầu tiên là $h(s) = |V|$ và chiều cao cuối cùng là $h(t) = 0$.

Dùng hàm nhãn này ta có thể phát biểu chiến lược của thuật toán đẩy-nhãn:
Ta bắt đầu với một tiền dòng chảy hợp lệ và một hàm nhãn hợp lệ.
Ở mỗi bước ta đẩy một lượng thừa giữa các đỉnh, và cập nhật các nhãn của các đỉnh.
Ta phải đảm bảo rằng sau mỗi bước tiền dòng chảy và nhãn vẫn hợp lệ.
Sau đó nếu thuật toán xác định, tiền dòng chảy là một dòng chảy hợp lệ.
Và vì ta cũng có một nhãn hợp lệ, không tồn tại đường đi nào giữa $s$ và $t$ trong đồ thị dư, nghĩa là dòng chảy thực ra là một dòng chảy cực đại.

Nếu ta so sánh thuật toán Ford-Fulkerson với thuật toán đẩy-nhãn, có vẻ như các thuật toán là đối ngẫu của nhau.
Thuật toán Ford-Fulkerson luôn giữ một dòng chảy hợp lệ và cải thiện nó cho đến khi không còn tồn tại đường đi tăng cường, trong khi trong thuật toán đẩy-nhãn không tồn tại đường đi tăng cường ở bất kỳ thời điểm nào, và ta sẽ cải thiện tiền dòng chảy cho đến khi nó là một dòng chảy hợp lệ.

## Thuật toán

Trước tiên ta phải khởi tạo đồ thị với một tiền dòng chảy hợp lệ và hàm nhãn.

Dùng tiền dòng chảy rỗng - như được làm trong thuật toán Ford-Fulkerson - là không thể, vì khi đó sẽ có một đường đi tăng cường và điều này ngụ ý rằng không tồn tại nhãn hợp lệ.
Vì vậy ta sẽ khởi tạo mỗi cạnh đi ra từ $s$ với sức chứa tối đa của nó: $f((s, u)) = c((s, u))$.
Và tất cả các cạnh khác với 0.
Trong trường hợp này tồn tại một nhãn hợp lệ, cụ thể là $h(s) = |V|$ cho đỉnh nguồn và $h(u) = 0$ cho tất cả các đỉnh khác.

Bây giờ hãy mô tả hai phép toán chi tiết hơn.

Với phép toán `push` ta cố đẩy nhiều dòng chảy thừa nhất có thể từ một đỉnh $u$ sang một đỉnh kề $v$.
Ta có một quy tắc: ta chỉ được phép đẩy dòng chảy từ $u$ sang $v$ nếu $h(u) = h(v) + 1$.
Nói một cách dễ hiểu, dòng chảy thừa phải chảy xuống dưới, nhưng không quá dốc.
Tất nhiên ta chỉ có thể đẩy $\min(x(u), c((u, v)) - f((u, v)))$ dòng chảy.

Nếu một đỉnh có thừa, nhưng không thể đẩy phần thừa sang bất kỳ đỉnh kề nào, thì ta cần tăng chiều cao của đỉnh này.
Ta gọi phép toán này là `relabel`.
Ta sẽ tăng nó nhiều nhất có thể, trong khi vẫn duy trì tính hợp lệ của nhãn.

Tóm lại, thuật toán trong ngắn gọn là:
Ta khởi tạo một tiền dòng chảy hợp lệ và một nhãn hợp lệ.
Trong khi ta có thể thực hiện các phép toán push hoặc relabel, ta thực hiện chúng.
Sau đó tiền dòng chảy thực ra là một dòng chảy và ta trả về nó.

## Độ phức tạp

Dễ dàng chỉ ra rằng nhãn tối đa của một đỉnh là $2|V| - 1$.
Ở điểm này tất cả phần thừa còn lại có thể và sẽ được đẩy ngược về nguồn.
Điều này cho tối đa $O(V^2)$ phép toán relabel.

Cũng có thể chỉ ra rằng sẽ có tối đa $O(V E)$ các lần push bão hòa (một lần push sử dụng toàn bộ sức chứa của cạnh) và tối đa $O(V^2 E)$ các lần push không bão hòa (một lần push không sử dụng hết sức chứa của cạnh) được thực hiện.
Nếu ta chọn một cấu trúc dữ liệu cho phép tìm đỉnh tiếp theo có thừa trong thời gian $O(1)$, thì độ phức tạp tổng của thuật toán là $O(V^2 E)$.

## Cài đặt

```{.cpp file=push_relabel}
const int inf = 1000000000;

int n;
vector<vector<int>> capacity, flow;
vector<int> height, excess, seen;
queue<int> excess_vertices;

void push(int u, int v) {
    int d = min(excess[u], capacity[u][v] - flow[u][v]);
    flow[u][v] += d;
    flow[v][u] -= d;
    excess[u] -= d;
    excess[v] += d;
    if (d && excess[v] == d)
        excess_vertices.push(v);
}

void relabel(int u) {
    int d = inf;
    for (int i = 0; i < n; i++) {
        if (capacity[u][i] - flow[u][i] > 0)
            d = min(d, height[i]);
    }
    if (d < inf)
        height[u] = d + 1;
}

void discharge(int u) {
    while (excess[u] > 0) {
        if (seen[u] < n) {
            int v = seen[u];
            if (capacity[u][v] - flow[u][v] > 0 && height[u] > height[v])
                push(u, v);
            else 
                seen[u]++;
        } else {
            relabel(u);
            seen[u] = 0;
        }
    }
}

int max_flow(int s, int t) {
    height.assign(n, 0);
    height[s] = n;
    flow.assign(n, vector<int>(n, 0));
    excess.assign(n, 0);
    excess[s] = inf;
    for (int i = 0; i < n; i++) {
    	if (i != s)
	        push(s, i);
    }
    seen.assign(n, 0);

    while (!excess_vertices.empty()) {
        int u = excess_vertices.front();
        excess_vertices.pop();
        if (u != s && u != t)
            discharge(u);
    }

    int max_flow = 0;
    for (int i = 0; i < n; i++)
        max_flow += flow[i][t];
    return max_flow;
}
```

Ở đây ta dùng hàng đợi `excess_vertices` để lưu tất cả các đỉnh hiện tại có thừa.
Bằng cách đó ta có thể chọn đỉnh tiếp theo cho một phép toán push hoặc relabel trong thời gian hằng.

Và để đảm bảo rằng ta không tốn quá nhiều thời gian tìm đỉnh kề mà ta có thể đẩy, ta dùng một cấu trúc dữ liệu gọi là **current-arc**.
Về cơ bản ta sẽ duyệt qua các cạnh theo thứ tự vòng tròn và luôn lưu cạnh cuối cùng mà ta đã dùng.
Bằng cách này, với một giá trị nhãn nhất định, ta sẽ chỉ chuyển cạnh hiện tại $O(n)$ lần.
Và vì việc relabel đã mất $O(n)$ thời gian, ta không làm độ phức tạp xấu đi.
