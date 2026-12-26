---
tags:
  - Translated
e_maxx_link: dijkstra_sparse
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/dijkstra_sparse.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Dijkstra trên đồ thị thưa

Đối với phát biểu bài toán, thuật toán kèm cài đặt và chứng minh có thể được tìm trong bài viết [Thuật toán Dijkstra](dijkstra.md).

## Thuật toán

Như đã nhắc lại trong phần suy ra độ phức tạp của thuật toán Dijkstra, ta đã dùng hai yếu tố:
thời gian tìm đỉnh chưa được đánh dấu có khoảng cách nhỏ nhất $d[v]$, và thời gian của phép thư giãn, tức là thời gian thay đổi các giá trị $d[\text{to}]$.

Trong cài đặt đơn giản nhất, các phép toán này yêu cầu thời gian $O(n)$ và $O(1)$.
Vì vậy, vì ta thực hiện phép toán thứ nhất $O(n)$ lần, và phép toán thứ hai $O(m)$ lần, ta thu được độ phức tạp $O(n^2 + m)$.

Rõ ràng, độ phức tạp này là tối ưu cho đồ thị dày, tức là khi $m \approx n^2$.
Tuy nhiên trong các đồ thị thưa, khi $m$ nhỏ hơn nhiều so với số cạnh tối đa $n^2$, độ phức tạp trở nên kém tối ưu hơn vì hạng thứ nhất.
Do đó cần cải thiện thời gian thực thi của phép toán thứ nhất (và tất nhiên mà không ảnh hưởng nhiều đến phép toán thứ hai).

Để đạt được điều đó, ta có thể dùng một biến thể của nhiều cấu trúc dữ liệu phụ trợ.
Hiệu quả nhất là **heap Fibonacci**, cho phép phép toán thứ nhất chạy trong $O(\log n)$, và phép toán thứ hai trong $O(1)$.
Vì vậy ta sẽ thu được độ phức tạp $O(n \log n + m)$ cho thuật toán Dijkstra, đây cũng là cận dưới lý thuyết cho bài toán tìm đường đi ngắn nhất.
Vậy thuật toán này chạy tối ưu, và heap Fibonacci là cấu trúc dữ liệu tối ưu.
Không tồn tại cấu trúc dữ liệu nào có thể thực hiện cả hai phép toán trong $O(1)$, vì điều đó cũng sẽ cho phép sắp xếp một danh sách các số ngẫu nhiên trong thời gian tuyến tính, điều không thể.
Thú vị là tồn tại một thuật toán của Thorup tìm đường đi ngắn nhất trong thời gian $O(m)$, tuy nhiên nó chỉ hoạt động cho các trọng số nguyên, và dùng một ý tưởng hoàn toàn khác.
Vậy điều này không dẫn đến mâu thuẫn nào.
Heap Fibonacci cung cấp độ phức tạp tối ưu cho bài toán này.
Tuy nhiên chúng khá phức tạp để cài đặt, và cũng có hằng số ẩn khá lớn.

Như một thỏa hiệp, bạn có thể dùng các cấu trúc dữ liệu thực hiện cả hai loại phép toán (trích xuất phần tử nhỏ nhất và cập nhật một phần tử) trong $O(\log n)$.
Khi đó độ phức tạp của thuật toán Dijkstra là $O(n \log n + m \log n) = O(m \log n)$.

C++ cung cấp hai cấu trúc dữ liệu như vậy: `set` và `priority_queue`.
Cái thứ nhất dựa trên cây đỏ-đen, và cái thứ hai dựa trên heap.
Vì vậy `priority_queue` có hằng số ẩn nhỏ hơn, nhưng cũng có một nhược điểm:
nó không hỗ trợ phép toán xóa một phần tử.
Vì điều này ta cần làm một “giải pháp thay thế”, thực chất dẫn đến hệ số $\log m$ hơi tệ hơn thay vì $\log n$ (mặc dù về độ phức tạp chúng giống nhau).

## Cài đặt

### set

Hãy bắt đầu với container `set`.
Vì ta cần lưu các đỉnh được sắp xếp theo các giá trị $d[]$ của chúng, nó thuận tiện để lưu các cặp thực tế: khoảng cách và chỉ số của đỉnh.
Kết quả là trong `set` các cặp được sắp xếp tự động theo khoảng cách của chúng.

```{.cpp file=dijkstra_sparse_set}
const int INF = 1000000000;
vector<vector<pair<int, int>>> adj;

void dijkstra(int s, vector<int> & d, vector<int> & p) {
    int n = adj.size();
    d.assign(n, INF);
    p.assign(n, -1);

    d[s] = 0;
    set<pair<int, int>> q;
    q.insert({0, s});
    while (!q.empty()) {
        int v = q.begin()->second;
        q.erase(q.begin());

        for (auto edge : adj[v]) {
            int to = edge.first;
            int len = edge.second;
            
            if (d[v] + len < d[to]) {
                q.erase({d[to], to});
                d[to] = d[v] + len;
                p[to] = v;
                q.insert({d[to], to});
            }
        }
    }
}
```

Ta không còn cần mảng $u[]$ từ cài đặt thuật toán Dijkstra thông thường nữa.
Ta sẽ dùng `set` để lưu thông tin đó, và cũng tìm đỉnh có khoảng cách ngắn nhất bằng nó.
Nó hoạt động giống một hàng đợi.
Vòng lặp chính thực thi cho đến khi không còn đỉnh nào trong set/hàng đợi.
Một đỉnh có khoảng cách nhỏ nhất được trích xuất, và với mỗi phép thư giãn thành công ta trước tiên xóa cặp cũ, rồi sau phép thư giãn thêm cặp mới vào hàng đợi.

### priority_queue

Sự khác biệt chính so với cài đặt dùng `set` là trong nhiều ngôn ngữ, bao gồm C++, ta không thể xóa các phần tử khỏi `priority_queue` (mặc dù các heap về mặt lý thuyết có thể hỗ trợ phép toán đó).
Vì vậy ta phải dùng một giải pháp thay thế:
Ta đơn giản không xóa cặp cũ khỏi hàng đợi.
Kết quả là một đỉnh có thể xuất hiện nhiều lần với các khoảng cách khác nhau trong hàng đợi cùng một lúc.
Trong số các cặp này ta chỉ quan tâm đến các cặp mà phần tử đầu tiên bằng giá trị tương ứng trong $d[]$, tất cả các cặp khác là cũ.
Vì vậy ta cần thực hiện một sửa đổi nhỏ:
ở đầu mỗi vòng lặp, sau khi trích xuất cặp tiếp theo, ta kiểm tra xem nó là cặp quan trọng hay nó đã là cặp cũ và đã được xử lý.
Phép kiểm tra này là quan trọng, nếu không độ phức tạp có thể tăng lên đến $O(n m)$.

Theo mặc định, `priority_queue` sắp xếp các phần tử theo thứ tự giảm dần.
Để làm cho nó sắp xếp các phần tử theo thứ tự tăng dần, ta có thể hoặc lưu các khoảng cách bị phủ định trong nó, hoặc truyền cho nó một hàm sắp xếp khác.
Ta sẽ làm cách thứ hai.

```{.cpp file=dijkstra_sparse_pq}
const int INF = 1000000000;
vector<vector<pair<int, int>>> adj;

void dijkstra(int s, vector<int> & d, vector<int> & p) {
    int n = adj.size();
    d.assign(n, INF);
    p.assign(n, -1);

    d[s] = 0;
    using pii = pair<int, int>;
    priority_queue<pii, vector<pii>, greater<pii>> q;
    q.push({0, s});
    while (!q.empty()) {
        int v = q.top().second;
        int d_v = q.top().first;
        q.pop();
        if (d_v != d[v])
            continue;

        for (auto edge : adj[v]) {
            int to = edge.first;
            int len = edge.second;
            
            if (d[v] + len < d[to]) {
                d[to] = d[v] + len;
                p[to] = v;
                q.push({d[to], to});
            }
        }
    }
}
```

Trong thực tế, phiên bản `priority_queue` nhanh hơn một chút so với phiên bản dùng `set`.

Thú vị là một [báo cáo kỹ thuật năm 2007](https://www3.cs.stonybrook.edu/~rezaul/papers/TR-07-54.pdf) kết luận rằng biến thể của thuật toán không dùng các phép toán decrease-key chạy nhanh hơn biến thể có decrease-key, với khoảng cách hiệu năng lớn hơn cho các đồ thị thưa.

### Loại bỏ các cặp

Bạn có thể cải thiện hiệu năng thêm một chút nếu không lưu các cặp trong các container, mà chỉ lưu các chỉ số đỉnh.
Trong trường hợp này ta phải nạp chồng toán tử so sánh:
nó phải so sánh hai đỉnh bằng cách dùng các khoảng cách được lưu trong $d[]$.

Kết quả của phép thư giãn, khoảng cách của một số đỉnh sẽ thay đổi.
Tuy nhiên cấu trúc dữ liệu sẽ không tự sắp xếp lại.
Thực tế, thay đổi khoảng cách của các đỉnh trong hàng đợi, có thể phá hủy cấu trúc dữ liệu.
Như trước, ta cần xóa đỉnh trước khi thư giãn nó, rồi chèn lại nó sau đó.

Vì ta chỉ có thể xóa khỏi `set`, tối ưu này chỉ áp dụng được cho phương pháp `set`, và không hoạt động với cài đặt `priority_queue`.
Trong thực tế điều này tăng hiệu năng đáng kể, đặc biệt khi các kiểu dữ liệu lớn hơn được dùng để lưu khoảng cách, như `long long` hoặc `double`.
