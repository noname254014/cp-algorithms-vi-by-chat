---
tags:
  - Translated
e_maxx_link: circle_tangents
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/geometry/tangents-to-two-circles.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Tìm các tiếp tuyến chung của hai đường tròn

Cho hai đường tròn. Yêu cầu tìm tất cả các tiếp tuyến chung của chúng, tức là tất cả các đường thẳng tiếp xúc với cả hai đường tròn đồng thời.

Thuật toán được mô tả cũng sẽ hoạt động trong trường hợp khi một (hoặc cả hai) đường tròn suy biến thành điểm. Vì vậy, thuật toán này cũng có thể được dùng để tìm tiếp tuyến của đường tròn đi qua một điểm cho trước.


## Số tiếp tuyến chung
Số tiếp tuyến chung của hai đường tròn có thể là **0, 1, 2, 3, 4** và **vô hạn**.
Hãy nhìn các hình cho các trường hợp khác nhau.
<div style="text-align: center;">
  <img src="tangents-to-two-circles.png" alt=""Các trường hợp tiếp tuyến chung khác nhau của hai đường tròn"">
</div>

Ở đây, ta sẽ không xét các trường hợp **suy biến**, tức là *khi hai đường tròn trùng nhau (trong trường hợp này chúng có vô số tiếp tuyến chung), hoặc một đường tròn nằm trong đường tròn kia (trong trường hợp này chúng không có tiếp tuyến chung, hoặc nếu hai đường tròn tiếp xúc nhau thì có một tiếp tuyến chung).*

Trong hầu hết các trường hợp, hai đường tròn có **bốn** tiếp tuyến chung.

Nếu hai đường tròn **tiếp xúc nhau**, chúng sẽ có ba tiếp tuyến chung, nhưng điều này có thể hiểu là trường hợp suy biến: như thể hai tiếp tuyến trùng nhau.

Hơn nữa, thuật toán được mô tả dưới đây sẽ hoạt động trong trường hợp khi một hoặc cả hai đường tròn có bán kính bằng không: trong trường hợp này sẽ có, tương ứng, hai hoặc một tiếp tuyến chung.

Tóm lại, ta sẽ luôn tìm **bốn tiếp tuyến** cho tất cả các trường hợp ngoại trừ trường hợp vô hạn tiếp tuyến (Trường hợp vô hạn tiếp tuyến cần được xử lý riêng và không được bàn ở đây). Trong các trường hợp suy biến, một số tiếp tuyến sẽ trùng nhau, nhưng tuy vậy, các trường hợp này vẫn khớp với bức tranh tổng quát.



## Thuật toán
Để đơn giản hóa thuật toán, ta sẽ giả sử, mà không mất tính tổng quát, rằng tâm của đường tròn thứ nhất có tọa độ $(0, 0)$. (Nếu không phải vậy, điều này có thể đạt được bằng cách chỉ dịch toàn bộ hình, và sau khi tìm được nghiệm, dịch các đường thẳng thu được trở lại.)

Ký hiệu $r_1$ và $r_2$ là bán kính của đường tròn thứ nhất và thứ hai, và $(v_x,v_y)$ là tọa độ của tâm đường tròn thứ hai và điểm $v$ khác với gốc. (Lưu ý: ta không xét trường hợp cả hai đường tròn giống nhau).

Để giải bài toán, ta tiếp cận nó một cách thuần túy **đại số**. Ta cần tìm tất cả các đường thẳng có dạng $ax + by + c = 0$ nằm ở khoảng cách $r_1$ từ gốc tọa độ, và ở khoảng cách $r_2$ từ điểm $v$. Ngoài ra, ta đặt điều kiện chuẩn hóa đường thẳng: tổng các bình phương của các hệ số phải bằng một (điều này cần thiết, nếu không cùng một đường thẳng sẽ tương ứng với vô số biểu diễn có dạng $ax + by + c = 0$). Tổng cộng ta có hệ phương trình sau cho các $a, b, c$ mong muốn:

$$\begin{align}
a^2 + b^2 &= 1 \\\mid a \cdot 0 + b \cdot 0 + c \mid &= r_1 \\\mid a \cdot v_x + b \cdot v_y + c \mid &= r_2
\end{align}$$

Để loại bỏ dấu giá trị tuyệt đối, lưu ý rằng chỉ có bốn cách mở dấu giá trị tuyệt đối trong hệ này. Tất cả các cách này có thể được xét trong trường hợp tổng quát, nếu ta hiểu việc mở dấu giá trị tuyệt đối là việc hệ số ở vế phải có thể được nhân với -1. Nói cách khác, ta chuyển sang hệ sau:

$$\begin{align}
a^2 + b^2 &= 1 \\
c &= \pm r_1 \\
a \cdot v_x + b \cdot v_y + c &= \pm r_2
\end{align}$$


Đưa vào ký hiệu $d_1 = \pm r_1$ và $d_2 = \pm r_2$, ta đi đến kết luận rằng hệ phải có bốn nghiệm:

$$\begin{align}
a^2 + b^2 &= 1 \\
c &= d_1 \\
a \cdot v_x + b \cdot v_y + c &= d_2
\end{align}$$

Việc giải hệ này quy về việc giải một phương trình bậc hai. Ta sẽ bỏ qua tất cả các tính toán dài dòng, và đưa ngay đáp án:

$$\begin{align}
a &= {( d_2 - d_1 ) v_x \pm v_y \sqrt{v_x^2 + v_y^2-(d_2-d_1)^2} \over {v_x^2 + v_y^2} } \\
b &= {( d_2 - d_1 ) v_y \pm v_x \sqrt{v_x^2 + v_y^2-(d_2-d_1)^2} \over {v_x^2 + v_y^2} } \\
c &= d_1
\end{align}$$

Tổng cộng ta có tám nghiệm thay vì bốn. Tuy nhiên, dễ hiểu được các nghiệm thừa xuất hiện ở đâu: thực tế, trong hệ sau, chỉ cần lấy một nghiệm (ví dụ, nghiệm đầu tiên). Thực ra, ý nghĩa hình học của việc ta lấy $\pm r_1$ và $\pm r_2$ rất rõ: ta thực sự đang phân loại xem đường thẳng nằm ở phía nào của mỗi đường tròn. Vì vậy, hai cách xuất hiện khi giải hệ sau là thừa: chỉ cần chọn một trong hai nghiệm (chỉ là, tất nhiên, trong cả bốn trường hợp, phải chọn cùng một họ nghiệm).

Điều cuối cùng ta chưa xét là **cách dịch chuyển các đường thẳng** trong trường hợp khi đường tròn thứ nhất ban đầu không nằm tại gốc. Tuy nhiên, mọi thứ đều đơn giản ở đây: từ tính tuyến tính của phương trình đường thẳng suy ra rằng giá trị $a \cdot x_0 + b \cdot y_0$ (trong đó $x_0$ và $y_0$ là tọa độ tâm ban đầu của đường tròn thứ nhất) phải được trừ khỏi hệ số $c$.

##Cài đặt
Trước tiên ta mô tả tất cả các cấu trúc dữ liệu cần thiết và các định nghĩa phụ trợ khác:

```point-line-circle-struct
struct pt {
    double x, y;

    pt operator- (pt p) {
        pt res = { x-p.x, y-p.y };
        return res;
    }
};

struct circle : pt {
    double r;
};

struct line {
    double a, b, c;
};

const double EPS = 1E-9;

double sqr (double a) {
    return a * a;
}
```
Sau đó chính lời giải có thể được viết như sau (trong đó hàm chính để gọi là hàm thứ hai; và hàm thứ nhất là hàm phụ trợ):

```find-tangents-to-two-circles
void tangents (pt c, double r1, double r2, vector<line> & ans) {
    double r = r2 - r1;
    double z = sqr(c.x) + sqr(c.y);
    double d = z - sqr(r);
    if (d < -EPS)  return;
    d = sqrt (abs (d));
    line l;
    l.a = (c.x * r + c.y * d) / z;
    l.b = (c.y * r - c.x * d) / z;
    l.c = r1;
    ans.push_back (l);
}

vector<line> tangents (circle a, circle b) {
    vector<line> ans;
    for (int i=-1; i<=1; i+=2)
        for (int j=-1; j<=1; j+=2)
            tangents (b-a, a.r*i, b.r*j, ans);
    for (size_t i=0; i<ans.size(); ++i)
        ans[i].c -= ans[i].a * a.x + ans[i].b * a.y;
    return ans;
}
```

## Bài tập

[TIMUS 1163 Chapaev](https://acm.timus.ru/problem.aspx?space=1&num=1163)
