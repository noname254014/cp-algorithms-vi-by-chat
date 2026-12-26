---
tags:
  - Translated
e_maxx_link: johnson_problem_2
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/schedules/schedule_two_machines.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Lập lịch các công việc trên hai máy

Bài toán này là tìm lịch trình tối ưu cho $n$ công việc trên hai máy.
Mỗi công việc trước hết phải được xử lý trên máy thứ nhất, và sau đó trên máy thứ hai.
Công việc thứ $i$ mất thời gian $a_i$ trên máy thứ nhất, và thời gian $b_i$ trên máy thứ hai.
Mỗi máy chỉ có thể xử lý một công việc tại một thời điểm.

Ta muốn tìm thứ tự tối ưu của các công việc, sao cho thời gian xử lý cuối cùng là nhỏ nhất có thể.

Lời giải được bàn ở đây được gọi là quy tắc Johnson (đặt theo tên S. M. Johnson).

Đáng lưu ý rằng bài toán trở nên NP-đầy đủ nếu ta có nhiều hơn hai máy.

## Dựng thuật toán

Trước tiên, lưu ý rằng ta có thể giả sử thứ tự các công việc cho máy thứ nhất và máy thứ hai phải trùng nhau.
Thực tế, vì các công việc cho máy thứ hai trở nên sẵn sàng sau khi chúng được xử lý trên máy thứ nhất, và nếu có nhiều công việc sẵn sàng cho máy thứ hai, thì thời gian xử lý sẽ bằng tổng các $b_i$ của chúng, bất kể thứ tự của chúng.
Vì vậy chỉ có lợi khi gửi các công việc đến máy thứ hai theo cùng thứ tự như ta đã gửi chúng đến máy thứ nhất.

Xét thứ tự các công việc trùng với thứ tự đầu vào $1, 2, \dots, n$.

Ta ký hiệu $x_i$ là **thời gian nhàn rỗi** của máy thứ hai ngay trước khi xử lý công việc $i$.
Mục tiêu của ta là **tối thiểu hóa tổng thời gian nhàn rỗi**:

$$F(x) = \sum x_i ~ \rightarrow \min$$

Với công việc thứ nhất, ta có $x_1 = a_1$.
Với công việc thứ hai, vì nó được gửi đến máy tại thời điểm $a_1 + a_2$, và máy thứ hai rảnh lúc $x_1 + b_1$, ta có $x_2 = \max\left((a_1 + a_2) - (x_1 + b_1), 0\right)$.
Nói chung ta có phương trình:

$$x_k = \max\left(\sum_{i=1}^k a_i - \sum_{i=1}^{k-1} b_i - \sum_{i=1}^{k-1} x_i, 0 \right)$$

Bây giờ ta có thể tính **tổng thời gian nhàn rỗi** $F(x)$.
Người ta khẳng định nó có dạng

$$F(x) = \max_{k=1 \dots n} K_i,$$

trong đó

$$K_i = \sum_{i=1}^k a_i - \sum_{i=1}^{k-1} b_i.$$

Điều này có thể dễ dàng kiểm chứng bằng quy nạp.

Bây giờ ta dùng **phương pháp hoán vị**:
ta sẽ đổi chỗ hai công việc kề nhau $j$ và $j+1$ và xem điều này thay đổi tổng thời gian nhàn rỗi như thế nào.

Theo dạng của biểu thức $K_i$, rõ ràng chỉ $K_j$ và $K_{j+1}$ thay đổi, ta ký hiệu các giá trị mới của chúng là $K_j'$ và $K_{j+1}'$.

Nếu sự thay đổi thứ tự này của các công việc $j$ và $j+1$ làm tăng tổng thời gian nhàn rỗi, thì phải có:

$$\max(K_j, K_{j+1}) \le \max(K_j', K_{j+1}')$$

(Đổi chỗ hai công việc cũng có thể không ảnh hưởng gì.
Điều kiện trên chỉ là điều kiện đủ, không phải điều kiện cần.)

Sau khi trừ $\sum_{i=1}^{j+1} a_i - \sum_{i=1}^{j-1} b_i$ khỏi cả hai vế của bất đẳng thức, ta được:

$$\max(-a_{j+1}, -b_j) \le \max(-b_{j+1}, -a_j)$$

Và sau khi bỏ các dấu âm:

$$\min(a_j, b_{j+1}) \le \min(b_j, a_{j+1})$$

Như vậy ta thu được một **bộ so sánh**:
bằng cách sắp xếp các công việc theo nó, ta thu được thứ tự tối ưu của các công việc, trong đó không có hai công việc nào có thể đổi chỗ để cải thiện thời gian cuối cùng.

Tuy nhiên bạn có thể **đơn giản hóa** việc sắp xếp hơn nữa, nếu nhìn bộ so sánh từ một góc khác.
Bộ so sánh có thể được diễn giải như sau:
Nếu ta có bốn thời gian $(a_j, a_{j+1}, b_j, b_{j+1})$, và giá trị nhỏ nhất trong số đó là thời gian tương ứng với máy thứ nhất, thì công việc tương ứng phải được làm trước.
Nếu thời gian nhỏ nhất là thời gian của máy thứ hai, thì nó phải được làm sau.
Vậy ta có thể sắp xếp các công việc theo $\min(a_i, b_i)$, và nếu thời gian xử lý của công việc hiện tại trên máy thứ nhất nhỏ hơn thời gian xử lý trên máy thứ hai, thì công việc này phải được làm trước tất cả các công việc còn lại, và ngược lại sau tất cả các công việc còn lại.

Dù sao đi nữa, hóa ra theo quy tắc Johnson ta có thể giải bài toán bằng cách sắp xếp các công việc, và như vậy đạt độ phức tạp thời gian $O(n \log n)$.

## Cài đặt

Ở đây ta cài đặt biến thể thứ hai của thuật toán đã mô tả.

```{.cpp file=johnsons_rule}
struct Job {
    int a, b, idx;

    bool operator<(Job o) const {
        return min(a, b) < min(o.a, o.b);
    }
};

vector<Job> johnsons_rule(vector<Job> jobs) {
    sort(jobs.begin(), jobs.end());
    vector<Job> a, b;
    for (Job j : jobs) {
        if (j.a < j.b)
            a.push_back(j);
        else
            b.push_back(j);
    }
    a.insert(a.end(), b.rbegin(), b.rend());
    return a;
}

pair<int, int> finish_times(vector<Job> const& jobs) {
    int t1 = 0, t2 = 0;
    for (Job j : jobs) {
        t1 += j.a;
        t2 = max(t2, t1) + j.b;
    }
    return make_pair(t1, t2);
}
```

Tất cả thông tin về mỗi công việc được lưu trong struct.
Hàm thứ nhất sắp xếp tất cả các công việc và tính lịch trình tối ưu.
Hàm thứ hai tính thời gian hoàn thành của cả hai máy khi cho một lịch trình.
