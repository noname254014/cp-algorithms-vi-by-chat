---
tags:
  - Translated
e_maxx_link: flow_with_limits
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/flow_with_demands.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Dòng chảy có nhu cầu

Trong một mạng dòng chảy thông thường, dòng chảy trên một cạnh chỉ bị chặn trên bởi sức chứa $c(e)$ và chặn dưới bởi 0.
Trong bài viết này ta sẽ bàn về các mạng dòng chảy, trong đó ta yêu cầu thêm rằng dòng chảy trên mỗi cạnh phải có một lượng nhất định, tức là ta chặn dòng chảy từ dưới bởi một hàm **nhu cầu** $d(e)$:

$$ d(e) \le f(e) \le c(e)$$

Như vậy mỗi cạnh có một giá trị dòng chảy tối thiểu mà ta bắt buộc phải cho qua cạnh đó.

Đây là sự tổng quát hóa của bài toán dòng chảy thông thường, vì đặt $d(e) = 0$ cho mọi cạnh $e$ sẽ cho ta một mạng dòng chảy thông thường.
Lưu ý rằng trong mạng dòng chảy thông thường, việc tìm một dòng chảy hợp lệ là cực kỳ tầm thường — chỉ cần đặt $f(e) = 0$ là đã có một dòng chảy hợp lệ.
Tuy nhiên nếu dòng chảy trên mỗi cạnh phải thỏa mãn một nhu cầu, thì việc tìm một dòng chảy hợp lệ bỗng trở nên khá phức tạp.

Ta sẽ xét hai bài toán:

1. tìm một dòng chảy bất kỳ thỏa mãn mọi ràng buộc
2. tìm một dòng chảy tối thiểu thỏa mãn mọi ràng buộc

## Tìm một dòng chảy bất kỳ

Ta thực hiện các thay đổi sau trên mạng.
Ta thêm một nguồn mới $s'$ và một bể mới $t'$, một cạnh mới từ nguồn $s'$ đến mọi đỉnh khác, một cạnh mới từ mọi đỉnh đến bể $t'$, và một cạnh từ $t$ đến $s$.
Ngoài ra ta định nghĩa hàm sức chứa mới $c'$ như sau:

- $c'((s', v)) = \sum_{u \in V} d((u, v))$ cho mỗi cạnh $(s', v)$.
- $c'((v, t')) = \sum_{w \in V} d((v, w))$ cho mỗi cạnh $(v, t')$.
- $c'((u, v)) = c((u, v)) - d((u, v))$ cho mỗi cạnh $(u, v)$ trong mạng cũ.
- $c'((t, s)) = \infty$

Nếu mạng mới có một dòng chảy bão hòa (một dòng chảy mà mọi cạnh đi ra từ $s'$ đều được lấp đầy, tương đương với mọi cạnh đi vào $t'$ đều được lấp đầy), thì mạng có nhu cầu có một dòng chảy hợp lệ, và dòng chảy thực tế có thể dễ dàng khôi phục lại từ mạng mới.
Ngược lại, không tồn tại dòng chảy nào thỏa mãn mọi điều kiện.
Vì dòng chảy bão hòa phải là dòng chảy cực đại, nó có thể được tìm bởi bất kỳ thuật toán dòng chảy cực đại nào, như [thuật toán Edmonds-Karp](edmonds_karp.md) hoặc [thuật toán Push-relabel](push-relabel.md).

Tính đúng đắn của các phép biến đổi này khó hiểu hơn.
Ta có thể nghĩ về nó theo cách sau:
Mỗi cạnh $e = (u, v)$ có $d(e) > 0$ ban đầu được thay bằng hai cạnh: một cạnh có sức chứa $d(i)$, và cạnh kia có $c(i) - d(i)$.
Ta muốn tìm một dòng chảy bão hòa cạnh thứ nhất (tức là dòng chảy dọc cạnh này phải bằng sức chứa của nó).
Cạnh thứ hai ít quan trọng hơn — dòng chảy dọc nó có thể là bất cứ giá trị nào, miễn là không vượt quá sức chứa.
Xét mỗi cạnh bắt buộc phải bão hòa, ta thực hiện phép toán sau:
vẽ một cạnh từ nguồn mới $s'$ đến đầu cuối $v$ của nó, vẽ một cạnh từ đầu đầu $u$ đến bể mới $t'$, xóa chính cạnh đó, và từ bể cũ $t$ đến nguồn cũ $s$ ta vẽ một cạnh có sức chứa vô hạn.
Qua các thao tác này, ta mô phỏng việc cạnh này bị bão hòa — từ $v$ sẽ có thêm $d(e)$ dòng chảy đi ra (ta mô phỏng bằng một nguồn mới cấp đúng lượng dòng chảy cho $v$), và $u$ cũng sẽ đẩy thêm $d(e)$ dòng chảy (nhưng thay vì dọc cạnh cũ, dòng chảy này sẽ đi thẳng đến bể mới $t'$).
Một dòng chảy có giá trị $d(e)$, vốn chảy dọc đường $s - \dots - u - v - \dots t$, giờ đây có thể đi theo đường mới $s' - v - \dots - t - s - \dots - u - t'$.
Điều duy nhất được đơn giản hóa trong định nghĩa mạng mới là: nếu thủ tục tạo ra nhiều cạnh giữa cùng một cặp đỉnh, thì chúng được gộp thành một cạnh duy nhất với sức chứa bằng tổng.

## Dòng chảy tối thiểu

Lưu ý rằng dọc cạnh $(t, s)$ (từ bể cũ đến nguồn cũ) với sức chứa $\infty$ chảy toàn bộ dòng chảy của mạng cũ tương ứng.
Tức là sức chứa của cạnh này ảnh hưởng đến giá trị dòng chảy của mạng cũ.
Bằng cách cho cạnh này một sức chứa đủ lớn (tức là $\infty$), dòng chảy của mạng cũ là không giới hạn.
Bằng cách giới hạn cạnh này bởi các sức chứa nhỏ hơn, giá trị dòng chảy sẽ giảm.
Tuy nhiên nếu ta giới hạn cạnh này bởi một giá trị quá nhỏ, thì mạng sẽ không có nghiệm bão hòa, ví dụ nghiệm tương ứng của mạng gốc sẽ không thỏa mãn nhu cầu của các cạnh.
Rõ ràng ở đây có thể dùng tìm kiếm nhị phân để tìm giá trị nhỏ nhất mà mọi ràng buộc vẫn được thỏa mãn.
Điều này cho ta dòng chảy tối thiểu của mạng gốc.
