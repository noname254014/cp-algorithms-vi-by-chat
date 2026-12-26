---
tags:
  - Original
---

> **B?n d?ch:** [B?i g?c](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/geometry/basic-geometry.md); gi?y ph?p [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Hình học cơ bản

Trong bài viết này chúng ta sẽ xem xét các phép toán cơ bản trên các điểm trong không gian Euclide, duy trì nền tảng của toàn bộ hình học giải tích.
Chúng ta sẽ xem xét đối với từng điểm $\mathbf r$ vectơ $\vec{\mathbf r}$ hướng từ $\mathbf 0$ đến $\mathbf r$.
Sau này chúng ta sẽ không phân biệt giữa $\mathbf r$ và $\vec{\mathbf r}$ và sử dụng thuật ngữ **điểm** làm từ đồng nghĩa với **vector**.

## Hoạt động tuyến tính

Cả hai điểm 2D và 3D đều duy trì không gian tuyến tính, có nghĩa là đối với chúng, tổng số điểm và phép nhân điểm với một số nào đó đều được xác định. Dưới đây là những triển khai cơ bản cho 2D:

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
Và điểm 3D:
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

Ở đây `ftype` là một số loại được sử dụng cho tọa độ, thường là `int`, `double` hoặc `long long`.

##Chấm sản phẩm

### Định nghĩa
Tích số chấm (hoặc vô hướng) $\mathbf a \cdot \mathbf b$ cho vectơ $\mathbf a$ và $\mathbf b$ có thể được xác định theo hai cách giống nhau.
Về mặt hình học, nó là tích của chiều dài của vectơ thứ nhất với chiều dài hình chiếu của vectơ thứ hai lên vectơ thứ nhất.
Như bạn có thể thấy từ hình ảnh bên dưới, hình chiếu này không có gì khác ngoài $|\mathbf a| \cos \theta$ trong đó $\theta$ là góc giữa $\mathbf a$ và $\mathbf b$. Như vậy $\mathbf a\cdot  \mathbf b = |\mathbf a| \cos \theta \cdot |\mathbf b|$.

<div style="text-align: center;">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/3/3e/Dot_Product.svg/300px-Dot_Product.svg.png" alt="">
</div>

Tích số chấm có một số đặc tính đáng chú ý:

1. $\mathbf a \cdot \mathbf b = \mathbf b \cdot \mathbf a$
2. $(\alpha \cdot \mathbf a)\cdot \mathbf b = \alpha \cdot (\mathbf a \cdot \mathbf b)$
3. $(\mathbf a + \mathbf b)\cdot \mathbf c = \mathbf a \cdot \mathbf c + \mathbf b \cdot \mathbf c$

tức là nó là một hàm giao hoán tuyến tính đối với cả hai đối số.
Hãy ký hiệu các vectơ đơn vị là

$$\mathbf e_x = \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}, \mathbf e_y = \begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix}, \mathbf e_z = \begin{pmatrix} 0 \\ 0 \\ 1 \end{pmatrix}.$$

Với ký hiệu này chúng ta có thể viết vectơ $\mathbf r = (x;y;z)$ là $r = x \cdot \mathbf e_x + y \cdot \mathbf e_y + z \cdot \mathbf e_z$.
Và vì đối với vectơ đơn vị

$$\mathbf e_x\cdot \mathbf e_x = \mathbf e_y\cdot \mathbf e_y = \mathbf e_z\cdot \mathbf e_z = 1,\\
\mathbf e_x\cdot \mathbf e_y = \mathbf e_y\cdot \mathbf e_z = \mathbf e_z\cdot \mathbf e_x = 0$$

chúng ta có thể thấy điều đó về mặt tọa độ cho $\mathbf a = (x_1;y_1;z_1)$ và $\mathbf b = (x_2;y_2;z_2)$ giữ

$$\mathbf a\cdot \mathbf b = (x_1 \cdot \mathbf e_x + y_1 \cdot\mathbf e_y + z_1 \cdot\mathbf e_z)\cdot( x_2 \cdot\mathbf e_x + y_2 \cdot\mathbf e_y + z_2 \cdot\mathbf e_z) = x_1 x_2 + y_1 y_2 + z_1 z_2$$

Đó cũng là định nghĩa đại số của tích chấm.
Từ đó chúng ta có thể viết các hàm tính toán nó.

```{.cpp file=dotproduct}
ftype dot(point2d a, point2d b) {
    return a.x * b.x + a.y * b.y;
}
ftype dot(point3d a, point3d b) {
    return a.x * b.x + a.y * b.y + a.z * b.z;
}
```

Khi giải bài toán, người ta nên sử dụng định nghĩa đại số để tính tích vô hướng, nhưng hãy ghi nhớ định nghĩa hình học và các tính chất để sử dụng nó.

### Của cải

Chúng ta có thể định nghĩa nhiều tính chất hình học thông qua tích vô hướng.
Ví dụ

1. Định mức $\mathbf a$ (chiều dài bình phương): $|\mathbf a|^2 = \mathbf a\cdot \mathbf a$
2. Độ dài của $\mathbf a$: $|\mathbf a| = \sqrt{\mathbf a\cdot \mathbf a}$
3. Chiếu $\mathbf a$ lên $\mathbf b$: $\dfrac{\mathbf a\cdot\mathbf b}{|\mathbf b|}$
4. Góc giữa các vectơ: $\arccos \left(\dfrac{\mathbf a\cdot \mathbf b}{|\mathbf a| \cdot |\mathbf b|}\right)$
5. Từ điểm trước, chúng ta có thể thấy rằng tích vô hướng là dương nếu góc giữa chúng nhọn, âm nếu nó tù và bằng 0 nếu chúng trực giao, tức là chúng tạo thành một góc vuông.

Lưu ý rằng tất cả các hàm này không phụ thuộc vào số lượng kích thước, do đó chúng sẽ giống nhau đối với trường hợp 2D và 3D:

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

Để xem thuộc tính quan trọng tiếp theo, chúng ta nên xem xét tập hợp các điểm $\mathbf r$ mà $\mathbf r\cdot \mathbf a = C$ đối với một số hằng số cố định $C$.
Bạn có thể thấy rằng tập hợp các điểm này chính xác là tập hợp các điểm mà phép chiếu lên $\mathbf a$ là điểm $C \cdot \dfrac{\mathbf a}{|\mathbf a| ^ 2}$ và chúng tạo thành một siêu phẳng trực giao với $\mathbf a$.
Bạn có thể thấy vectơ $\mathbf a$ cùng với một số vectơ như vậy có cùng tích chấm với nó ở dạng 2D trên hình bên dưới:

<div style="text-align: center;">
  <img src="https://i.imgur.com/eyO7St4.png" alt="Các vectơ có cùng tích chấm với a">
</div>

Trong 2D, các vectơ này sẽ tạo thành một đường thẳng, trong 3D, chúng sẽ tạo thành một mặt phẳng.
Lưu ý rằng kết quả này cho phép chúng tôi xác định một đường ở dạng 2D là $\mathbf r\cdot \mathbf n=C$ hoặc $(\mathbf r - \mathbf r_0)\cdot \mathbf n=0$ trong đó $\mathbf n$ là vectơ trực giao với đường thẳng và $\mathbf r_0$ là bất kỳ vectơ nào đã có trên đường và $C = \mathbf r_0\cdot \mathbf n$.
Theo cách tương tự, một mặt phẳng có thể được xác định trong không gian 3D.

## Sản phẩm chéo

### Sự định nghĩa

Giả sử bạn có ba vectơ $\mathbf a$, $\mathbf b$ và $\mathbf c$ trong không gian 3D được nối thành một đường song song như trong hình bên dưới:
<div style="text-align: center;">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/3/3e/Parallelepiped_volume.svg/250px-Parallelepiped_volume.svg.png" alt="Ba vectơ">
</div>

Bạn sẽ tính khối lượng của nó như thế nào?
Ở trường, chúng ta biết rằng chúng ta nên nhân diện tích của đáy với chiều cao, tức là hình chiếu của $\mathbf a$ theo hướng trực giao với đáy.
Điều đó có nghĩa là nếu chúng ta định nghĩa $\mathbf b \times \mathbf c$ là vectơ trực giao với cả $\mathbf b$ và $\mathbf c$ và có độ dài bằng diện tích hình bình hành được tạo bởi $\mathbf b$ và $\mathbf c$ thì $|\mathbf a\cdot (\mathbf b\times\mathbf c)|$ sẽ bằng thể tích của hình bình hành.
Để đảm bảo tính toàn vẹn, chúng ta sẽ nói rằng $\mathbf b\times \mathbf c$ sẽ luôn được hướng theo cách sao cho phép quay từ vectơ $\mathbf b$ đến vectơ $\mathbf c$ từ điểm $\mathbf b\times \mathbf c$ luôn ngược chiều kim đồng hồ (xem hình bên dưới).

<div style="text-align: center;">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/b/b0/Cross_product_vector.svg/250px-Cross_product_vector.svg.png" alt="sản phẩm chéo">
</div>

Điều này xác định tích chéo (hoặc vectơ) $\mathbf b\times \mathbf c$ của vectơ $\mathbf b$ và $\mathbf c$ và tích ba $\mathbf a\cdot(\mathbf b\times \mathbf c)$ của vectơ $\mathbf a$, $\mathbf b$ và $\mathbf c$.

Một số tính chất đáng chú ý của sản phẩm chéo và sản phẩm ba:

1. $\mathbf a\times \mathbf b = -\mathbf b\times \mathbf a$
2. $(\alpha \cdot \mathbf a)\times \mathbf b = \alpha \cdot (\mathbf a\times \mathbf b)$
3. Với bất kỳ $\mathbf b$ và $\mathbf c$ nào, có chính xác một vectơ $\mathbf r$ sao cho $\mathbf a\cdot (\mathbf b\times \mathbf c) = \mathbf a\cdot\mathbf r$ cho bất kỳ vectơ nào $\mathbf a$. <br>Thật vậy, nếu có hai vectơ như vậy $\mathbf r_1$ và $\mathbf r_2$ thì $\mathbf a\cdot (\mathbf r_1 - \mathbf r_2)=0$ cho tất cả các vectơ $\mathbf a$ chỉ có thể thực hiện được khi $\mathbf r_1 = \mathbf r_2$.
4. $\mathbf a\cdot (\mathbf b\times \mathbf c) = \mathbf b\cdot (\mathbf c\times \mathbf a) = -\mathbf a\cdot( \mathbf c\times \mathbf b)$
5. $(\mathbf a + \mathbf b)\times \mathbf c = \mathbf a\times \mathbf c + \mathbf b\times \mathbf c$.
    Quả thực với mọi vectơ $\mathbf r$ chuỗi phương trình đúng:

\[\mathbf r\cdot( (\mathbf a + \mathbf b)\times \mathbf c) = (\mathbf a + \mathbf b) \cdot (\mathbf c\times \mathbf r) = \mathbf a \cdot(\mathbf c\times \mathbf r) + \mathbf b\cdot(\mathbf c\times \mathbf r) = \mathbf r\cdot (\mathbf a\times \mathbf c) + \mathbf r\cdot(\mathbf b\times \mathbf c) = \mathbf r\cdot(\mathbf a\times \mathbf c + \mathbf b\times \mathbf c)\]

Điều đó chứng tỏ $(\mathbf a + \mathbf b)\times \mathbf c = \mathbf a\times \mathbf c + \mathbf b\times \mathbf c$ do điểm 3.

6. $|\mathbf a\times \mathbf b|=|\mathbf a| \cdot |\mathbf b| \sin \theta$ trong đó $\theta$ là góc giữa $\mathbf a$ và $\mathbf b$, vì $|\mathbf a\times \mathbf b|$ bằng diện tích hình bình hành được tạo bởi $\mathbf a$ và $\mathbf b$.

Với tất cả những điều này và phương trình sau đây đúng cho các vectơ đơn vị

$$\mathbf e_x\times \mathbf e_x = \mathbf e_y\times \mathbf e_y = \mathbf e_z\times \mathbf e_z = \mathbf 0,\\
\mathbf e_x\times \mathbf e_y = \mathbf e_z,~\mathbf e_y\times \mathbf e_z = \mathbf e_x,~\mathbf e_z\times \mathbf e_x = \mathbf e_y$$

chúng ta có thể tính tích chéo của $\mathbf a = (x_1;y_1;z_1)$ và $\mathbf b = (x_2;y_2;z_2)$ ở dạng tọa độ:

$$\mathbf a\times \mathbf b = (x_1 \cdot \mathbf e_x + y_1 \cdot \mathbf e_y + z_1 \cdot \mathbf e_z)\times (x_2 \cdot \mathbf e_x + y_2 \cdot \mathbf e_y + z_2 \cdot \mathbf e_z) =$$

$$(y_1 z_2 - z_1 y_2)\mathbf e_x  + (z_1 x_2 - x_1 z_2)\mathbf e_y + (x_1 y_2 - y_1 x_2)\mathbf e_z$$

Mà cũng có thể được viết ở dạng thanh lịch hơn:

$$\mathbf a\times \mathbf b = \begin{vmatrix}\mathbf e_x & \mathbf e_y & \mathbf e_z \\ x_1 & y_1 & z_1 \\ x_2 & y_2 & z_2 \end{vmatrix},~a\cdot(b\times c) = \begin{vmatrix} x_1 & y_1 & z_1 \\ x_2 & y_2 & z_2 \\ x_3 & y_3 & z_3 \end{vmatrix}$$

Ở đây $| \cdot |$ là viết tắt của định thức của ma trận.

Một số loại tích chéo (cụ thể là tích giả vô hướng) cũng có thể được triển khai trong trường hợp 2D.
Nếu chúng ta muốn tính diện tích hình bình hành được hình thành bởi các vectơ $\mathbf a$ và $\mathbf b$ thì chúng ta sẽ tính $|\mathbf e_z\cdot(\mathbf a\times \mathbf b)| = |x_1 y_2 - y_1 x_2|$.
Một cách khác để có được kết quả tương tự là nhân $|\mathbf a|$ (cạnh của hình bình hành) với chiều cao, tức là hình chiếu của vectơ $\mathbf b$ lên vectơ $\mathbf a$ được quay bởi $90^\circ$, lần lượt là $\widehat{\mathbf a}=(-y_1;x_1)$.
Tức là để tính $|\widehat{\mathbf a}\cdot\mathbf b|=|x_1y_2 - y_1 x_2|$.

Nếu chúng ta xem xét dấu thì diện tích sẽ dương nếu phép quay từ $\mathbf a$ đến $\mathbf b$ (tức là từ góc nhìn của điểm $\mathbf e_z$) được thực hiện ngược chiều kim đồng hồ và ngược lại là âm.
Điều đó xác định sản phẩm giả vô hướng.
Lưu ý rằng nó cũng bằng $|\mathbf a| \cdot |\mathbf b| \sin \theta$ trong đó $\theta$ là góc từ $\mathbf a$ đến $\mathbf b$ đếm ngược chiều kim đồng hồ (và âm nếu xoay theo chiều kim đồng hồ).

Hãy thực hiện tất cả những thứ này!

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

### Của cải

Đối với tích chéo, nó bằng vectơ 0 nếu các vectơ $\mathbf a$ và $\mathbf b$ thẳng hàng (chúng tạo thành một đường chung, tức là chúng song song).
Điều tương tự cũng đúng đối với tích ba, nó bằng 0 nếu các vectơ $\mathbf a$, $\mathbf b$ và $\mathbf c$ là đồng phẳng (chúng tạo thành một mặt phẳng chung).

Từ đó chúng ta có thể thu được các phương trình phổ quát xác định đường thẳng và mặt phẳng.
Một đường thẳng có thể được xác định thông qua vectơ chỉ hướng $\mathbf d$ và điểm ban đầu $\mathbf r_0$ hoặc bằng hai điểm $\mathbf a$ và $\mathbf b$.
Nó được định nghĩa là $(\mathbf r - \mathbf r_0)\times\mathbf d=0$ hoặc $(\mathbf r - \mathbf a)\times (\mathbf b - \mathbf a) = 0$.
Đối với mặt phẳng, nó có thể được xác định bởi ba điểm $\mathbf a$, $\mathbf b$ và $\mathbf c$ là $(\mathbf r - \mathbf a)\cdot((\mathbf b - \mathbf a)\times (\mathbf c - \mathbf a))=0$ hoặc bằng điểm ban đầu $\mathbf r_0$ và hai vectơ chỉ phương nằm trong mặt phẳng này $\mathbf d_1$ và $\mathbf d_2$: $(\mathbf r - \mathbf r_0)\cdot(\mathbf d_1\times \mathbf d_2)=0$.

Trong 2D, tích giả vô hướng cũng có thể được sử dụng để kiểm tra hướng giữa hai vectơ vì nó dương nếu phép quay từ vectơ thứ nhất sang vectơ thứ hai ngược chiều kim đồng hồ và âm nếu ngược lại.
Và tất nhiên, nó có thể được sử dụng để tính diện tích đa giác, được mô tả trong một bài viết khác.
Một sản phẩm ba có thể được sử dụng cho cùng một mục đích trong không gian 3D.

## Bài tập

### Đường giao nhau

Có nhiều cách có thể để xác định một đường trong 2D và bạn không nên ngần ngại kết hợp chúng.
Ví dụ: chúng ta có hai đường thẳng và chúng ta muốn tìm giao điểm của chúng.
Chúng ta có thể nói rằng tất cả các điểm từ dòng đầu tiên có thể được tham số hóa thành $\mathbf r = \mathbf a_1 + t \cdot \mathbf d_1$ trong đó $\mathbf a_1$ là điểm ban đầu, $\mathbf d_1$ là hướng và $t$ là một số tham số thực.
Đối với dòng thứ hai tất cả các điểm của nó phải thỏa mãn $(\mathbf r - \mathbf a_2)\times \mathbf d_2=0$. Từ đó chúng ta có thể dễ dàng tìm thấy tham số $t$:

$$(\mathbf a_1 + t \cdot \mathbf d_1 - \mathbf a_2)\times \mathbf d_2=0 \quad\Rightarrow\quad t = \dfrac{(\mathbf a_2 - \mathbf a_1)\times\mathbf d_2}{\mathbf d_1\times \mathbf d_2}$$

Hãy thực hiện chức năng để giao nhau hai dòng.

```{.cpp file=basic_line_intersection}
point2d intersect(point2d a1, point2d d1, point2d a2, point2d d2) {
    return a1 + cross(a2 - a1, d2) / cross(d1, d2) * d1;
}
```

### Giao lộ máy bay

Tuy nhiên, đôi khi có thể khó sử dụng một số hiểu biết về hình học.
Ví dụ: bạn có ba mặt phẳng được xác định bởi các điểm ban đầu $\mathbf a_i$ và chỉ đường $\mathbf d_i$ và bạn muốn tìm điểm giao nhau của chúng.
Bạn có thể lưu ý rằng bạn chỉ cần giải hệ phương trình:

$$\begin{cases}\mathbf r\cdot \mathbf n_1 = \mathbf a_1\cdot \mathbf n_1, \\ \mathbf r\cdot \mathbf n_2 = \mathbf a_2\cdot \mathbf n_2, \\ \mathbf r\cdot \mathbf n_3 = \mathbf a_3\cdot \mathbf n_3\end{cases}$$

Thay vì suy nghĩ về phương pháp hình học, bạn có thể tính ra một phương pháp đại số có thể thu được ngay lập tức.
Ví dụ, nếu bạn đã triển khai một lớp điểm, bạn sẽ dễ dàng giải hệ này bằng cách sử dụng quy tắc Cramer vì tích ba chỉ đơn giản là định thức của ma trận thu được từ các vectơ là các cột của nó:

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

Bây giờ bạn có thể thử tự mình tìm ra các cách tiếp cận cho các phép toán hình học thông thường để làm quen với tất cả những thứ này.
