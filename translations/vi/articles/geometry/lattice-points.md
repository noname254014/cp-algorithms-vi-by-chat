---
tags:
  - Original
---

> **B?n d?ch:** [B?i g?c](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/geometry/lattice-points.md); gi?y ph?p [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Điểm mạng bên trong đa giác không mạng

Đối với đa giác mạng có công thức Pick để liệt kê các điểm mạng bên trong đa giác.
Còn đa giác có đỉnh tùy ý thì sao?

Hãy xử lý từng cạnh của đa giác một cách riêng lẻ và sau đó chúng ta có thể tổng hợp số lượng điểm lưới dưới mỗi cạnh xem xét hướng của nó để chọn một dấu (như khi tính diện tích của đa giác bằng hình thang).

Trước hết chúng ta nên lưu ý rằng nếu cạnh hiện tại có điểm cuối trong $A=(x_1;y_1)$ và $B=(x_2;y_2)$ thì nó có thể được biểu diễn dưới dạng hàm tuyến tính:

$$y=y_1+(y_2-y_1) \cdot \dfrac{x-x_1}{x_2-x_1}=\left(\dfrac{y_2-y_1}{x_2-x_1}\right)\cdot x + \left(\dfrac{y_1x_2-x_1y_2}{x_2-x_1}\right)$$

$$y = k \cdot x + b,~k = \dfrac{y_2-y_1}{x_2-x_1},~b = \dfrac{y_1x_2-x_1y_2}{x_2-x_1}$$

Bây giờ chúng ta sẽ thực hiện phép thay thế $x=x'+\lceil x_1 \rceil$ sao cho $b' = b + k \cdot \lceil x_1 \rceil$.
Điều này cho phép chúng ta làm việc với $x_1'=0$ và $x_2'=x_2 - \lceil x_1 \rceil$.
Hãy biểu thị $n = \lfloor x_2' \rfloor$.

Chúng tôi sẽ không cộng điểm tại $x = n$ và trên $y = 0$ vì tính toàn vẹn của thuật toán.
Chúng có thể được thêm bằng tay sau đó.
Như vậy chúng ta phải tính tổng $\sum\limits_{x'=0}^{n - 1} \lfloor k' \cdot x' + b'\rfloor$. Chúng tôi cũng giả sử rằng $k' \geq 0$ và $b'\geq 0$.
Ngược lại, người ta nên thay thế $x'=-t$ và thêm $\lceil|b'|\rceil$ vào $b'$.

Hãy thảo luận về cách chúng ta có thể tính tổng $\sum\limits_{x=0}^{n - 1} \lfloor k \cdot x + b\rfloor$.
Chúng ta có hai trường hợp:

- $k \geq 1$ hoặc $b \geq 1$.
  
    Sau đó chúng ta nên bắt đầu bằng việc tổng hợp các điểm bên dưới $y=\lfloor k \rfloor \cdot x + \lfloor b \rfloor$. Số lượng của chúng bằng
    
    \[ \sum\limits_{x=0}^{n - 1} \lfloor k \rfloor \cdot x + \lfloor b \rfloor=\dfrac{(\lfloor k \rfloor(n-1)+2\lfloor b \rfloor) n}{2}. \]
    
    Bây giờ chúng ta chỉ quan tâm đến điểm $(x;y)$ sao cho $\lfloor k \rfloor \cdot x + \lfloor b \rfloor < y \leq k\cdot x + b$.
    Số tiền này bằng với số điểm sao cho $0 < y \leq (k - \lfloor k \rfloor) \cdot x + (b - \lfloor b \rfloor)$.
    Vì vậy, chúng tôi đã giảm vấn đề của mình xuống $k'= k - \lfloor k \rfloor$, $b' = b - \lfloor b \rfloor$ và cả $k'$ và $b'$ đều nhỏ hơn $1$.
    Đây là hình ảnh, chúng tôi chỉ tổng hợp các điểm màu xanh lam và trừ hàm tuyến tính màu xanh lam khỏi điểm màu đen để giảm vấn đề xuống các giá trị nhỏ hơn cho $k$ và $b$:
    <div style="text-align: center;">
  <img src="lattice.png" alt="Trừ hàm tuyến tính nổi">
</div>

- $k < 1$ và $b < 1$.

Nếu $\lfloor k \cdot n + b\rfloor$ bằng $0$, chúng ta có thể trả về $0$ một cách an toàn.
    Nếu không đúng như vậy thì chúng ta có thể nói rằng không có điểm mạng nào sao cho $x < 0$ và $0 < y \leq k \cdot x + b$.
    Điều đó có nghĩa là chúng ta sẽ có câu trả lời tương tự nếu chúng ta xem xét hệ quy chiếu mới trong đó $O'=(n;\lfloor k\cdot n + b\rfloor)$, trục $x'$ hướng xuống và trục $y'$ hướng sang trái.
    Đối với hệ quy chiếu này chúng ta quan tâm đến các điểm mạng trên tập
    
    \[ \left\{(x;y)~\bigg|~0 \leq x < \lfloor k \cdot n + b\rfloor,~ 0 < y \leq \dfrac{x+(k\cdot n+b)-\lfloor k\cdot n + b \rfloor}{k}\right\} \]
    
    điều này đưa chúng ta trở lại trường hợp $k>1$.
    Bạn có thể thấy điểm tham chiếu mới $O'$ và các trục $X'$ và $Y'$ trong hình bên dưới:
    <div style="text-align: center;">
  <img src="mirror.png" alt="Tham chiếu và trục mới">
</div>
    Như bạn thấy, trong hệ quy chiếu mới, hàm tuyến tính sẽ có hệ số $\tfrac 1 k$ và số 0 của nó sẽ nằm ở điểm $\lfloor k\cdot n + b \rfloor-(k\cdot n+b)$, điều này làm cho công thức trên đúng.

## Phân tích độ phức tạp

Chúng ta phải tính tối đa $\dfrac{(k(n-1)+2b)n}{2}$ điểm.
Trong số đó, chúng tôi sẽ tính $\dfrac{\lfloor k \rfloor (n-1)+2\lfloor b \rfloor}{2}$ ngay từ bước đầu tiên.
Chúng ta có thể coi rằng $b$ là nhỏ không đáng kể vì chúng ta có thể bắt đầu bằng việc làm cho nó nhỏ hơn $1$.
Trong trường hợp đó, chúng tôi có thể nói rằng chúng tôi tính khoảng $\dfrac{\lfloor k \rfloor}{k} \geq \dfrac 1 2$ trong tất cả các điểm.
Như vậy chúng ta sẽ hoàn thành theo các bước $O(\log n)$.

## Triển khai

Đây là hàm đơn giản tính toán số điểm nguyên $(x;y)$, chẳng hạn như $0 \leq x < n$ và $0 < y \leq \lfloor k x+b\rfloor$:

```cpp
int count_lattices(Fraction k, Fraction b, long long n) {
    auto fk = k.floor();
    auto fb = b.floor();
    auto cnt = 0LL;
    if (k >= 1 || b >= 1) {
        cnt += (fk * (n - 1) + 2 * fb) * n / 2;
        k -= fk;
        b -= fb;
    }
    auto t = k * n + b;
    auto ft = t.floor();
    if (ft >= 1) {
        cnt += count_lattices(1 / k, (t - t.floor()) / k, t.floor());
    }
    return cnt;
}
```

Ở đây `Fraction` là một số lớp xử lý các số hữu tỷ.
Trên thực tế, có vẻ như nếu tất cả các mẫu số và tử số có nhiều nhất là $C$ theo giá trị tuyệt đối thì trong các lệnh gọi đệ quy, chúng sẽ có nhiều nhất là $C^2$ nếu bạn tiếp tục chia tử số và mẫu số cho ước số chung lớn nhất của chúng.
Với giả định này, chúng ta có thể nói rằng người ta có thể sử dụng gấp đôi và yêu cầu độ chính xác $\varepsilon^2$ trong đó $\varepsilon$ là độ chính xác mà $k$ và $b$ được đưa ra.
Điều đó có nghĩa là trong tầng, người ta nên coi các số là số nguyên nếu chúng khác nhau tối đa $\varepsilon^2$ so với số nguyên.
