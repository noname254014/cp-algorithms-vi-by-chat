---
tags:
  - Translated
e_maxx_link: flow_with_limits
---

# Luồng có nhu cầu { #flows-with-demands }

Trong một mạng luồng thông thường, luồng trên một cạnh chỉ bị chặn trên bởi sức chứa $c(e)$ và chặn dưới bởi 0.
Trong bài viết này ta sẽ bàn về các mạng luồng, trong đó ta yêu cầu thêm rằng luồng trên mỗi cạnh phải có một lượng nhất định, tức là ta chặn luồng từ dưới bởi một hàm **nhu cầu** $d(e)$:

$$ d(e) \le f(e) \le c(e)$$

Như vậy mỗi cạnh có một giá trị luồng tối thiểu mà ta bắt buộc phải cho qua cạnh đó.

Đây là sự tổng quát hóa của bài toán luồng thông thường, vì đặt $d(e) = 0$ cho mọi cạnh $e$ sẽ cho ta một mạng luồng thông thường.
Lưu ý rằng trong mạng luồng thông thường, việc tìm một luồng hợp lệ là vô cùng đơn giản — chỉ cần đặt $f(e) = 0$ là đã có một luồng hợp lệ.
Tuy nhiên nếu luồng trên mỗi cạnh phải thỏa mãn một nhu cầu, thì việc tìm một luồng hợp lệ bỗng trở nên khá phức tạp.

Ta sẽ xét hai bài toán:

1. tìm một luồng bất kỳ thỏa mãn mọi ràng buộc
2. tìm một luồng tối thiểu thỏa mãn mọi ràng buộc

## Tìm một luồng bất kỳ { #finding-an-arbitrary-flow }

Ta thực hiện các thay đổi sau trên mạng.
Ta thêm một nguồn mới $s'$ và một đích mới $t'$, một cạnh mới từ nguồn $s'$ đến mọi đỉnh khác, một cạnh mới từ mọi đỉnh đến đích $t'$, và một cạnh từ $t$ đến $s$.
Ngoài ra ta định nghĩa hàm sức chứa mới $c'$ như sau:

- $c'((s', v)) = \sum_{u \in V} d((u, v))$ cho mỗi cạnh $(s', v)$.
- $c'((v, t')) = \sum_{w \in V} d((v, w))$ cho mỗi cạnh $(v, t')$.
- $c'((u, v)) = c((u, v)) - d((u, v))$ cho mỗi cạnh $(u, v)$ trong mạng cũ.
- $c'((t, s)) = \infty$

Nếu mạng mới có một luồng bão hòa (một luồng mà mọi cạnh đi ra từ $s'$ đều được lấp đầy, tương đương với mọi cạnh đi vào $t'$ đều được lấp đầy), thì mạng có nhu cầu có một luồng hợp lệ, và luồng thực tế có thể dễ dàng khôi phục lại từ mạng mới.
Ngược lại, không tồn tại luồng nào thỏa mãn mọi điều kiện.
Vì luồng bão hòa phải là luồng cực đại, nó có thể được tìm bởi bất kỳ thuật toán luồng cực đại nào, như [thuật toán Edmonds-Karp](edmonds_karp.md) hoặc [thuật toán Push-relabel](push-relabel.md).

Tính đúng đắn của các phép biến đổi này khó hiểu hơn.
Ta có thể nghĩ về nó theo cách sau:
Mỗi cạnh $e = (u, v)$ có $d(e) > 0$ ban đầu được thay bằng hai cạnh: một cạnh có sức chứa $d(i)$, và cạnh kia có $c(i) - d(i)$.
Ta muốn tìm một luồng bão hòa cạnh thứ nhất (tức là luồng trên cạnh này phải bằng sức chứa của nó).
Cạnh thứ hai ít quan trọng hơn — luồng trên nó có thể nhận giá trị bất kỳ, miễn là không vượt quá sức chứa.
Xét mỗi cạnh bắt buộc phải bão hòa, ta thực hiện phép toán sau:
vẽ một cạnh từ nguồn mới $s'$ đến đỉnh cuối $v$ của nó, vẽ một cạnh từ đỉnh đầu $u$ của nó đến đích mới $t'$, xóa chính cạnh đó, và từ đích cũ $t$ đến nguồn cũ $s$ ta vẽ một cạnh có sức chứa vô hạn.
Qua các thao tác này, ta mô phỏng việc cạnh này bị bão hòa — từ $v$ sẽ có thêm $d(e)$ luồng đi ra (ta mô phỏng bằng một nguồn mới cấp đúng lượng luồng cho $v$), và $u$ cũng sẽ đẩy thêm $d(e)$ luồng (nhưng thay vì dọc cạnh cũ, luồng này sẽ đi thẳng đến đích mới $t'$).
Một luồng có giá trị $d(e)$, vốn chảy dọc đường $s - \dots - u - v - \dots t$, giờ đây có thể đi theo đường mới $s' - v - \dots - t - s - \dots - u - t'$.
Điều duy nhất được đơn giản hóa trong định nghĩa mạng mới là: nếu thủ tục tạo ra nhiều cạnh giữa cùng một cặp đỉnh, thì chúng được gộp thành một cạnh duy nhất với sức chứa bằng tổng.

## Luồng tối thiểu { #minimal-flow }

Lưu ý rằng dọc cạnh $(t, s)$ (từ đích cũ đến nguồn cũ) với sức chứa $\infty$ chảy toàn bộ luồng của mạng cũ tương ứng.
Tức là sức chứa của cạnh này ảnh hưởng đến giá trị luồng của mạng cũ.
Bằng cách cho cạnh này một sức chứa đủ lớn (tức là $\infty$), luồng của mạng cũ là không giới hạn.
Bằng cách giới hạn cạnh này bởi các sức chứa nhỏ hơn, giá trị luồng sẽ giảm.
Tuy nhiên nếu ta giới hạn cạnh này bởi một giá trị quá nhỏ, thì mạng sẽ không có lời giải bão hòa, tức là lời giải tương ứng cho mạng gốc sẽ không thỏa mãn nhu cầu của các cạnh.
Rõ ràng ở đây ta có thể dùng tìm kiếm nhị phân để tìm giá trị nhỏ nhất mà mọi ràng buộc vẫn được thỏa mãn.
Điều này cho ta luồng tối thiểu của mạng gốc.
