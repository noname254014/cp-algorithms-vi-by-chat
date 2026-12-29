---
tags:
  - Original
---

# Các điểm lưới bên trong đa giác không thuộc lưới { #lattice-points-inside-non-lattice-polygon }

Đối với các đa giác lưới, có công thức Pick để liệt kê các điểm lưới bên trong đa giác.
Còn đối với các đa giác có đỉnh tùy ý thì sao?

Hãy xử lý từng cạnh của đa giác một cách riêng lẻ, và sau đó ta có thể cộng dồn số lượng các điểm lưới dưới mỗi cạnh, xét hướng của nó để chọn dấu (giống như khi tính diện tích đa giác bằng hình thang).

Trước hết ta nên lưu ý rằng nếu cạnh hiện tại có hai đầu mút tại $A=(x_1;y_1)$ và $B=(x_2;y_2)$ thì nó có thể được biểu diễn dưới dạng một hàm tuyến tính:

$$y=y_1+(y_2-y_1) \cdot \dfrac{x-x_1}{x_2-x_1}=\left(\dfrac{y_2-y_1}{x_2-x_1}\right)\cdot x + \left(\dfrac{y_1x_2-x_1y_2}{x_2-x_1}\right)$$

$$y = k \cdot x + b,~k = \dfrac{y_2-y_1}{x_2-x_1},~b = \dfrac{y_1x_2-x_1y_2}{x_2-x_1}$$

Bây giờ ta sẽ thực hiện phép thế $x=x'+\lceil x_1 \rceil$ sao cho $b' = b + k \cdot \lceil x_1 \rceil$.
Điều này cho phép ta làm việc với $x_1'=0$ và $x_2'=x_2 - \lceil x_1 \rceil$.
Hãy ký hiệu $n = \lfloor x_2' \rfloor$.

Ta sẽ không cộng các điểm tại $x = n$ và trên $y = 0$ để đảm bảo tính toàn vẹn của thuật toán.
Chúng có thể được thêm thủ công sau đó.
Do đó ta phải cộng $\sum\limits_{x'=0}^{n - 1} \lfloor k' \cdot x' + b'\rfloor$. Ta cũng giả sử rằng $k' \geq 0$ và $b'\geq 0$.
Ngược lại, ta nên thế $x'=-t$ và cộng $\lceil|b'|\rceil$ vào $b'$.

Hãy thảo luận cách ta có thể đánh giá tổng $\sum\limits_{x=0}^{n - 1} \lfloor k \cdot x + b\rfloor$.
Ta có hai trường hợp:

  - $k \geq 1$ hoặc $b \geq 1$.
  
    Khi đó ta nên bắt đầu bằng cách cộng các điểm dưới $y=\lfloor k \rfloor \cdot x + \lfloor b \rfloor$. Số lượng của chúng bằng
    
    \[ \sum\limits_{x=0}^{n - 1} \lfloor k \rfloor \cdot x + \lfloor b \rfloor=\dfrac{(\lfloor k \rfloor(n-1)+2\lfloor b \rfloor) n}{2}. \]
    
    Bây giờ ta chỉ quan tâm đến các điểm $(x;y)$ sao cho $\lfloor k \rfloor \cdot x + \lfloor b \rfloor < y \leq k\cdot x + b$.
    Số lượng này giống như số các điểm sao cho $0 < y \leq (k - \lfloor k \rfloor) \cdot x + (b - \lfloor b \rfloor)$.
    Vậy ta đã quy bài toán về $k'= k - \lfloor k \rfloor$, $b' = b - \lfloor b \rfloor$ và cả $k'$ lẫn $b'$ đều nhỏ hơn $1$.
    Đây là hình minh họa, ta vừa cộng các điểm màu xanh lam và trừ hàm tuyến tính màu xanh lam khỏi hàm màu đen để quy bài toán về các giá trị $k$ và $b$ nhỏ hơn:
    <div style="text-align: center;">
  <img src="lattice.png" alt="Trừ hàm tuyến tính đã lấy phần nguyên">
</div>

  - $k < 1$ và $b < 1$.

    Nếu $\lfloor k \cdot n + b\rfloor$ bằng $0$, ta có thể an toàn trả về $0$.
    Nếu không phải trường hợp này, ta có thể nói rằng không có điểm lưới nào sao cho $x < 0$ và $0 < y \leq k \cdot x + b$.
    Điều đó có nghĩa là ta sẽ có cùng đáp án nếu xét hệ quy chiếu mới mà trong đó $O'=(n;\lfloor k\cdot n + b\rfloor)$, trục $x'$ hướng xuống dưới và trục $y'$ hướng sang trái.
    Đối với hệ quy chiếu này, ta quan tâm đến các điểm lưới trên tập
    
    \[ \left\{(x;y)~\bigg|~0 \leq x < \lfloor k \cdot n + b\rfloor,~ 0 < y \leq \dfrac{x+(k\cdot n+b)-\lfloor k\cdot n + b \rfloor}{k}\right\} \]
    
    điều này đưa ta trở lại trường hợp $k>1$.
    Bạn có thể thấy điểm quy chiếu mới $O'$ và các trục $X'$ và $Y'$ trong hình bên dưới:
    <div style="text-align: center;">
  <img src="mirror.png" alt="Hệ quy chiếu và trục mới">
</div>
    Như bạn thấy, trong hệ quy chiếu mới, hàm tuyến tính sẽ có hệ số $\tfrac 1 k$ và điểm không của nó sẽ ở điểm $\lfloor k\cdot n + b \rfloor-(k\cdot n+b)$, điều này làm cho công thức trên trở nên đúng.

## Phân tích độ phức tạp { #complexity-analysis }

Ta phải đếm tối đa $\dfrac{(k(n-1)+2b)n}{2}$ điểm.
Trong số đó, ta sẽ đếm $\dfrac{\lfloor k \rfloor (n-1)+2\lfloor b \rfloor}{2}$ ở bước đầu tiên.
Ta có thể coi $b$ là không đáng kể vì ta có thể bắt đầu bằng cách làm cho nó nhỏ hơn $1$.
Trong trường hợp đó, ta có thể nói rằng ta đếm khoảng $\dfrac{\lfloor k \rfloor}{k} \geq \dfrac 1 2$ tổng số điểm.
Do đó ta sẽ kết thúc trong $O(\log n)$ bước.

## Cài đặt { #implementation }

Đây là hàm đơn giản tính số điểm nguyên $(x;y)$ sao cho $0 \leq x < n$ và $0 < y \leq \lfloor k x+b\rfloor$:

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

Ở đây `Fraction` là một lớp nào đó xử lý các số hữu tỷ.
Trên thực tế, có vẻ như nếu tất cả các mẫu số và tử số có giá trị tuyệt đối tối đa là $C$ thì trong các lời gọi đệ quy chúng sẽ tối đa là $C^2$ nếu bạn tiếp tục chia các tử số và mẫu số cho ước chung lớn nhất của chúng.
Với giả định này, ta có thể nói rằng người ta có thể sử dụng kiểu double và yêu cầu độ chính xác $\varepsilon^2$, trong đó $\varepsilon$ là độ chính xác mà $k$ và $b$ được cho.
Điều đó có nghĩa là trong phép lấy phần nguyên, ta nên coi các số là nguyên nếu chúng sai khác tối đa $\varepsilon^2$ so với một số nguyên.
