---
tags:
  - Original
---

# Hình học cơ bản { #basic-geometry }

Trong bài viết này ta sẽ xét các phép toán cơ bản trên các điểm trong không gian Euclid, vốn tạo nền tảng cho toàn bộ hình học giải tích.
Với mỗi điểm $\mathbf r$, ta xét vectơ $\vec{\mathbf r}$ hướng từ $\mathbf 0$ đến $\mathbf r$.
Sau này ta sẽ không phân biệt giữa $\mathbf r$ và $\vec{\mathbf r}$, và dùng thuật ngữ **điểm** như một từ đồng nghĩa với **vectơ**.

## Phép toán tuyến tính { #linear-operations }

Các điểm trong không gian 2D và 3D đều tạo thành một không gian tuyến tính, nghĩa là với chúng phép cộng các điểm và phép nhân điểm với một số đều được xác định. Dưới đây là các cài đặt cơ bản cho trường hợp 2D:

```{.cpp file=point2d}
struct point2d {
    ftype x, y;
    point2d() {}
    point2d(ftype x, ftype y): x(x), y(y) {}
    point2d& operator+=(const point2d &t) {
        x += t.x;
        y += t.y;
        return *this;
    }
    point2d& operator-=(const point2d &t) {
        x -= t.x;
        y -= t.y;
        return *this;
    }
    point2d& operator*=(ftype t) {
        x *= t;
        y *= t;
        return *this;
    }
    point2d& operator/=(ftype t) {
        x /= t;
        y /= t;
        return *this;
    }
    point2d operator+(const point2d &t) const {
        return point2d(*this) += t;
    }
    point2d operator-(const point2d &t) const {
        return point2d(*this) -= t;
    }
    point2d operator*(ftype t) const {
        return point2d(*this) *= t;
    }
    point2d operator/(ftype t) const {
        return point2d(*this) /= t;
    }
};
point2d operator*(ftype a, point2d b) {
    return b * a;
}
```
Và cho điểm 3D:
```{.cpp file=point3d}
struct point3d {
    ftype x, y, z;
    point3d() {}
    point3d(ftype x, ftype y, ftype z): x(x), y(y), z(z) {}
    point3d& operator+=(const point3d &t) {
        x += t.x;
        y += t.y;
        z += t.z;
        return *this;
    }
    point3d& operator-=(const point3d &t) {
        x -= t.x;
        y -= t.y;
        z -= t.z;
        return *this;
    }
    point3d& operator*=(ftype t) {
        x *= t;
        y *= t;
        z *= t;
        return *this;
    }
    point3d& operator/=(ftype t) {
        x /= t;
        y /= t;
        z /= t;
        return *this;
    }
    point3d operator+(const point3d &t) const {
        return point3d(*this) += t;
    }
    point3d operator-(const point3d &t) const {
        return point3d(*this) -= t;
    }
    point3d operator*(ftype t) const {
        return point3d(*this) *= t;
    }
    point3d operator/(ftype t) const {
        return point3d(*this) /= t;
    }
};
point3d operator*(ftype a, point3d b) {
    return b * a;
}
```

Ở đây `ftype` là một kiểu số dùng cho tọa độ, thường là `int`, `double` hoặc `long long`.

## Tích vô hướng { #dot-product }

### Định nghĩa { #definition }
Tích vô hướng $\mathbf a \cdot \mathbf b$ của hai vectơ $\mathbf a$ và $\mathbf b$ có thể được định nghĩa theo hai cách giống hệt nhau.
Về hình học, nó là tích của độ dài vectơ thứ nhất với độ dài hình chiếu của vectơ thứ hai lên vectơ thứ nhất.
Như có thể thấy từ hình dưới đây, hình chiếu này không gì khác ngoài $|\mathbf a| \cos \theta$, trong đó $\theta$ là góc giữa $\mathbf a$ và $\mathbf b$. Như vậy $\mathbf a\cdot  \mathbf b = |\mathbf a| \cos \theta \cdot |\mathbf b|$.
<!-- vi:them -->
> **Ghi chú của người dịch:** Về hình học, độ dài hình chiếu của vectơ thứ hai lên vectơ thứ nhất là $|\mathbf b|\cos\theta$, không phải $|\mathbf a|\cos\theta$ như bản gốc viết; công thức tích vô hướng $|\mathbf a||\mathbf b|\cos\theta$ vẫn đúng.
<!-- /vi:them -->


<div style="text-align: center;">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/3/3e/Dot_Product.svg/300px-Dot_Product.svg.png" alt="">
</div>

Tích vô hướng có một số tính chất đáng chú ý:

1. $\mathbf a \cdot \mathbf b = \mathbf b \cdot \mathbf a$
2. $(\alpha \cdot \mathbf a)\cdot \mathbf b = \alpha \cdot (\mathbf a \cdot \mathbf b)$
3. $(\mathbf a + \mathbf b)\cdot \mathbf c = \mathbf a \cdot \mathbf c + \mathbf b \cdot \mathbf c$

tức là nó là một hàm giao hoán, tuyến tính theo cả hai đối số.
Gọi các vectơ đơn vị là

$$\mathbf e_x = \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}, \mathbf e_y = \begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix}, \mathbf e_z = \begin{pmatrix} 0 \\ 0 \\ 1 \end{pmatrix}.$$

Với ký hiệu này, ta có thể viết vectơ $\mathbf r = (x;y;z)$ là $r = x \cdot \mathbf e_x + y \cdot \mathbf e_y + z \cdot \mathbf e_z$.
Và vì với các vectơ đơn vị

$$\mathbf e_x\cdot \mathbf e_x = \mathbf e_y\cdot \mathbf e_y = \mathbf e_z\cdot \mathbf e_z = 1,\\
\mathbf e_x\cdot \mathbf e_y = \mathbf e_y\cdot \mathbf e_z = \mathbf e_z\cdot \mathbf e_x = 0$$

ta có thể thấy rằng, theo tọa độ, với $\mathbf a = (x_1;y_1;z_1)$ và $\mathbf b = (x_2;y_2;z_2)$ thì

$$\mathbf a\cdot \mathbf b = (x_1 \cdot \mathbf e_x + y_1 \cdot\mathbf e_y + z_1 \cdot\mathbf e_z)\cdot( x_2 \cdot\mathbf e_x + y_2 \cdot\mathbf e_y + z_2 \cdot\mathbf e_z) = x_1 x_2 + y_1 y_2 + z_1 z_2$$

Đây cũng là định nghĩa đại số của tích vô hướng.
Từ đó ta có thể viết các hàm tính nó.

```{.cpp file=dotproduct}
ftype dot(point2d a, point2d b) {
    return a.x * b.x + a.y * b.y;
}
ftype dot(point3d a, point3d b) {
    return a.x * b.x + a.y * b.y + a.z * b.z;
}
```

Khi giải bài toán, ta nên dùng định nghĩa đại số để tính tích vô hướng, nhưng cần ghi nhớ định nghĩa hình học và các tính chất để vận dụng nó.

### Tính chất { #properties }

Ta có thể định nghĩa nhiều tính chất hình học thông qua tích vô hướng.
Ví dụ

1. Chuẩn của $\mathbf a$ (bình phương độ dài): $|\mathbf a|^2 = \mathbf a\cdot \mathbf a$
2. Độ dài của $\mathbf a$: $|\mathbf a| = \sqrt{\mathbf a\cdot \mathbf a}$
3. Hình chiếu của $\mathbf a$ lên $\mathbf b$: $\dfrac{\mathbf a\cdot\mathbf b}{|\mathbf b|}$
4. Góc giữa các vectơ: $\arccos \left(\dfrac{\mathbf a\cdot \mathbf b}{|\mathbf a| \cdot |\mathbf b|}\right)$
5. Từ ý trên, ta thấy tích vô hướng dương nếu góc giữa chúng là góc nhọn, âm nếu là góc tù và bằng 0 nếu chúng vuông góc, tức là tạo thành một góc vuông.

Lưu ý rằng tất cả các hàm này không phụ thuộc vào số chiều, nên chúng giống nhau trong trường hợp 2D và 3D:

```{.cpp file=dotproperties}
ftype norm(point2d a) {
    return dot(a, a);
}
double abs(point2d a) {
    return sqrt(norm(a));
}
double proj(point2d a, point2d b) {
    return dot(a, b) / abs(b);
}
double angle(point2d a, point2d b) {
    return acos(dot(a, b) / abs(a) / abs(b));
}
```

Để xem tính chất quan trọng tiếp theo, ta xét tập hợp các điểm $\mathbf r$ thỏa $\mathbf r\cdot \mathbf a = C$ với một hằng số $C$ cố định.
Có thể thấy tập hợp điểm này chính là tập hợp các điểm có hình chiếu lên $\mathbf a$ là điểm $C \cdot \dfrac{\mathbf a}{|\mathbf a| ^ 2}$, và chúng tạo thành một siêu phẳng vuông góc với $\mathbf a$.
Trên hình dưới, bạn có thể thấy vectơ $\mathbf a$ cùng với một số vectơ có cùng tích vô hướng với nó trong trường hợp 2D:

<div style="text-align: center;">
  <img src="https://i.imgur.com/eyO7St4.png" alt="Các vectơ có cùng tích vô hướng với a">
</div>

Trong 2D, tập hợp này tạo thành một đường thẳng; trong 3D, nó tạo thành một mặt phẳng.
Lưu ý rằng kết quả này cho phép ta xác định một đường thẳng trong 2D bởi $\mathbf r\cdot \mathbf n=C$ hoặc $(\mathbf r - \mathbf r_0)\cdot \mathbf n=0$, trong đó $\mathbf n$ là vectơ vuông góc với đường thẳng và $\mathbf r_0$ là một vectơ bất kỳ đã nằm trên đường thẳng, còn $C = \mathbf r_0\cdot \mathbf n$.
Theo cách tương tự, một mặt phẳng có thể được xác định trong 3D.

## Tích có hướng { #cross-product }

### Định nghĩa { #definition_1 }

Giả sử bạn có ba vectơ $\mathbf a$, $\mathbf b$ và $\mathbf c$ trong không gian 3D được xếp thành một hình hộp như hình dưới:
<div style="text-align: center;">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/3/3e/Parallelepiped_volume.svg/250px-Parallelepiped_volume.svg.png" alt="Ba vectơ">
</div>

Bạn sẽ tính thể tích của nó như thế nào?
Từ chương trình học, ta biết rằng phải nhân diện tích đáy với chiều cao, tức là hình chiếu của $\mathbf a$ theo phương vuông góc với mặt đáy.
Điều đó có nghĩa là nếu ta định nghĩa $\mathbf b \times \mathbf c$ là vectơ vuông góc với cả $\mathbf b$ và $\mathbf c$ và có độ dài bằng diện tích hình bình hành tạo bởi $\mathbf b$ và $\mathbf c$, thì $|\mathbf a\cdot (\mathbf b\times\mathbf c)|$ sẽ bằng thể tích của hình hộp.
Để đầy đủ, ta quy ước $\mathbf b\times \mathbf c$ luôn có hướng sao cho phép quay từ vectơ $\mathbf b$ sang vectơ $\mathbf c$, nhìn từ điểm $\mathbf b\times \mathbf c$, là ngược chiều kim đồng hồ (xem hình dưới).

<div style="text-align: center;">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/b/b0/Cross_product_vector.svg/250px-Cross_product_vector.svg.png" alt="tích có hướng">
</div>

Điều này định nghĩa tích có hướng (hay tích vectơ) $\mathbf b\times \mathbf c$ của hai vectơ $\mathbf b$ và $\mathbf c$, và tích ba $\mathbf a\cdot(\mathbf b\times \mathbf c)$ của ba vectơ $\mathbf a$, $\mathbf b$ và $\mathbf c$.

Một số tính chất đáng chú ý của tích có hướng và tích ba:

1.  $\mathbf a\times \mathbf b = -\mathbf b\times \mathbf a$
2.  $(\alpha \cdot \mathbf a)\times \mathbf b = \alpha \cdot (\mathbf a\times \mathbf b)$
3.  Với mọi $\mathbf b$ và $\mathbf c$, tồn tại duy nhất một vectơ $\mathbf r$ sao cho $\mathbf a\cdot (\mathbf b\times \mathbf c) = \mathbf a\cdot\mathbf r$ với mọi vectơ $\mathbf a$. <br>Thật vậy, nếu có hai vectơ như vậy $\mathbf r_1$ và $\mathbf r_2$ thì $\mathbf a\cdot (\mathbf r_1 - \mathbf r_2)=0$ với mọi vectơ $\mathbf a$, điều này chỉ có thể xảy ra khi $\mathbf r_1 = \mathbf r_2$.
4.  $\mathbf a\cdot (\mathbf b\times \mathbf c) = \mathbf b\cdot (\mathbf c\times \mathbf a) = -\mathbf a\cdot( \mathbf c\times \mathbf b)$
5.  $(\mathbf a + \mathbf b)\times \mathbf c = \mathbf a\times \mathbf c + \mathbf b\times \mathbf c$.
    Thật vậy, với mọi vectơ $\mathbf r$ thì chuỗi đẳng thức sau đúng:

\[\mathbf r\cdot( (\mathbf a + \mathbf b)\times \mathbf c) = (\mathbf a + \mathbf b) \cdot (\mathbf c\times \mathbf r) =  \mathbf a \cdot(\mathbf c\times \mathbf r) + \mathbf b\cdot(\mathbf c\times \mathbf r) = \mathbf r\cdot (\mathbf a\times \mathbf c) + \mathbf r\cdot(\mathbf b\times \mathbf c) = \mathbf r\cdot(\mathbf a\times \mathbf c + \mathbf b\times \mathbf c)\]

Điều đó chứng tỏ $(\mathbf a + \mathbf b)\times \mathbf c = \mathbf a\times \mathbf c + \mathbf b\times \mathbf c$ nhờ ý 3.

6.  $|\mathbf a\times \mathbf b|=|\mathbf a| \cdot |\mathbf b| \sin \theta$, trong đó $\theta$ là góc giữa $\mathbf a$ và $\mathbf b$, vì $|\mathbf a\times \mathbf b|$ bằng diện tích hình bình hành tạo bởi $\mathbf a$ và $\mathbf b$. 

Với tất cả những điều này và việc phương trình sau đúng với các vectơ đơn vị

$$\mathbf e_x\times \mathbf e_x = \mathbf e_y\times \mathbf e_y = \mathbf e_z\times \mathbf e_z = \mathbf 0,\\
\mathbf e_x\times \mathbf e_y = \mathbf e_z,~\mathbf e_y\times \mathbf e_z = \mathbf e_x,~\mathbf e_z\times \mathbf e_x = \mathbf e_y$$

ta có thể tính tích có hướng của $\mathbf a = (x_1;y_1;z_1)$ và $\mathbf b = (x_2;y_2;z_2)$ theo dạng tọa độ:

$$\mathbf a\times \mathbf b = (x_1 \cdot \mathbf e_x + y_1 \cdot \mathbf e_y + z_1 \cdot \mathbf e_z)\times (x_2 \cdot \mathbf e_x + y_2 \cdot \mathbf e_y + z_2 \cdot \mathbf e_z) =$$

$$(y_1 z_2 - z_1 y_2)\mathbf e_x  + (z_1 x_2 - x_1 z_2)\mathbf e_y + (x_1 y_2 - y_1 x_2)\mathbf e_z$$

Biểu thức này cũng có thể được viết ở dạng thanh lịch hơn:

$$\mathbf a\times \mathbf b = \begin{vmatrix}\mathbf e_x & \mathbf e_y & \mathbf e_z \\ x_1 & y_1 & z_1 \\ x_2 & y_2 & z_2 \end{vmatrix},~a\cdot(b\times c) = \begin{vmatrix} x_1 & y_1 & z_1 \\ x_2 & y_2 & z_2 \\ x_3 & y_3 & z_3 \end{vmatrix}$$

Ở đây $| \cdot |$ là ký hiệu định thức của ma trận. 

Một dạng tích có hướng (cụ thể là tích giả vô hướng) cũng có thể được cài đặt trong trường hợp 2D.
Nếu ta muốn tính diện tích hình bình hành tạo bởi các vectơ $\mathbf a$ và $\mathbf b$ thì ta sẽ tính $|\mathbf e_z\cdot(\mathbf a\times \mathbf b)| = |x_1 y_2 - y_1 x_2|$.
Một cách khác để có cùng kết quả là nhân $|\mathbf a|$ (cạnh đáy của hình bình hành) với chiều cao, tức là hình chiếu của vectơ $\mathbf b$ lên vectơ $\mathbf a$ đã quay $90^\circ$, vectơ đó là $\widehat{\mathbf a}=(-y_1;x_1)$.
Tức là tính $|\widehat{\mathbf a}\cdot\mathbf b|=|x_1y_2 - y_1 x_2|$. 

Nếu xét dấu thì diện tích sẽ dương nếu phép quay từ $\mathbf a$ đến $\mathbf b$ (tức là nhìn từ điểm $\mathbf e_z$) được thực hiện ngược chiều kim đồng hồ và âm trong trường hợp ngược lại.
Điều đó định nghĩa tích giả vô hướng.
Lưu ý rằng nó cũng bằng $|\mathbf a| \cdot |\mathbf b| \sin \theta$, trong đó $\theta$ là góc từ $\mathbf a$ đến $\mathbf b$ đếm theo chiều ngược kim đồng hồ (và âm nếu phép quay theo chiều kim đồng hồ).

Hãy cài đặt tất cả các phép toán này!

```{.cpp file=crossproduct}
point3d cross(point3d a, point3d b) {
    return point3d(a.y * b.z - a.z * b.y,
                   a.z * b.x - a.x * b.z,
                   a.x * b.y - a.y * b.x);
}
ftype triple(point3d a, point3d b, point3d c) {
    return dot(a, cross(b, c));
}
ftype cross(point2d a, point2d b) {
    return a.x * b.y - a.y * b.x;
}
```

### Tính chất { #properties_1 }

Đối với tích có hướng, nó bằng vectơ không khi và chỉ khi các vectơ $\mathbf a$ và $\mathbf b$ cùng phương (chúng nằm trên cùng một đường thẳng, tức là song song).
Điều tương tự đúng với tích ba: nó bằng 0 khi và chỉ khi các vectơ $\mathbf a$, $\mathbf b$ và $\mathbf c$ đồng phẳng (chúng nằm trên cùng một mặt phẳng).

Từ đó ta có thể thu được các phương trình tổng quát xác định đường thẳng và mặt phẳng.
Một đường thẳng có thể được xác định bởi vectơ chỉ phương $\mathbf d$ và một điểm mốc $\mathbf r_0$, hoặc bởi hai điểm $\mathbf a$ và $\mathbf b$.
Nó được xác định bởi $(\mathbf r - \mathbf r_0)\times\mathbf d=0$ hoặc bởi $(\mathbf r - \mathbf a)\times (\mathbf b - \mathbf a) = 0$.
Còn mặt phẳng có thể được xác định bởi ba điểm $\mathbf a$, $\mathbf b$ và $\mathbf c$ qua $(\mathbf r - \mathbf a)\cdot((\mathbf b - \mathbf a)\times (\mathbf c - \mathbf a))=0$, hoặc bởi điểm mốc $\mathbf r_0$ và hai vectơ chỉ phương nằm trong mặt phẳng đó $\mathbf d_1$ và $\mathbf d_2$: $(\mathbf r - \mathbf r_0)\cdot(\mathbf d_1\times \mathbf d_2)=0$.

Trong 2D, tích giả vô hướng cũng có thể được dùng để kiểm tra chiều quay giữa hai vectơ, vì nó dương nếu phép quay từ vectơ thứ nhất sang vectơ thứ hai là ngược chiều kim đồng hồ và âm trong trường hợp ngược lại.
Và tất nhiên, nó có thể được dùng để tính diện tích đa giác, được mô tả trong một bài khác.
Tích ba có thể được dùng cho cùng mục đích trong không gian 3D.

## Bài tập { #exercises }

### Giao điểm của các đường thẳng { #line-intersection }

Có nhiều cách xác định một đường thẳng trong 2D và bạn không nên ngại kết hợp chúng.
Ví dụ, ta có hai đường thẳng và muốn tìm điểm giao của chúng.
Ta có thể nói rằng mọi điểm trên đường thẳng thứ nhất đều có thể được tham số hóa thành $\mathbf r = \mathbf a_1 + t \cdot \mathbf d_1$, trong đó $\mathbf a_1$ là điểm mốc, $\mathbf d_1$ là hướng và $t$ là một tham số thực.
Còn với đường thẳng thứ hai, mọi điểm của nó phải thỏa mãn $(\mathbf r - \mathbf a_2)\times \mathbf d_2=0$. Từ đó ta có thể dễ dàng tìm tham số $t$:

$$(\mathbf a_1 + t \cdot \mathbf d_1 - \mathbf a_2)\times \mathbf d_2=0 \quad\Rightarrow\quad t = \dfrac{(\mathbf a_2 - \mathbf a_1)\times\mathbf d_2}{\mathbf d_1\times \mathbf d_2}$$

Hãy cài đặt hàm tìm giao điểm của hai đường thẳng.

```{.cpp file=basic_line_intersection}
point2d intersect(point2d a1, point2d d1, point2d a2, point2d d2) {
    return a1 + cross(a2 - a1, d2) / cross(d1, d2) * d1;
}
```

### Giao điểm của các mặt phẳng { #planes-intersection }

Tuy nhiên, đôi khi có thể khó vận dụng một số nhận xét hình học.
Ví dụ, cho ba mặt phẳng được xác định bởi các điểm mốc $\mathbf a_i$ và các vectơ chỉ phương $\mathbf d_i$, và bạn muốn tìm điểm giao của chúng.
Bạn có thể lưu ý rằng chỉ cần giải hệ phương trình:

$$\begin{cases}\mathbf r\cdot \mathbf n_1 = \mathbf a_1\cdot \mathbf n_1, \\ \mathbf r\cdot \mathbf n_2 = \mathbf a_2\cdot \mathbf n_2, \\ \mathbf r\cdot \mathbf n_3 = \mathbf a_3\cdot \mathbf n_3\end{cases}$$
<!-- vi:them -->
> **Ghi chú của người dịch:** Bản gốc nói các mặt phẳng được xác định bởi điểm mốc và vectơ chỉ phương, nhưng hệ phương trình dùng $\mathbf n_i$; ở đây $\mathbf n_i$ được hiểu là vectơ pháp tuyến của mặt phẳng tương ứng.
<!-- /vi:them -->


Thay vì nghĩ theo hướng hình học, bạn có thể xây dựng một cách đại số thu được ngay.
Ví dụ, nếu bạn đã cài đặt lớp điểm, bạn sẽ dễ dàng giải hệ này bằng quy tắc Cramer, vì tích ba chính là định thức của ma trận nhận các vectơ đó làm các cột của nó:

```{.cpp file=plane_intersection}
point3d intersect(point3d a1, point3d n1, point3d a2, point3d n2, point3d a3, point3d n3) {
    point3d x(n1.x, n2.x, n3.x);
    point3d y(n1.y, n2.y, n3.y);
    point3d z(n1.z, n2.z, n3.z); 
    point3d d(dot(a1, n1), dot(a2, n2), dot(a3, n3));
    return point3d(triple(d, y, z),
                   triple(x, d, z),
                   triple(x, y, d)) / triple(n1, n2, n3);
}
```

Bây giờ bạn có thể tự tìm các cách tiếp cận cho những phép toán hình học thông thường để làm quen với tất cả những điều này.
