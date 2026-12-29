---
tags:
  - Original
---

# Điểm nguyên bên trong đa giác không nguyên { #lattice-points-inside-non-lattice-polygon }

Với đa giác nguyên, ta có công thức Pick để đếm các điểm nguyên bên trong đa giác.
Còn với đa giác có các đỉnh tùy ý thì sao?

Ta sẽ xử lý từng cạnh của đa giác một, sau đó cộng dồn số điểm nguyên nằm dưới mỗi cạnh, xét cả hướng của cạnh để chọn dấu (giống như khi tính diện tích đa giác bằng các hình thang).

Trước hết cần lưu ý rằng nếu cạnh hiện tại có hai đầu mút $A=(x_1;y_1)$ và $B=(x_2;y_2)$ thì nó có thể biểu diễn thành một hàm tuyến tính:

$$y=y_1+(y_2-y_1) \cdot \dfrac{x-x_1}{x_2-x_1}=\left(\dfrac{y_2-y_1}{x_2-x_1}\right)\cdot x + \left(\dfrac{y_1x_2-x_1y_2}{x_2-x_1}\right)$$

$$y = k \cdot x + b,~k = \dfrac{y_2-y_1}{x_2-x_1},~b = \dfrac{y_1x_2-x_1y_2}{x_2-x_1}$$

Bây giờ ta thực hiện phép đổi biến $x=x'+\lceil x_1 \rceil$ sao cho $b' = b + k \cdot \lceil x_1 \rceil$.
Điều này cho phép ta làm việc với $x_1'=0$ và $x_2'=x_2 - \lceil x_1 \rceil$.
Đặt $n = \lfloor x_2' \rfloor$.

Để thuật toán liền mạch, ta sẽ không cộng các điểm tại $x = n$ và trên $y = 0$.
Chúng có thể được cộng thêm bằng tay sau đó.
Như vậy ta phải tính $\sum\limits_{x'=0}^{n - 1} \lfloor k' \cdot x' + b'\rfloor$. Ta cũng giả sử $k' \geq 0$ và $b'\geq 0$.
Nếu không, ta đổi biến $x'=-t$ và cộng $\lceil|b'|\rceil$ vào $b'$.

Ta sẽ bàn cách tính tổng $\sum\limits_{x=0}^{n - 1} \lfloor k \cdot x + b\rfloor$.
Có hai trường hợp:

  - $k \geq 1$ hoặc $b \geq 1$.
  
    Khi đó ta bắt đầu bằng cách cộng các điểm nằm dưới $y=\lfloor k \rfloor \cdot x + \lfloor b \rfloor$. Số lượng của chúng bằng
    
    \[ \sum\limits_{x=0}^{n - 1} \lfloor k \rfloor \cdot x + \lfloor b \rfloor=\dfrac{(\lfloor k \rfloor(n-1)+2\lfloor b \rfloor) n}{2}. \]
    
    Bây giờ ta chỉ quan tâm đến các điểm $(x;y)$ sao cho $\lfloor k \rfloor \cdot x + \lfloor b \rfloor < y \leq k\cdot x + b$.
    Số lượng này cũng bằng số điểm thỏa $0 < y \leq (k - \lfloor k \rfloor) \cdot x + (b - \lfloor b \rfloor)$.
    Vậy ta đã đưa bài toán về $k'= k - \lfloor k \rfloor$, $b' = b - \lfloor b \rfloor$, và cả $k'$ lẫn $b'$ giờ đều nhỏ hơn $1$.
    Đây là hình minh họa: ta vừa cộng các điểm xanh dương và trừ hàm tuyến tính xanh dương khỏi hàm đen để đưa bài toán về giá trị $k$ và $b$ nhỏ hơn:
    <div style="text-align: center;">
  <img src="lattice.png" alt="Subtracting floored linear function">
</div>

  - $k < 1$ và $b < 1$.

    Nếu $\lfloor k \cdot n + b\rfloor$ bằng $0$, ta có thể trả về $0$ ngay.
    Nếu không phải vậy, ta có thể nói rằng không có điểm nguyên nào thỏa $x < 0$ và $0 < y \leq k \cdot x + b$.
    Điều đó nghĩa là ta sẽ có cùng đáp án nếu xét hệ quy chiếu mới trong đó $O'=(n;\lfloor k\cdot n + b\rfloor)$, trục $x'$ hướng xuống và trục $y'$ hướng sang trái.
    Với hệ quy chiếu này, ta quan tâm đến các điểm nguyên trên tập
    
    \[ \left\{(x;y)~\bigg|~0 \leq x < \lfloor k \cdot n + b\rfloor,~ 0 < y \leq \dfrac{x+(k\cdot n+b)-\lfloor k\cdot n + b \rfloor}{k}\right\} \]
    
    và điều này đưa ta trở lại trường hợp $k>1$.
    Bạn có thể thấy điểm quy chiếu mới $O'$ và các trục $X'$ và $Y'$ trong hình dưới đây:
    <div style="text-align: center;">
  <img src="mirror.png" alt="New reference and axes">
</div>
    Như bạn thấy, trong hệ quy chiếu mới hàm tuyến tính sẽ có hệ số $\tfrac 1 k$ và điểm không của nó nằm ở $\lfloor k\cdot n + b \rfloor-(k\cdot n+b)$, điều này khiến công thức trên đúng.

## Phân tích độ phức tạp { #complexity-analysis }

Ta phải đếm tối đa $\dfrac{(k(n-1)+2b)n}{2}$ điểm.
Trong số đó, ở bước đầu tiên ta đếm $\dfrac{\lfloor k \rfloor (n-1)+2\lfloor b \rfloor}{2}$ điểm.
Ta có thể coi $b$ không đáng kể vì ta có thể bắt đầu bằng cách cho nó nhỏ hơn $1$.
Khi đó ta nói rằng mình đếm được khoảng $\dfrac{\lfloor k \rfloor}{k} \geq \dfrac 1 2$ tổng số điểm.
Như vậy thuật toán kết thúc sau $O(\log n)$ bước.

## Cài đặt { #implementation }

Dưới đây là hàm đơn giản tính số điểm nguyên $(x;y)$ sao cho $0 \leq x < n$ và $0 < y \leq \lfloor k x+b\rfloor$:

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

Ở đây `Fraction` là một lớp nào đó xử lý số hữu tỷ.
Trên thực tế, nếu tất cả mẫu số và tử số có giá trị tuyệt đối tối đa là $C$ thì trong các lời gọi đệ quy chúng sẽ tối đa là $C^2$, miễn là bạn luôn chia tử và mẫu cho ước chung lớn nhất của chúng.
Với giả định này, ta có thể nói rằng có thể dùng số thực double và yêu cầu độ chính xác $\varepsilon^2$, trong đó $\varepsilon$ là độ chính xác mà $k$ và $b$ được cho.
Điều đó nghĩa là trong phép lấy phần nguyên, ta nên coi một số là nguyên nếu nó sai khác một số nguyên tối đa $\varepsilon^2$.
