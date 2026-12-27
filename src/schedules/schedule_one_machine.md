---
tags:
  - Translated
e_maxx_link: johnson_problem_1
---

# Lập lịch các công việc trên một máy { #scheduling-jobs-on-one-machine }

Bài toán này là tìm lịch trình tối ưu cho $n$ công việc trên một máy duy nhất, nếu công việc $i$ có thể được xử lý trong thời gian $t_i$, nhưng phải trả một khoản phạt $f_i(t)$ cho $t$ giây chờ đợi trước khi xử lý công việc.

Như vậy bài toán yêu cầu tìm một hoán vị của các công việc sao cho tổng khoản phạt là nhỏ nhất.
Nếu ta ký hiệu hoán vị các công việc bởi $\pi$ ($\pi_1$ là công việc được xử lý đầu tiên, $\pi_2$ là công việc thứ hai, v.v.), thì tổng khoản phạt bằng:

$$F(\pi) = f_{\pi_1}(0) + f_{\pi_2}(t_{\pi_1}) + f_{\pi_3}(t_{\pi_1} + t_{\pi_2}) + \dots + f_{\pi_n}\left(\sum_{i=1}^{n-1} t_{\pi_i}\right)$$

## Lời giải cho các trường hợp đặc biệt { #solutions-for-special-cases }

### Hàm phạt tuyến tính { #linear-penalty-functions }

Trước hết ta sẽ giải bài toán trong trường hợp tất cả các hàm phạt $f_i(t)$ là tuyến tính, tức là chúng có dạng $f_i(t) = c_i \cdot t$, trong đó $c_i$ là một số không âm.
Lưu ý rằng các hàm này không có số hạng hằng.
Nếu có, ta có thể cộng tất cả các số hạng hằng lại và giải bài toán không chứa chúng.

Hãy cố định một hoán vị $\pi$, và lấy một chỉ số $i = 1 \dots n-1$.
Gọi hoán vị $\pi'$ bằng hoán vị $\pi$ với hai phần tử $i$ và $i+1$ được đổi chỗ cho nhau.
Hãy xem khoản phạt thay đổi bao nhiêu.

$$F(\pi') - F(\pi) =$$

Dễ thấy rằng các thay đổi chỉ xảy ra ở số hạng thứ $i$ và thứ $(i+1)$:

$$\begin{align}
&= c_{\pi_i'} \cdot \sum_{k = 1}^{i-1} t_{\pi_k'} + c_{\pi_{i+1}'} \cdot \sum_{k = 1}^i t_{\pi_k'} - c_{\pi_i} \cdot \sum_{k = 1}^{i-1} t_{\pi_k} - c_{\pi_{i+1}} \cdot \sum_{k = 1}^i t_{\pi_k} \\
&= c_{\pi_{i+1}} \cdot \sum_{k = 1}^{i-1} t_{\pi_k'} + c_{\pi_i} \cdot \sum_{k = 1}^i t_{\pi_k'} - c_{\pi_i} \cdot \sum_{k = 1}^{i-1} t_{\pi_k} - c_{\pi_{i+1}} \cdot \sum_{k = 1}^i t_{\pi_k} \\
&= c_{\pi_i} \cdot t_{\pi_{i+1}} - c_{\pi_{i+1}} \cdot t_{\pi_i}
\end{align}$$

Dễ thấy rằng nếu lịch trình $\pi$ là tối ưu, thì bất kỳ thay đổi nào trong nó cũng dẫn đến khoản phạt tăng (hoặc không đổi), do đó đối với lịch trình tối ưu ta có thể viết điều kiện sau:

$$c_{\pi_{i}} \cdot t_{\pi_{i+1}} - c_{\pi_{i+1}} \cdot t_{\pi_i} \ge 0 \quad \forall i = 1 \dots n-1$$

Và sau khi biến đổi, ta được:

$$\frac{c_{\pi_i}}{t_{\pi_i}} \ge \frac{c_{\pi_{i+1}}}{t_{\pi_{i+1}}} \quad \forall i = 1 \dots n-1$$

Như vậy ta thu được **lịch trình tối ưu** bằng cách đơn giản **sắp xếp** các công việc theo tỉ số $\frac{c_i}{t_i}$ theo thứ tự không tăng.

Cần lưu ý rằng ta đã dựng thuật toán này bằng cái gọi là **phương pháp hoán vị**:
ta thử đổi chỗ hai phần tử kề nhau, tính xem khoản phạt thay đổi bao nhiêu, rồi suy ra thuật toán tìm nghiệm tối ưu.

### Hàm phạt mũ { #exponential-penalty-function }

Cho hàm phạt có dạng:

$$f_i(t) = c_i \cdot e^{\alpha \cdot t},$$

trong đó tất cả các số $c_i$ là không âm và hằng số $\alpha$ là dương.

Bằng cách áp dụng phương pháp hoán vị, dễ dàng xác định rằng các công việc phải được sắp xếp theo thứ tự không tăng của giá trị:

$$v_i = \frac{1 - e^{\alpha \cdot t_i}}{c_i}$$

### Hàm phạt đơn điệu giống nhau { #identical-monotone-penalty-function }

Trong trường hợp này ta xét trường hợp tất cả $f_i(t)$ bằng nhau, và hàm này là hàm đơn điệu tăng.

Rõ ràng trong trường hợp này hoán vị tối ưu là sắp xếp các công việc theo thời gian xử lý $t_i$ không giảm.

## Định lý Livshits-Kladov { #the-livshits-kladov-theorem }

Định lý Livshits-Kladov khẳng định rằng phương pháp hoán vị chỉ áp dụng được cho ba trường hợp đã nêu ở trên, tức là:

- Trường hợp tuyến tính: $f_i(t) = c_i(t) + d_i$, trong đó $c_i$ là các hằng số không âm,
- Trường hợp mũ: $f_i(t) = c_i \cdot e_{\alpha \cdot t} + d_i$, trong đó $c_i$ và $\alpha$ là các hằng số dương,
- Trường hợp giống nhau: $f_i(t) = \phi(t)$, trong đó $\phi$ là một hàm đơn điệu tăng.

<!-- vi:them -->
> **Ghi chú của người dịch:** Ở trường hợp mũ, nguồn viết $e_{\alpha \cdot t}$; đúng ra phải là $e^{\alpha \cdot t}$.
<!-- /vi:them -->

Trong tất cả các trường hợp khác, phương pháp không thể áp dụng.

Định lý được chứng minh dưới giả thiết rằng các hàm phạt đủ trơn (đạo hàm bậc ba tồn tại).

Trong cả ba trường hợp, ta áp dụng phương pháp hoán vị, qua đó lịch trình tối ưu mong muốn có thể được tìm bằng cách sắp xếp, tức là trong thời gian $O(n \log n)$.
